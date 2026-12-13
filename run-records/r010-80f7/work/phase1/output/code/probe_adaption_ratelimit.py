"""Find Adaption inference rate limit: sequential tiny calls (max_output_tokens 16) in 4 parallel threads until the first 429; log counts, headers (non-secret) and retry-after. Logs notes/adaption_ratelimit.json"""
import os,json,time,requests,concurrent.futures as cf
B="https://api.prod.adaptionlabs.ai/api/v1"; H={"Authorization":"Bearer "+os.environ["ADAPTION_API_KEY"]}
res=[];t0=time.time();stop=False
def one(i):
    global stop
    if stop: return None
    r=requests.post(B+"/responses",headers=H,json={"model":"gemma-4-26b-a4b-it","input":"Say ok.","max_output_tokens":16},timeout=60)
    h={k:v for k,v in r.headers.items() if 'rate' in k.lower() or 'retry' in k.lower() or 'limit' in k.lower()}
    if r.status_code==429: stop=True
    return dict(i=i,t=round(time.time()-t0,2),status=r.status_code,hdr=h,body=r.text[:160] if r.status_code!=200 else '')
with cf.ThreadPoolExecutor(1) as ex: res=[x for x in ex.map(one,range(150)) if x]
n200=sum(1 for r in res if r['status']==200); first429=next((r for r in res if r['status']==429),None)
out=dict(n_sent=len(res),n200=n200,first429=first429,elapsed=round(time.time()-t0,1),sample_hdr=res[0]['hdr'])
json.dump(out,open('notes/adaption_ratelimit.json','w'),indent=1); print(json.dumps(out,indent=1)[:1200])
