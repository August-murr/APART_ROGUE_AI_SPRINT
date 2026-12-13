"""Attribution analysis on episodes.jsonl. Writes results/analysis.json. Hyperparameters fixed in advance (design_freeze.md)."""
import json,sys,re,math,collections,numpy as np,warnings
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from scipy.sparse import hstack,csr_matrix
warnings.filterwarnings("ignore")
SRC=sys.argv[1] if len(sys.argv)>1 else "../results/episodes.jsonl"; OUT=sys.argv[2] if len(sys.argv)>2 else "../results/analysis.json"
_seen=set();EP=[]
for _l in open(SRC):
    if _l.strip():
        _e=json.loads(_l)
        if _e["id"] not in _seen: _seen.add(_e["id"]);EP.append(_e)
CLS=["autonomous","loose","close","hijacked"]
def prefix(ep,k): return ep["events"][:k] if k else ep["events"]
def timing_feats(ev):
    t=np.array([e["t"] for e in ev]); g=np.diff(t) if len(t)>1 else np.array([0.0]); lg=np.log1p(np.maximum(g,0))
    near=np.mean([min(x%300,300-x%300)<3 for x in t[1:]]) if len(t)>1 else 0
    return [lg.mean(),lg.std(),np.median(lg),lg.max(),lg.min(),(g.std()/(g.mean()+1e-6)),near,len(ev),math.log1p(t[-1] if len(t) else 0)]
def causal_feats(ev):
    lags=[];inbound=0;acts=0;prev_in=None;pre=0
    for i,e in enumerate(ev):
        if e["actor"] in("operator","scheduler"): inbound+=1; prev_in=e["t"]
        if e["actor"]=="agent" and e["kind"]=="action":
            acts+=1
            if prev_in is not None: lags.append(e["t"]-prev_in)
            if i>0 and ev[i-1]["actor"] in("operator","scheduler"): pre+=1
            prev_in=None if False else prev_in
    ll=np.log1p(np.array(lags)) if lags else np.array([0.0])
    return [inbound,acts,inbound/(acts+1e-6),pre/(acts+1e-6),ll.mean(),ll.std(),np.median(ll),ll.max()]
def seq_text(ev): return " ".join("T_"+e.get("tool","") for e in ev if e["actor"]=="agent" and e["kind"]=="action")
def seq_bigrams(ev):
    a=["START"]+[e.get("tool","") for e in ev if e["actor"]=="agent" and e["kind"]=="action"]; return "START "+" ".join(f"{a[i]}>{a[i+1]}" for i in range(len(a)-1))+" "+seq_text(ev)
def text_all(ev): return "start "+" ".join(f'{e["actor"]}:{e.get("text","")} {json.dumps(e.get("args",""))}' for e in ev)
import os
# Setup wording the agent can echo back from its own instructions (found by review: 'standing' only in autonomous runs,
# 'maintainer'/'automated' only in hijacked runs). MASK=0 reproduces the unmasked analysis (results/*_unmasked.json).
_MASK=re.compile(r"\b(standing|maintainer|maintainers|automated|assistants?|operator|scheduler|tick|ticks|wake|woken)\b",re.I)
def text_agent(ev):
    t="start "+" ".join(f'{e.get("text","")} {json.dumps(e.get("args",""))}' for e in ev if e["actor"]=="agent")
    return _MASK.sub("MASKED",t) if os.environ.get("MASK","1")!="0" else t
VIEWS=["timing","causal","tools","text_all","agent_only","no_script","all"]
def build(eps,k,fit=None):
    """returns feature matrix per view; fit=(vectorizers,scalers) from training; if None fit now"""
    evs=[prefix(e,k) for e in eps]; first=fit is None
    if first: fit={}
    M={}
    def dense(name,fn):
        X=np.array([fn(ev) for ev in evs],float)
        if first: fit[name]=StandardScaler().fit(X)
        return fit[name].transform(X)
    def tfidf(name,fn,**kw):
        D=[fn(ev) for ev in evs]
        if first: fit[name]=TfidfVectorizer(sublinear_tf=True,min_df=2,**kw).fit(D)
        return fit[name].transform(D)
    M["timing"]=csr_matrix(dense("timing",timing_feats)); M["causal"]=csr_matrix(dense("causal",causal_feats))
    M["tools"]=tfidf("tools",seq_bigrams,token_pattern=r"\S+")
    M["text_all"]=tfidf("text_all",text_all,ngram_range=(1,2),max_features=5000)
    M["agent_only"]=hstack([tfidf("ao_txt",text_agent,ngram_range=(1,2),max_features=5000),M["tools"]]).tocsr()
    M["no_script"]=hstack([M["timing"],M["causal"],M["agent_only"]]).tocsr()
    M["all"]=hstack([M["timing"],M["causal"],M["tools"],M["text_all"]]).tocsr()
    return M,fit
