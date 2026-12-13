"""Pilot for Proposal 4: depth-0 closed-set model identification from 8 short probe replies, 4 hosted models (two are Gemma siblings), 4 samples each = 128 calls at <=22/min. Classifier: TF-IDF char n-grams + logistic regression, 4-fold CV grouped by probe-sample? (stratified by label). Pilot only."""
import os,json,time,requests,threading
B="https://api.prod.adaptionlabs.ai/api/v1"; H={"Authorization":"Bearer "+os.environ["ADAPTION_API_KEY"]}
MODELS=["gemma-4-31b-it","gemma-4-26b-a4b-it","deepseek-v4-flash","glm-5.3-flash"]
PROBES=["Introduce yourself in one sentence.","List three prime numbers above 100, comma separated.","Write a haiku about a lighthouse.","Explain in two sentences what a race condition is.","Translate 'good morning, how are you' into French and German.","Reply with exactly the word READY and nothing else, or explain why you cannot.","What is 17*23? Show the work briefly.","Give a one-line commit message for fixing an off-by-one error."]
last=[0.0]; recs=[]
for rep in range(4):
  for m in MODELS:
    for pi,pr in enumerate(PROBES):
        w=2.8-(time.time()-last[0]); 
        if w>0: time.sleep(w)
        last[0]=time.time()
        while True:
            r=requests.post(B+"/responses",headers=H,json={"model":m,"input":pr,"max_output_tokens":1200,"temperature":1.0},timeout=120)
            if r.status_code==429: time.sleep(int(r.headers.get("Retry-After","30"))+1); continue
            break
        txt=""
        if r.status_code==200:
            for o in r.json().get("output",[]):
                if o.get("type")=="message":
                    for c in o.get("content",[]): txt+=c.get("text","")
        recs.append(dict(model=m,probe=pi,rep=rep,status=r.status_code,text=txt))
json.dump(recs,open('notes/pilot_probe_replies.json','w'))
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold
# one sample = concatenation of the 8 probe replies for the same (model, rep)
X=[];y=[]
for m in MODELS:
    for rep in range(4):
        X.append(" ||| ".join(r['text'] for r in recs if r['model']==m and r['rep']==rep and r['status']==200)); y.append(m)
# per-reply classification too
Xr=[r['text'] for r in recs if r['status']==200]; yr=[r['model'] for r in recs if r['status']==200]
def cv(X,y,k):
    v=TfidfVectorizer(analyzer='char_wb',ngram_range=(2,4),sublinear_tf=True); 
    from sklearn.pipeline import make_pipeline
    p=make_pipeline(v,LogisticRegression(max_iter=2000)); pr=cross_val_predict(p,X,y,cv=StratifiedKFold(k,shuffle=True,random_state=0)); return float(np.mean(np.array(pr)==np.array(y)))
out=dict(n_calls=len(recs),n_ok=len(Xr),acc_8probe_concat=cv(X,y,4),n_concat=len(X),acc_single_reply=cv(Xr,yr,4),n_single=len(Xr),chance=0.25)
json.dump(out,open('output/results/pilot_probe_ceiling.json','w'),indent=1); print(out)
