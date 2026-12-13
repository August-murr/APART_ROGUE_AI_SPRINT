"""Reads only. Code as run inline in the review-1 round and saved afterwards (not re-run): final AS run JSON, balance read, adapter download checksum."""
import json,os,hashlib,requests,time
from adaption import Adaption
c=Adaption()
for k,i in [("9b","fb7cb850-7ed1-4062-b276-50e6369f433e"),("2b","40f98345-17b4-405c-9d27-c331bd6c7d3e")]:
    open(f"output/results/as_run_{k}_final.json","w").write(c.autoscientist.get(i).model_dump_json(indent=1))
H={"Authorization":"Bearer "+os.environ["ADAPTION_API_KEY"],"content-type":"application/json"}
b=requests.post("https://api.prod.adaptionlabs.ai/api/v1/datasets/invent",json={"prompt":"x","rows":10,"estimate":True},headers=H).json()
open("ledger/balance_read_final.json","w").write(json.dumps({"t":time.time(),"available_credits":b.get("available_credits")}))
out={}
for k,i in [("2b","40f98345-17b4-405c-9d27-c331bd6c7d3e"),("9b","fb7cb850-7ed1-4062-b276-50e6369f433e")]:
    d=c.autoscientist.download(i); by=d.read() if hasattr(d,'read') else d.content
    out[k]={"bytes":len(by),"sha256":hashlib.sha256(by).hexdigest(),"magic":by[:4].hex()}  # 28b52ffd = zstd
json.dump(out,open("output/results/adapter_download_check.json","w"),indent=1)
