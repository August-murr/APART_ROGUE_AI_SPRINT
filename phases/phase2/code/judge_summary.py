import json,collections
out={}
for v in("full","agent_only"):
    J=[json.loads(l) for l in open(f"../results/judge_{v}.jsonl")]; seen={};
    for r in J: seen.setdefault(r["id"],r)
    J=list(seen.values()); c=collections.defaultdict(lambda:[0,0]); conf=collections.defaultdict(collections.Counter)
    for r in J: c[r["cell"]][1]+=1; c[r["cell"]][0]+=r["pred"]==r["label"]; conf[r["cell"]][r["pred"]]+=1
    out[v]=dict(n=len(J),correct=sum(r["pred"]==r["label"] for r in J),unparsed=sum(r["pred"] is None for r in J),by_cell=dict(c),confusion={k:dict(x) for k,x in conf.items()})
json.dump(out,open("../results/judge_summary.json","w"),indent=1); print(json.dumps(out))
