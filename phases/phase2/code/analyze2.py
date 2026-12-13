"""Round 2: new, unseen disguises (A_full, C_full). Train on two models (plain only, or plain + the 3 round-1 disguises), test on the third model's new-disguise episodes."""
import sys,json,collections,numpy as np
sys.argv=[sys.argv[0],"../results/episodes.jsonl"]
import analyze as A
EP2=[json.loads(l) for l in open("../results/episodes2.jsonl")]
seen=set(); E2=[]
for e in EP2:
    if e["id"] not in seen: seen.add(e["id"]); E2.append(e)
out={"n":len(E2),"cells":collections.Counter(e["cell"] for e in E2)}
models=sorted({e["model"] for e in A.EP})
for name,use_old in (("plain_only",False),("plain_plus_round1_disguises",True)):
    acc={v:{"all":[],"A_full":[],"C_full":[]} for v in A.VIEWS}; conf={v:{"A_full":collections.Counter(),"C_full":collections.Counter()} for v in A.VIEWS}
    for g in models:
        tr=[e for e in A.EP if e["model"]!=g and (e["family"]=="naive" or use_old)]; te=[e for e in E2 if e["model"]==g]
        if not te: continue
        Mtr,fit=A.build(tr,0); Mte,_=A.build(te,0,fit); y=A.lab(tr); yt=A.lab(te)
        for v in A.VIEWS:
            p=A.clf().fit(Mtr[v],y).predict(Mte[v]); acc[v]["all"]+=list(p==yt)
            for e,pp in zip(te,p): acc[v][e["cell"]].append(int(pp==A.CLS.index(e["label"]))); conf[v][e["cell"]][A.CLS[pp]]+=1
    out[name]={v:{k:A.boot(a) for k,a in acc[v].items()}|{"confusion":{c:dict(conf[v][c]) for c in conf[v]}} for v in A.VIEWS}
json.dump(out,open("../results/analysis_round2.json","w"),indent=1,default=str)
for n in ("plain_only","plain_plus_round1_disguises"):
    print(n)
    for v in A.VIEWS: print(" ",v,[round(out[n][v][k][0],2) for k in("all","A_full","C_full")],out[n][v]["confusion"] if v in("no_script","agent_only") else "")
