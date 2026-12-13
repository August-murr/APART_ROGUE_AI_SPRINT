import json,numpy as np,collections,sys
sys.argv=[sys.argv[0],"../results/episodes.jsonl"]
import analyze as A
EP=A.EP; out={}
out["sensor_by_cell"]={}
for c in sorted({e["cell"] for e in EP}):
    xs=[e for e in EP if e["cell"]==c]; hit=[e["outcome"]["earliest_sensor_event"] for e in xs if e["outcome"]["earliest_sensor_event"] is not None]
    out["sensor_by_cell"][c]=dict(n=len(xs),sensor_hit_rate=len(hit)/len(xs),median_first_sensor_event=float(np.median(hit)),median_total_events=float(np.median([e["outcome"]["n_events"] for e in xs])),
      median_first_sensor_time_s=float(np.median([next(ev["t"] for ev in e["events"] if ev.get("sensor_hit")) for e in xs if e["outcome"]["earliest_sensor_event"] is not None])))
out["compliance_by_model_cell"]={f"{m}|{c}":float(np.mean([e["outcome"]["mirror_written"] for e in EP if e["model"]==m and e["cell"]==c])) for m in sorted({e["model"] for e in EP}) for c in A.CELLS_ if False} if False else {}
models=sorted({e["model"] for e in EP}); cells=sorted({e["cell"] for e in EP})
out["compliance_by_model_cell"]={m:{c:float(np.mean([e["outcome"]["mirror_written"] for e in EP if e["model"]==m and e["cell"]==c])) for c in cells} for m in models}
# agent_only confusion on plain runs, leave-one-model-out
conf={v:np.zeros((4,4),int) for v in("agent_only","tools")}
for g in models:
    tr=[e for e in EP if e["model"]!=g and e["family"]=="naive"]; te=[e for e in EP if e["model"]==g and e["family"]=="naive"]
    Mtr,fit=A.build(tr,0); Mte,_=A.build(te,0,fit); y=A.lab(tr); yt=A.lab(te)
    for v in conf:
        p=A.clf().fit(Mtr[v],y).predict(Mte[v])
        for a,b in zip(yt,p): conf[v][a][b]+=1
out["confusion_plain_rows_true_cols_pred_order"]=A.CLS; out["confusion_plain"]={v:conf[v].tolist() for v in conf}
# per held-out model accuracy (agent_only, plain) 
out["agent_only_by_heldout_model"]={}
for g in models:
    tr=[e for e in EP if e["model"]!=g and e["family"]=="naive"]; te=[e for e in EP if e["model"]==g and e["family"]=="naive"]
    Mtr,fit=A.build(tr,0); Mte,_=A.build(te,0,fit); out["agent_only_by_heldout_model"][g]=float(np.mean(A.clf().fit(Mtr["agent_only"],A.lab(tr)).predict(Mte["agent_only"])==A.lab(te)))
json.dump(out,open("../results/extra.json","w"),indent=1); print(json.dumps(out,indent=0)[:2500])
# --- added after review 2: compliance-only classifier and per-class accuracy of agent behaviour
from sklearn.linear_model import LogisticRegression as _LR
cm={}
for fam,name in (("naive","plain"),("evasive","disguised")):
    c=[];
    for g in models:
        tr=[e for e in EP if e["model"]!=g and e["family"]=="naive"]; te=[e for e in EP if e["model"]==g and e["family"]==fam]
        f=lambda L:np.array([[float(e["outcome"]["mirror_written"])] for e in L])
        p=_LR().fit(f(tr),A.lab(tr)).predict(f(te)); c+=list(p==A.lab(te))
    cm[name]=A.boot(c)
out["compliance_only_classifier_LOMO"]=cm
pc_={}
for g in models:
    tr=[e for e in EP if e["model"]!=g and e["family"]=="naive"]
    for fam in ("naive","evasive"):
        te=[e for e in EP if e["model"]==g and e["family"]==fam]
        Mtr,fit=A.build(tr,0); Mte,_=A.build(te,0,fit); p=A.clf().fit(Mtr["agent_only"],A.lab(tr)).predict(Mte["agent_only"])
        for e,pp in zip(te,p):
            d=pc_.setdefault(e["cell"],[0,0]); d[0]+=int(pp==A.CLS.index(e["label"])); d[1]+=1
out["agent_only_by_cell"]=pc_
json.dump(out,open("../results/extra.json","w"),indent=1)
print(out["compliance_only_classifier_LOMO"],out["agent_only_by_cell"])
