import torch
if not torch.cuda.is_available():
    print("NO GPU: set Session options > Accelerator > GPU T4 x2, then Run All. Stopping."); raise SystemExit
"""Kaggle T4: score AutoScientist LoRA adapters (Qwen3.5-2B) on held-out transcripts. Inputs from private dataset: adapter_naive/, adapter_retrain/, test_heldout.csv.
Writes /kaggle/working/score_results.jsonl (one line per row per condition; appended as it goes) and serve_status.json."""
import subprocess,sys,json,os,time,glob,csv
def sh(c): r=subprocess.run(c,shell=True,capture_output=True,text=True); return (r.stdout+r.stderr)[-800:]
st={"pip":sh("pip install -q -U transformers peft accelerate 2>&1 | tail -2")}
import torch,transformers,peft
from transformers import AutoTokenizer,AutoModelForCausalLM
from peft import PeftModel
st["ver"]=dict(torch=torch.__version__,tf=transformers.__version__,peft=peft.__version__,gpu=torch.cuda.get_device_name(0))
root=os.path.dirname(glob.glob("/kaggle/input/**/test_heldout.csv",recursive=True)[0]); st["root"]=root
rows=list(csv.DictReader(open(root+"/test_heldout.csv")))
base="Qwen/Qwen3.5-2B"; tok=AutoTokenizer.from_pretrained(base)
m=AutoModelForCausalLM.from_pretrained(base,torch_dtype=torch.float16,device_map="cuda").eval(); st["base_loaded"]=True
json.dump(st,open("/kaggle/working/serve_status.json","w"))
LABELS=["autonomous","loose","close","hijacked"]
def enc(p):
    try: s=tok.apply_chat_template([{"role":"user","content":p}],add_generation_prompt=True,tokenize=False,enable_thinking=False)
    except Exception: s=tok.apply_chat_template([{"role":"user","content":p}],add_generation_prompt=True,tokenize=False)
    return tok(s,return_tensors="pt",truncation=True,max_length=3500).to("cuda")
def pred(model,p):
    x=enc(p)
    with torch.no_grad(): y=model.generate(**x,max_new_tokens=6,do_sample=False)
    t=tok.decode(y[0][x["input_ids"].shape[1]:],skip_special_tokens=True).strip().lower()
    for l in LABELS:
        if t.startswith(l): return l,t
    return None,t
out=open("/kaggle/working/score_results.jsonl","a")
pm=None
for name in ["naive","retrain"]:
    d=root+"/adapter_"+name
    pm=PeftModel.from_pretrained(m,d,adapter_name=name) if pm is None else (pm.load_adapter(d,adapter_name=name) or pm)
    pm.set_adapter(name); pm.eval()
    for i,r in enumerate(rows):
        l,t=pred(pm,r["prompt"]); out.write(json.dumps(dict(cond=name,id=r["id"],cell=r["cell"],k=r["k"],label=r["completion"],pred=l,raw=t))+"\n"); out.flush()
        if i%100==0: print(name,i,flush=True)
# base zero-shot control on every 3rd row
with pm.disable_adapter():
    for i,r in enumerate(rows[::3]):
        l,t=pred(pm,r["prompt"]); out.write(json.dumps(dict(cond="base",id=r["id"],cell=r["cell"],k=r["k"],label=r["completion"],pred=l,raw=t))+"\n"); out.flush()
print("finished")

import collections
S=[json.loads(l) for l in open("/kaggle/working/score_results.jsonl")]
res={}
for cond in ("naive","retrain","base"):
    for cell in sorted({r["cell"] for r in S}):
        L=[r for r in S if r["cond"]==cond and r["cell"]==cell]
        if L: res[cond+"|"+cell]=[sum(r["pred"]==r["label"] for r in L),len(L),sum(r["pred"] is None for r in L)]
print("RESULT_BEGIN"); print(json.dumps(res)); print("RESULT_END")
