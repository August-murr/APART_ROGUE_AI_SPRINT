import os,json,time,requests
B="https://loxia-api-g7hrb8bxdae8a2h7.z02.azurefd.net"; H={"Authorization":"Bearer "+os.environ["ONBUZZ_API_KEY"]}
def log(**k): k["t"]=time.time(); open("notes/onbuzz_tests.jsonl","a").write(json.dumps(k)+"\n"); print(json.dumps(k)[:500])
r=requests.get(B+"/llm/models",headers=H,timeout=60); j=r.json(); log(step="models",status=r.status_code,keys=list(j.keys()) if isinstance(j,dict) else None)
ms=j.get("models",j) if isinstance(j,dict) else j
log(step="model_list",n=len(ms),sample=ms[:3] if isinstance(ms,list) else str(ms)[:300])
open("notes/onbuzz_models.json","w").write(json.dumps(ms)[:200000])
for p in ["/","/health","/api/health","/user/credits","/credits","/billing","/me","/usage","/agents","/marketplace"]:
    try:
        r=requests.get(B+p,headers=H,timeout=30); log(step="probe",path=p,status=r.status_code,body=r.text[:150])
    except Exception as e: log(step="probe",path=p,err=str(e)[:100])
for m in ["gpt-5.4-nano","gpt-5.4-nano"]:
    t=time.time(); r=requests.post(B+"/llm/chat",headers=H,json={"message":"Reply in one sentence: what is causal timing for agent attribution?","messages":[],"model":m,"stream":False},timeout=120)
    log(step="chat",model=m,status=r.status_code,sec=round(time.time()-t,1),body=r.text[:700])
