"""8 parallel muse-ember requests, max_tokens 800; logs to notes/openrouter_burst.jsonl (no key printed)."""
import os,json,time,requests,concurrent.futures as cf
K=os.environ['OPENROUTER_API_KEY']
def one(i):
    t=time.time()
    r=requests.post("https://openrouter.ai/api/v1/chat/completions",headers={"Authorization":"Bearer "+K},json={"model":"meta/muse-ember-1.1:free","max_tokens":800,"messages":[{"role":"user","content":"In one sentence: what is causal timing for agent attribution? #%d"%i}]},timeout=90)
    j=r.json() if r.headers.get('content-type','').startswith('application/json') else {}
    return dict(i=i,status=r.status_code,sec=round(time.time()-t,1),ctoks=(j.get('usage') or {}).get('completion_tokens'),err=str(j.get('error'))[:120] if j.get('error') else None)
t0=time.time()
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(one,range(8)))
res.append(dict(wall=round(time.time()-t0,1)))
open('notes/openrouter_burst.jsonl','w').write("\n".join(json.dumps(r) for r in res)); print(res)
