"""One AutoScientist SFT run on a prepared CSV; cost-capped; resumable (run id saved at creation in notes/as_runs.jsonl).
Usage: python as_train.py TRAIN.csv NAME [MODEL] [CAP_CREDITS]"""
import json,time,os,sys,urllib.request as u
from adaption import Adaption
csvf,name=sys.argv[1],sys.argv[2]; M=sys.argv[3] if len(sys.argv)>3 else "Qwen/Qwen3.5-2B"; CAP=float(sys.argv[4]) if len(sys.argv)>4 else 40
c=Adaption(); K=os.environ["ADAPTION_API_KEY"]; LOG="../../notes/as_runs.jsonl"
def bal():
    q=u.Request("https://api.prod.adaptionlabs.ai/api/v1/datasets/invent",data=json.dumps({"prompt":"x","rows":10,"estimate":True}).encode(),headers={"Authorization":"Bearer "+K,"content-type":"application/json"})
    return json.load(u.urlopen(q,timeout=30))["available_credits"]
def log(**k): k["t"]=time.time(); k["name"]=name; open(LOG,"a").write(json.dumps(k,default=str)+"\n"); print(k,flush=True)
prev=[json.loads(l) for l in open(LOG)] if os.path.exists(LOG) else []
ex=[p for p in prev if p["name"]==name and p["ev"]=="created"]
b0=bal(); log(ev="start_balance",bal=b0)
if ex: rid=ex[0]["run_id"]
else:
    d=c.datasets.upload_file(csvf,processing_mode="raw",column_mapping={"prompt":"prompt","completion":"completion"}); did=d.dataset_id; log(ev="dataset",dataset_id=did)
    s=c.datasets.wait_for_completion(did); log(ev="ingested",rows=s.row_count)
    run=c.autoscientist.create(dataset_id=did,model=M,training_method="instruction",max_iterations=1); rid=run.id; log(ev="created",run_id=rid)
while True:
    time.sleep(30); r=c.autoscientist.get(rid); b=bal(); sp=b0-b; log(ev="poll",status=str(r.status),bal=b,spent=sp)
    if str(r.status) in("succeeded","failed","cancelled"): break
    if sp>=CAP: c.autoscientist.cancel(rid); log(ev="cancel",spent=sp)
r=c.autoscientist.get(rid); log(ev="final",run=json.loads(r.model_dump_json()),bal=bal())
if str(r.status)=="succeeded": c.autoscientist.download(rid).write_to_file(f"/tmp/as_{name}.tar.zst"); log(ev="downloaded")
