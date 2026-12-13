import json,sys,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
A=json.load(open("../results/analysis.json"))
names={"timing":"Timing only","causal":"Reply-lag (causal)","tools":"Tool order","agent_only":"Agent's own words\n+ tool order","text_all":"All text\n(incl. scripted)","no_script":"Timing + lag +\nagent behaviour","all":"Everything"}
V=list(names); w=0.27
fig,ax=plt.subplots(figsize=(7.6,3.4))
cols=["#4c78a8","#e45756","#54a24b"]
for i,(key,lab) in enumerate([("main_LOMO","Trained on plain runs, tested on disguised"),("retrain_LOMO","Retrained with disguised runs")]): pass
series=[("main_LOMO","naive","Plain runs (never seen model)",cols[0]),("main_LOMO","evasive","Disguised runs",cols[1]),("retrain_LOMO","evasive","Disguised runs, after retraining",cols[2])]
for i,(k,f,l,c) in enumerate(series):
    y=[A[k][v][f][0] for v in V]; lo=[A[k][v][f][0]-A[k][v][f][1] for v in V]; hi=[A[k][v][f][2]-A[k][v][f][0] for v in V]
    ax.bar(np.arange(len(V))+(i-1)*w,y,w,yerr=[lo,hi],label=l,color=c,capsize=2)
ax.axhline(.25,color="gray",ls="--",lw=1); ax.text(-0.48,.265,"chance",fontsize=8,color="gray",ha="left")
ax.set_xticks(range(len(V))); ax.set_xticklabels([names[v] for v in V],fontsize=8); ax.set_ylabel("Accuracy (4 actor kinds)"); ax.set_ylim(0,1.05)
ax.legend(fontsize=7,loc="lower center",bbox_to_anchor=(0.5,1.0),ncol=3,frameon=False); ax.spines[["top","right"]].set_visible(False); plt.tight_layout(); plt.savefig("../results/fig1_accuracy.png",dpi=200)
fig,ax=plt.subplots(figsize=(5.4,3.2)); ks=["2","3","4","6","8","12","16"]
for v,c in [("timing","#4c78a8"),("agent_only","#f58518"),("text_all","#888888"),("all","#e45756")]:
    ax.plot([int(k) for k in ks],[A["prefix_curve_LOMO"][k][v]["naive"][0] for k in ks],marker="o",color=c,label=names[v].replace("\n"," "))
ax.axhline(.25,color="gray",ls="--",lw=1); ax.set_xlabel("Events seen so far"); ax.set_ylabel("Accuracy on plain runs"); ax.set_ylim(0,1.05); ax.legend(fontsize=7); ax.spines[["top","right"]].set_visible(False); plt.tight_layout(); plt.savefig("../results/fig2_prefix.png",dpi=200)
