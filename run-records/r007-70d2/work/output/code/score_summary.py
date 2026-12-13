import json,collections,os
p="../results/kaggle_score/score_results.jsonl"
if not os.path.exists(p): print("no scoring results"); raise SystemExit
S=[json.loads(l) for l in open(p)]; out={}
for cond in ("naive","retrain","base"):
    xs=[r for r in S if r["cond"]==cond]
    if not xs: continue
    d={}
    for grp,cells in (("plain",("A","B","C","D")),("disguised",("A_pause","C_tick","D_opstyle")),("round2",("A_full","C_full"))):
        L=[r for r in xs if r["cell"] in cells]; d[grp]=[sum(r["pred"]==r["label"] for r in L),len(L)]
    d["unparsed"]=sum(r["pred"] is None for r in xs); d["by_k_plain"]={k:[sum(r["pred"]==r["label"] for r in xs if r["k"]==k and r["cell"] in("A","B","C","D")),sum(1 for r in xs if r["k"]==k and r["cell"] in("A","B","C","D"))] for k in sorted({r["k"] for r in xs},key=int)}
    out[cond]=d
json.dump(out,open("../results/score_summary.json","w"),indent=1); print(json.dumps(out))
