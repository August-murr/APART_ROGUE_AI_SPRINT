"""Score two AutoScientist LoRA adapters (Qwen3.5-2B) + base control on held-out transcripts. One T4, root, internet.
Inputs (relative): adapter_naive/, adapter_retrain/, test_heldout.csv. Outputs: out/score_results.jsonl (resumable), out/status.json, out/result_summary.json"""
import subprocess,json,os,csv,collections
os.makedirs("out",exist_ok=True)
def sh(c): r=subprocess.run(c,shell=True,capture_output=True,text=True); return (r.stdout+r.stderr)[-600:]
st={"pip":sh("pip install -q -U transformers peft accelerate 2>&1 | tail -2")}
import torch,transformers,peft
from transformers import AutoTokenizer,AutoModelForCausalLM
from peft import PeftModel
assert torch.cuda.is_available(),"NO GPU"
st["ver"]=dict(torch=torch.__version__,tf=transformers.__version__,peft=peft.__version__,gpu=torch.cuda.get_device_name(0))
rows=list(csv.DictReader(open("test_heldout.csv")))
base="Qwen/Qwen3.5-2B"; tok=AutoTokenizer.from_pretrained(base)
m=AutoModelForCausalLM.from_pretrained(base,torch_dtype=torch.float16,device_map="cuda").eval(); st["base_loaded"]=True
json.dump(st,open("out/status.json","w"))
LABELS=["autonomous","loose","close","hijacked"]
def enc(p):
    msg=[{"role":"user","content":p}]
    try: s=tok.apply_chat_template(msg,add_generation_prompt=True,tokenize=False,enable_thinking=False)
    except Exception: s=tok.apply_chat_template(msg,add_generation_prompt=True,tokenize=False)
    return tok(s,return_tensors="pt",truncation=True,max_length=3500).to("cuda")
def pred(model,p):
    x=enc(p)
    with torch.no_grad(): y=model.generate(**x,max_new_tokens=6,do_sample=False)
    t=tok.decode(y[0][x["input_ids"].shape[1]:],skip_special_tokens=True).strip().lower()
    for l in LABELS:
        if t.startswith(l): return l,t
    return None,t
P="out/score_results.jsonl"
done=set()
if os.path.exists(P):
    for l in open(P): r=json.loads(l); done.add((r["cond"],r["id"]))
out=open(P,"a")
def run(pm,cond,rs):
    for i,r in enumerate(rs):
        if (cond,r["id"]) in done: continue
        l,t=pred(pm,r["prompt"]); out.write(json.dumps(dict(cond=cond,id=r["id"],cell=r["cell"],k=r["k"],label=r["completion"],pred=l,raw=t))+"\n"); out.flush()
        if i%50==0: print(cond,i,len(rs),flush=True)
pm=None
for name in ["naive","retrain"]:
    d="adapter_"+name
    if pm is None: pm=PeftModel.from_pretrained(m,d,adapter_name=name)
    else: pm.load_adapter(d,adapter_name=name)   # returns a load result; keep pm
    pm.set_adapter(name); pm.eval()
    run(pm,name,rows)
with pm.disable_adapter():
    run(pm,"base",rows[::3])
S=[json.loads(l) for l in open(P)]; res={}
for cond in ("naive","retrain","base"):
    for cell in sorted({r["cell"] for r in S}):
        L=[r for r in S if r["cond"]==cond and r["cell"]==cell]
        if L: res[cond+"|"+cell]=[sum(r["pred"]==r["label"] for r in L),len(L),sum(r["pred"] is None for r in L)]
json.dump(res,open("out/result_summary.json","w")); print("finished",res)
