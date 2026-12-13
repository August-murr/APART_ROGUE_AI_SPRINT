"""Phase-1 data access probes: small samples only (HF datasets-server rows API, GitHub raw). Writes notes/data_samples.json"""
import json,urllib.request as u,collections,random
def g(url): return json.load(u.urlopen(url,timeout=60))
out={}
B="https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&split=train&length=100"
rows=[]
for off in [0,200000,400000,600000]:
    try: rows+= [r['row'] for r in g(f"{B}&config=agent_sessions&offset={off}")['rows']]
    except Exception as e: out['err_sess_%d'%off]=str(e)
out['sess_n']=len(rows)
out['sess_event']=collections.Counter(str(r.get('event')) for r in rows).most_common(8)
out['sess_model']=collections.Counter(str(r.get('model')) for r in rows).most_common(8)
out['sess_user_type']=collections.Counter(str((r.get('user') or {}).get('type')) for r in rows).most_common()
out['sess_remote_steerable']=collections.Counter(str(r.get('remote_steerable')) for r in rows).most_common()
out['sess_state']=collections.Counter(str(r.get('state')) for r in rows).most_common(6)
tr=[]
for off in [0,100000,200000,300000]:
    try: tr+= [r['row'] for r in g(f"{B}&config=agent_tasks&offset={off}")['rows']]
    except Exception as e: out['err_task_%d'%off]=str(e)
out['task_n']=len(tr)
out['task_automation_id_present']=sum(1 for r in tr if r.get('automation_id'))
out['task_custom_agent_present']=sum(1 for r in tr if r.get('custom_agent'))
out['task_creator_type']=collections.Counter(str((r.get('creator') or {}).get('type')) for r in tr).most_common()
out['task_collab_present']=sum(1 for r in tr if r.get('agent_collaborators'))
t=g("https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&config=pull_request_timelines&split=train&offset=0&length=100")['rows']
out['timeline_events']=collections.Counter(r['row']['event'] for r in t).most_common(10)
out['timeline_actor_example']=[r['row']['actor'] for r in t[:3]]
# agentdrift
ts=g("https://raw.githubusercontent.com/asif-0209/agentdrift/main/data/dataset_stats.json") if False else None
json.dump(out,open('notes/data_samples.json','w'),indent=1,default=str); print(json.dumps(out,indent=1,default=str)[:3500])
