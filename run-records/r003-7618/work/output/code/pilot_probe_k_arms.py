"""Probe-count arms (k=1,2,4,8 probes) from the saved 128 replies in notes/pilot_probe_replies.json; no new calls. Leave-one-repetition-out; random probe subsets (seed 0). Caveat: subsets share replies, so n is not independent and Wilson intervals are optimistic."""
import json,itertools,random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
R=json.load(open('notes/pilot_probe_replies.json')); M=sorted(set(r['model'] for r in R))
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); a=z*((p*(1-p)/n+z*z/(4*n*n))**.5); return [round((c-a)/d,3),round((c+a)/d,3)]
out={}; random.seed(0)
for k in (1,2,4,8):
    allc=list(itertools.combinations(range(8),k)); subsets=allc if k==8 else random.sample(allc,min(12,len(allc)))
    X=[];y=[];reps=[]
    for sub in subsets:
        for m in M:
            for rep in range(4):
                X.append(" ||| ".join(r['text'] for r in R if r['model']==m and r['rep']==rep and r['probe'] in sub)); y.append(m); reps.append(rep)
    acc=[]
    for hold in range(4):
        tr=[i for i,r in enumerate(reps) if r!=hold]; te=[i for i,r in enumerate(reps) if r==hold]
        p=make_pipeline(TfidfVectorizer(analyzer='char_wb',ngram_range=(2,4),sublinear_tf=True),LogisticRegression(max_iter=2000)).fit([X[i] for i in tr],[y[i] for i in tr])
        acc+=[a==b for a,b in zip(p.predict([X[i] for i in te]),[y[i] for i in te])]
    n=len(acc); kk=sum(acc); out[k]=dict(acc=round(kk/n,3),n=n,wilson95=wil(kk,n),n_subsets=len(subsets))
json.dump(out,open('output/results/pilot_probe_k_arms.json','w'),indent=1); print(out)
