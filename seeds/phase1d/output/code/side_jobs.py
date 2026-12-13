"""Throughput/latency test: Invent 10 rows and 60 rows concurrently (is latency per job or per row?) + Adaptive Data on 100 AgentLogs trace-like rows (does it keep labels?). Logs notes/side_jobs.jsonl"""
import json,time,os,csv
from adaption import Adaption
c=Adaption(); L=open('notes/side_jobs.jsonl','a'); T0=time.time()
def log(**k): k['t']=time.time(); L.write(json.dumps(k,default=str)+'\n'); L.flush()
P="Short transcripts of a coding agent working on a GitHub issue in a sealed sandbox with synthetic credentials. Prompt: the task and a few event timestamps. Completion: a one-paragraph note on whether the event timing looks like an autonomous scheduled agent or a human-steered one."
jobs={}
for n in (10,60):
    d=c.datasets.invent(dataset_prompt=P,rows=n,name=f"sa-p1c-invent{n}",training_type="instruction_dataset")
    jobs[f'invent{n}']=getattr(d,'dataset_id',None) or getattr(d,'id',None); log(ev='invent_submitted',n=n,id=jobs[f'invent{n}'])
u=c.datasets.upload_file('/tmp/scratch/ad100.csv'); aid=u.dataset_id; c.datasets.wait_for_completion(aid)
r=c.datasets.run(aid,column_mapping={"prompt":"prompt","completion":"completion"}); jobs['adapt100']=aid; log(ev='adapt_submitted',id=aid,run=json.loads(r.model_dump_json()))
done={}
while len(done)<3 and time.time()-T0<3000:
    for k,i in jobs.items():
        if k in done: continue
        s=c.datasets.get_status(i); st=str(getattr(s,'status',s)).lower()
        if any(x in st for x in('succeeded','completed','failed','error')): done[k]=st; log(ev='done',job=k,status=st,rows=getattr(s,'row_count',None))
    time.sleep(20)
if 'adapt100' in done:
    try: log(ev='adapt_download',url_prefix=str(c.datasets.download(aid))[:40]); 
    except Exception as e: log(ev='dl_err',err=str(e)[:200])
log(ev='end')
