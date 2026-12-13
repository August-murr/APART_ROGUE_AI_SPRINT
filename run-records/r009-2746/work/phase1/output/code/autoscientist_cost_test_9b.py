"""ONE small AutoScientist SFT run, cost-capped. Logs balance every 30 s to notes/as_run9b_log.jsonl. Cancels at >=45 credits spent or balance<935."""
import json,time,os,urllib.request as u
from adaption import Adaption
c=Adaption(); K=os.environ['ADAPTION_API_KEY']
def bal():
    q=u.Request('https://api.prod.adaptionlabs.ai/api/v1/datasets/invent',data=json.dumps({"prompt":"x","rows":10,"estimate":True}).encode(),headers={'Authorization':'Bearer '+K,'content-type':'application/json'})
    return json.load(u.urlopen(q,timeout=30))['available_credits']
L=open('notes/as_run9b_log.jsonl','a')
def log(**k): k['t']=time.time(); L.write(json.dumps(k,default=str)+'\n'); L.flush(); print(k,flush=True)
b0=bal(); log(ev='start_balance',bal=b0)
did=os.environ.get('DID') or c.datasets.upload_file('/tmp/scratch/sft_train.csv',processing_mode='raw',column_mapping={'prompt':'prompt','completion':'completion'}).dataset_id; log(ev='dataset',dataset_id=did)
s=c.datasets.wait_for_completion(did); log(ev='ingested',status=str(s.status),rows=s.row_count,bal=bal())
M='Qwen/Qwen3.5-9B'
try:
    rh=c.autoscientist.recommend_hyperparams(dataset_id=did,model=M); log(ev='recommend',resp=json.loads(rh.model_dump_json()),bal=bal())
except Exception as e: log(ev='recommend_err',err=str(e)[:500])
run=c.autoscientist.create(dataset_id=did,model=M,training_method='instruction',max_iterations=1)
log(ev='created',run_id=run.id,status=run.status,bal=bal())
while True:
    time.sleep(30); r=c.autoscientist.get(run.id); b=bal(); spent=b0-b
    log(ev='poll',status=r.status,iters=r.iterations_completed,win=r.best_win_rate,bal=b,spent=spent)
    if r.status in('succeeded','failed','cancelled'): break
    if spent>=45 or b<935:
        c.autoscientist.cancel(run.id); log(ev='cancel_requested',spent=spent)
r=c.autoscientist.get(run.id); log(ev='final',run=json.loads(r.model_dump_json()),bal=bal())
