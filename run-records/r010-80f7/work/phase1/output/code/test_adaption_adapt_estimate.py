"""Upload a 100-row synthetic CSV (no real data) and request ESTIMATES (no spend) for adapt / preference pairs / extend. Logs notes/adaption_adapt_estimate.json"""
import csv,json,random,time
from adaption import Adaption
random.seed(0)
with open('/tmp/scratch/sa_tiny.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['prompt','completion'])
    for i in range(100):
        w.writerow([f"Event gaps in seconds: {[round(random.expovariate(1/ (30 if i%2 else 3)),1) for _ in range(5)]}. Who is acting?", "autonomous scheduled agent" if i%2 else "human-steered agent"])
c=Adaption(); out={}
d=c.datasets.upload_file('/tmp/scratch/sa_tiny.csv'); did=d.dataset_id; out['id']=did
t=time.time()
s=c.datasets.wait_for_completion(did); out['upload_status']=str(s.status); out['row_count']=s.row_count; out['wait_sec']=round(time.time()-t,1)
def tryit(name,fn):
    try: r=fn(); out[name]=json.loads(r.model_dump_json()) if hasattr(r,'model_dump_json') else str(r)
    except Exception as e: out[name]='ERR '+str(e)[:300]
tryit('adapt_est',lambda: c.datasets.run(did,column_mapping={"prompt":"prompt","completion":"completion"},estimate=True))
tryit('extend_est',lambda: c.datasets.extend_trajectories(did,column_mapping={"chat":"prompt"},estimate=True))
json.dump(out,open('notes/adaption_adapt_estimate.json','w'),indent=1,default=str); print(json.dumps(out,default=str)[:1800])