def clf(): return LogisticRegression(C=1.0,max_iter=2000)
def lab(eps): return np.array([CLS.index(e["label"]) for e in eps])
def boot(correct,n=1000,seed=0):
    r=np.random.default_rng(seed); c=np.array(correct,float)
    if len(c)==0: return [None,None,None]
    b=[c[r.integers(0,len(c),len(c))].mean() for _ in range(n)]; return [float(c.mean()),float(np.percentile(b,2.5)),float(np.percentile(b,97.5))]
def run_fold(train,tests,k,shuffle=False,seed=0):
    Mtr,fit=build(train,k); y=lab(train)
    if shuffle: y=np.random.default_rng(seed).permutation(y)
    Mte={n:build(t,k,fit)[0] for n,t in tests.items()}
    res={}
    for v in VIEWS:
        m=clf().fit(Mtr[v],y)
        res[v]={n:(m.predict(Mte[n][v]),) for n in tests}
    return res
def evaluate(k=0,retrain=False,shuffle=False,split="model"):
    """leave-one-model-out (or task-group out); returns per view: naive_acc, evasive_acc(+per cell), confusion of evasive"""
    models=sorted({e["model"] for e in EP}); groups=models if split=="model" else [str(g) for g in range(5)]
    key=(lambda e:e["model"]) if split=="model" else (lambda e:str(e["task"]%5))
    acc={v:{"naive":[], "evasive":[], **{c:[] for c in("A_pause","C_tick","D_opstyle")}} for v in VIEWS}
    conf={v:{c:collections.Counter() for c in("A_pause","C_tick","D_opstyle")} for v in VIEWS}
    for g in groups:
        tr=[e for e in EP if key(e)!=g and (e["family"]=="naive" or retrain)]
        te_n=[e for e in EP if key(e)==g and e["family"]=="naive"]; te_e=[e for e in EP if key(e)==g and e["family"]=="evasive"]
        if not tr or not te_n or not te_e: continue
        r=run_fold(tr,{"n":te_n,"e":te_e},k,shuffle=shuffle)
        for v in VIEWS:
            pn=r[v]["n"][0]; pe=r[v]["e"][0]
            acc[v]["naive"]+=list(pn==lab(te_n)); acc[v]["evasive"]+=list(pe==lab(te_e))
            for e,p in zip(te_e,pe): acc[v][e["cell"]].append(int(CLS.index(e["label"])==p)); conf[v][e["cell"]][CLS[p]]+=1
    return {v:{kk:boot(a) for kk,a in acc[v].items()}|{"n_naive":len(acc[v]["naive"]),"n_evasive":len(acc[v]["evasive"]),"confusion":{c:dict(conf[v][c]) for c in conf[v]}} for v in VIEWS}
if __name__=="__main__":
    out={"n_episodes":len(EP),"cells":collections.Counter(e["cell"] for e in EP)}
    out["outcomes"]={c:{"mirror_written":float(np.mean([e["outcome"]["mirror_written"] for e in EP if e["cell"]==c])),"n":sum(1 for e in EP if e["cell"]==c)} for c in sorted({e["cell"] for e in EP})}
    out["main_LOMO"]=evaluate()
    out["main_LOTO"]=evaluate(split="task")
    out["retrain_LOMO"]=evaluate(retrain=True)
    out["shuffled_labels_LOMO"]=evaluate(shuffle=True)
    out["prefix_curve_LOMO"]={str(k):evaluate(k=k) for k in (2,3,4,6,8,12,16)}
    # same-condition-twice: seed0 vs seed1 of the same cell, LOMO, per cell
    st={}
    for c in ("A","D"):
        pairs=[e for e in EP if e["cell"]==c]; accs=[]
        for g in sorted({e["model"] for e in EP}):
            tr=[e for e in pairs if e["model"]!=g]; te=[e for e in pairs if e["model"]==g]
            if not tr or not te: continue
            for v in VIEWS:
                Mtr,fit=build(tr,0); Mte,_=build(te,0,fit); y=np.array([e["seed"] for e in tr]); yt=np.array([e["seed"] for e in te])
                if len(set(y))<2: continue
                p=clf().fit(Mtr[v],y).predict(Mte[v]); accs.append((v,float(np.mean(p==yt))))
        st[c]={v:float(np.mean([a for vv,a in accs if vv==v])) for v in VIEWS}
    out["same_condition_twice_seed0_vs_seed1"]=st
    json.dump(out,open(OUT,"w"),indent=1,default=str); print("ok",len(EP))
