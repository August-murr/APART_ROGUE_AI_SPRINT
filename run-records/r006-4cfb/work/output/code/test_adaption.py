"""Phase-1 Adaption probes. Logs to notes/adaption_tests.jsonl. Never prints the key."""
import os, json, time, requests
B="https://api.prod.adaptionlabs.ai/api/v1"; H={"Authorization":"Bearer "+os.environ["ADAPTION_API_KEY"]}
LOG="notes/adaption_tests.jsonl"
def log(**k):
    k["t"]=time.time(); open(LOG,"a").write(json.dumps(k)+"\n"); print(json.dumps(k)[:400])
def bal():
    r=requests.post(B+"/datasets/invent",headers=H,json={"prompt":"x","dataset_prompt":"x","rows":10,"estimate":True},timeout=60)
    try: return r.json().get("available_credits"), r.status_code, r.json()
    except Exception: return None, r.status_code, r.text[:200]
b0,sc,j=bal(); log(step="balance_before",bal=b0,status=sc,resp=j)
# estimates
for rows,tt in [(100,"instruction_dataset"),(1000,"instruction_dataset"),(5000,"instruction_dataset"),(1000,"preference_pairs"),(12000,"preference_pairs")]:
    r=requests.post(B+"/datasets/invent",headers=H,json={"dataset_prompt":"Agent activity logs of a coding agent doing GitHub tasks","rows":rows,"training_type":tt,"estimate":True},timeout=60)
    log(step="invent_estimate",rows=rows,tt=tt,status=r.status_code,resp=r.json() if r.headers.get("content-type","").startswith("application/json") else r.text[:200])
# invent domains
r=requests.get(B+"/datasets/invent/domains",headers=H,timeout=60); log(step="invent_domains",status=r.status_code,resp=r.text[:600])
# autoscientist models
r=requests.get(B+"/autoscientist/models",headers=H,timeout=60); log(step="as_models",status=r.status_code,resp=r.text[:3000])
# responses on models: latency + tokens + concurrency
from concurrent.futures import ThreadPoolExecutor
def resp(m):
    t=time.time()
    r=requests.post(B+"/responses",headers=H,json={"model":m,"input":"In two sentences: how can a defender tell an autonomous agent from a human-steered one from timing alone?","max_output_tokens":300},timeout=120)
    return dict(model=m,status=r.status_code,sec=round(time.time()-t,2),body=r.text[:900])
for m in ["gemma-4-31b-it","deepseek-v4-flash","qwen3.5-397b","glm-5.3-flash"]:
    log(step="responses",**resp(m))
# concurrency burst: 16 parallel calls to gemma-4-26b
t=time.time()
with ThreadPoolExecutor(16) as ex: rs=list(ex.map(lambda i:resp("gemma-4-26b-a4b-it"),range(16)))
log(step="burst16",wall=round(time.time()-t,1),statuses=[r["status"] for r in rs],secs=[r["sec"] for r in rs])
b1,_,_=bal(); log(step="balance_after_probes",bal=b1)
