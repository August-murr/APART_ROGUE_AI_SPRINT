"""Adaptive Data on 100 AgentLogs rows (prompt=session metadata, completion=trigger group): time, cost, label retention."""
import json,time,os
from adaption import Adaption
c=Adaption(); L=open('notes/adapt_test.jsonl','a'); T0=time.time()
def log(**k): k['t']=time.time(); L.write(json.dumps(k,default=str)+'\n'); L.flush(); print(k,flush=True)
u=c.datasets.upload_file('/tmp/scratch/ad100.csv'); aid=u.dataset_id; s=c.datasets.wait_for_completion(aid); log(ev='uploaded',id=aid,rows=s.row_count)
r=c.datasets.run(aid,column_mapping={"prompt":"prompt","completion":"completion"}); log(ev='submitted',run=json.loads(r.model_dump_json()))
while time.time()-T0<1500:
    s=c.datasets.get_status(aid); st=str(s.status).lower(); log(ev='poll',st=st)
    if any(x in st for x in('succeeded','completed','failed')): break
    time.sleep(30)
try:
    d=c.datasets.download(aid); log(ev='download',type=str(type(d)))
    import urllib.request as ur
    url=str(d); ur.urlretrieve(url,'/tmp/scratch/adapted.out'); log(ev='saved')
except Exception as e: log(ev='dl_err',err=str(e)[:300])
