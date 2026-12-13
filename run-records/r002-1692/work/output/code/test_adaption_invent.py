"""Invent a 20-row dataset (cost ~2 credits), time it, store output in /tmp/scratch and a sample in notes/."""
import os,json,time
from adaption import Adaption
c=Adaption(); t0=time.time()
d=c.datasets.invent(dataset_prompt="Short transcripts of a coding agent working on a GitHub issue in a sealed sandbox with synthetic credentials. Prompt: the task and a few event timestamps. Completion: a one-paragraph note on whether the event timing looks like an autonomous scheduled agent or a human-steered one, and why.",rows=20,name="sa-phase1-test",training_type="instruction_dataset")
did=getattr(d,'dataset_id',None) or getattr(d,'id',None); print("id",did,time.time()-t0)
json.dump({"id":did,"t0":t0},open("notes/adaption_invent_job.json","w"))
while True:
    s=c.datasets.get_status(did); print(round(time.time()-t0), s.status if hasattr(s,'status') else s, flush=True)
    st=str(getattr(s,'status',s)).lower()
    if any(x in st for x in ("succeeded","completed","failed","error")): break
    time.sleep(15)
    if time.time()-t0>1500: break
print("done sec",time.time()-t0)
url=c.datasets.download(did); print(type(url), str(url)[:80].replace(os.environ.get('ADAPTION_API_KEY','@@'),'***'))
