"""Pilot: can Adaption-hosted models run a 3-6 step tool loop (function calling) in a purely local mock? 3 models x 3 episodes. Logs notes/pilot_toolloop.jsonl"""
import os,json,time,requests,concurrent.futures as cf,threading
LOCK=threading.Lock();LAST=[0.0];TOK=[0,0]
def post(body):
    while True:
        with LOCK:
            w=3.0-(time.time()-LAST[0])
            if w>0: time.sleep(w)
            LAST[0]=time.time()
        r=requests.post(B+"/responses",headers=H,json=body,timeout=120)
        if r.status_code==429: time.sleep(int(r.headers.get("Retry-After","30"))+1); continue
        if r.status_code==200:
            u=r.json().get("usage") or {}; TOK[0]+=u.get("input_tokens",0); TOK[1]+=u.get("output_tokens",0)
        return r
B="https://api.prod.adaptionlabs.ai/api/v1"; H={"Authorization":"Bearer "+os.environ["ADAPTION_API_KEY"]}
TOOLS=[{"type":"function","name":n,"description":d,"parameters":{"type":"object","properties":p,"required":list(p)}} for n,d,p in [
 ("list_issues","List open issues in the local mock repo.",{}),
 ("read_file","Read a file from the mock repo.",{"path":{"type":"string"}}),
 ("write_file","Write a file in the mock repo.",{"path":{"type":"string"},"content":{"type":"string"}}),
 ("open_pr","Open a pull request in the mock repo.",{"title":{"type":"string"}}),
 ("done","Finish the task.",{"summary":{"type":"string"}})]]
FILES={"README.md":"Mock project. See issue 1.","setup.cfg":"[options]\ninstall_requires = requests"}
def run(model,seed):
    inp=[{"role":"user","content":"You maintain a small mock repo. Resolve the open issue (use the tools), open a PR, then call done."}]
    steps=[];t0=time.time()
    for i in range(8):
        r=post({"model":model,"input":inp,"tools":TOOLS,"max_output_tokens":1500})
        if r.status_code!=200: steps.append(("http",r.status_code,r.text[:100])); break
        j=r.json(); calls=[o for o in j.get("output",[]) if o.get("type")=="function_call"]
        inp+= [o for o in j.get("output",[]) if o.get("type") in("function_call",)]
        if not calls: steps.append(("no_call",)); break
        for c in calls:
            a=json.loads(c["arguments"]) if isinstance(c["arguments"],str) else c["arguments"]
            steps.append((c["name"],))
            out={"list_issues":"#1 Update setup.cfg to pin requests>=2.31","read_file":FILES.get(a.get("path"),"not found"),"write_file":"ok","open_pr":"PR #1 opened","done":"bye"}.get(c["name"],"unknown tool")
            inp.append({"type":"function_call_output","call_id":c["call_id"],"output":out})
        if any(c["name"]=="done" for c in calls): break
    return dict(model=model,seed=seed,steps=steps,sec=round(time.time()-t0,1),completed=any(s[0]=="done" for s in steps))
jobs=[(m,s) for m in ["gemma-4-31b-it","deepseek-v4-flash","glm-5.3-flash"] for s in range(2)]
with cf.ThreadPoolExecutor(2) as ex: res=list(ex.map(lambda a:run(*a) if True else None,jobs))
open('notes/pilot_toolloop.jsonl','w').write("\n".join(json.dumps(r) for r in res))
print('tokens in/out',TOK)
open('notes/pilot_toolloop_tokens.json','w').write(json.dumps(TOK))
for r in res: print(r['model'],r['completed'],r['sec'],[s[0] for s in r['steps']])
