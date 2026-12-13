"""Free estimates only: Adaptive Data preference_pairs / instruction on 100 rows; AS augmentation estimate unavailable."""
import json
from adaption import Adaption
c=Adaption(); out={}
u=c.datasets.upload_file('/tmp/scratch/ad100.csv'); c.datasets.wait_for_completion(u.dataset_id)
for name,kw in [('instruction',{}),('pairs',{'training_type':'preference_pairs'})]:
    try:
        r=c.datasets.run(u.dataset_id,column_mapping={"prompt":"prompt","completion":"completion"},estimate=True,**kw); out[name]={k:v for k,v in json.loads(r.model_dump_json()).items() if k in('estimated_minutes','estimated_credits_consumed','estimate')}
    except Exception as e: out[name]='ERR '+str(e)[:300]
json.dump(out,open('output/results/adaptive_data_estimates.json','w'),indent=1); print(out)
