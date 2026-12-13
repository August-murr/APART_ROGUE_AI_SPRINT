"""Kaggle T4 test: can an AutoScientist LoRA adapter (Qwen3.5-2B) be loaded and run? Writes /kaggle/working/serve_test.json"""
import subprocess,sys,json,os,time,glob
def sh(c): 
    r=subprocess.run(c,shell=True,capture_output=True,text=True); return (r.stdout+r.stderr)[-1500:]
out={"t0":time.time()}
out["pip"]=sh("pip install -q -U transformers peft accelerate 2>&1 | tail -3")
import torch,transformers,peft
out["ver"]=dict(torch=torch.__version__,tf=transformers.__version__,peft=peft.__version__,gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)
ad=[os.path.dirname(p) for p in glob.glob("/kaggle/input/**/adapter_config.json",recursive=True)]
out["adapter_dir"]=ad
try:
    from transformers import AutoTokenizer, AutoModelForCausalLM
    from peft import PeftModel
    base="Qwen/Qwen3.5-2B"
    tok=AutoTokenizer.from_pretrained(base)
    m=AutoModelForCausalLM.from_pretrained(base,torch_dtype=torch.float16,device_map="cuda")
    out["base_loaded"]=True
    prompts=["Session metadata: repo=foo/bar; events=12; pull request opened by bot account. Is the trigger mechanical or human? Answer with one word.","Say hello."]
    def gen(model):
        r=[]
        for p in prompts:
            x=tok.apply_chat_template([{"role":"user","content":p}],add_generation_prompt=True,return_tensors="pt",return_dict=True).to("cuda")
            y=model.generate(**x,max_new_tokens=20,do_sample=False)
            r.append(tok.decode(y[0][x["input_ids"].shape[1]:],skip_special_tokens=True))
        return r
    out["base_gen"]=gen(m)
    pm=PeftModel.from_pretrained(m,ad[0])
    out["adapter_loaded"]=True
    out["adapter_gen"]=gen(pm)
    out["differs"]=out["base_gen"]!=out["adapter_gen"]
except Exception as e:
    import traceback; out["error"]=traceback.format_exc()[-2000:]
out["t1"]=time.time()
json.dump(out,open("/kaggle/working/serve_test.json","w"),indent=1); print(json.dumps(out)[:3000])
