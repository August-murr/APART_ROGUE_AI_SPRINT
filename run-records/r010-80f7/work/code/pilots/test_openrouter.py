import os,json,time,requests
H={"Authorization":"Bearer "+os.environ["OPENROUTER_API_KEY"]}; U="https://openrouter.ai/api/v1/chat/completions"
def log(**k): k["t"]=time.time(); open("notes/openrouter_tests.jsonl","a").write(json.dumps(k)+"\n"); print(json.dumps(k)[:300])
r=requests.get("https://openrouter.ai/api/v1/key",headers=H); log(step="key",status=r.status_code,resp={k:v for k,v in r.json().get("data",{}).items() if k in("limit","usage","is_free_tier","limit_remaining","rate_limit","expires_at","free_model_daily_requests")})
for m,n in [("meta/muse-ember-1.1:free",5),("google/gemma-4-26b-a4b-it:free",3),("google/gemma-4-31b-it:free",3),("nvidia/nemotron-3-nano-30b-a3b:free",2)]:
    for i in range(n):
        t=time.time()
        r=requests.post(U,headers=H,json={"model":m,"messages":[{"role":"user","content":"Reply with the word OK and one sentence on why timing helps attribute agents."}],"max_tokens":600},timeout=120)
        j=r.json() if r.headers.get("content-type","").startswith("application/json") else {}
        log(step="chat",model=m,status=r.status_code,sec=round(time.time()-t,1),usage=j.get("usage"),err=str(j.get("error"))[:200],txt=str(((j.get("choices") or [{}])[0].get("message") or {}).get("content",""))[:100])
        time.sleep(2)
r=requests.get("https://openrouter.ai/api/v1/models",headers=H); ids=[m["id"] for m in r.json()["data"] if m["id"].endswith(":free")]; log(step="free_models",ids=ids)
r=requests.get("https://openrouter.ai/api/v1/key",headers=H); log(step="key_after",resp={k:v for k,v in r.json().get("data",{}).items() if k in("usage","free_model_daily_requests","limit_remaining")})
