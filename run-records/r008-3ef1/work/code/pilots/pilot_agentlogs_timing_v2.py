"""Pilot (n~500 sessions, 5 offsets x 100 rows from HF rows API): does a timing-only feature (session duration, queue delay) separate
mechanical-trigger from human-initiated-trigger sessions, and Claude-vs-GPT backed sessions? AUC by rank statistic. Pilot only, not a result claim."""
import json,urllib.request as u,datetime as dt,collections,math
def g(url): return json.load(u.urlopen(url,timeout=60))
B="https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&split=train&length=100&config=agent_sessions"
rows=[]
for off in [0,150000,300000,450000,600000]: rows+=[r['row'] for r in g(f"{B}&offset={off}")['rows']]
json.dump(rows,open('/tmp/scratch/pilot_rows.json','w'))
P=lambda s: dt.datetime.fromisoformat(s.replace('Z','+00:00')) if s else None
MECH={'fix_failed_workflow','api_call_received','review-request'}
HUM={'new_agent_task_button_repo_overview','issue_assignment','issues_agent_assignment','pull_request_comment','pull_request_comment_non_copilot_pull_request','pull_request_review','code_review_fix_with_copilot'}
def auc(a,b):  # P(a>b)
    if not a or not b: return None
    allv=sorted([(x,0) for x in a]+[(x,1) for x in b]); r=0; ranks={}
    i=0
    while i<len(allv):
        j=i
        while j+1<len(allv) and allv[j+1][0]==allv[i][0]: j+=1
        for k in range(i,j+1): ranks[k]=(i+j)/2+1
        i=j+1
    ra=sum(ranks[k] for k,(v,l) in enumerate(allv) if l==0)
    return (ra-len(a)*(len(a)+1)/2)/(len(a)*len(b))
dur=[];lab=[];mod=[]
for r in rows:
    c,e=P(r.get('created_at')),P(r.get('completed_at'))
    if not c or not e: continue
    t=(r.get('event') or {}).get('type')
    d=(e-c).total_seconds()
    m=r.get('model') or ''
    dur.append(d);lab.append('mech' if t in MECH else 'hum' if t in HUM else 'other');mod.append('claude' if 'claude' in m else 'gpt' if 'gpt' in m else 'none')
import collections as C
out={'event_type_counts_by_group':{g:dict(C.Counter(((r.get('event') or {}).get('type')) for r in rows if (((r.get('event') or {}).get('type')) in MECH)==(g=='mech') and (((r.get('event') or {}).get('type')) in HUM)==(g=='hum') and ((g=='other') == (((r.get('event') or {}).get('type')) not in MECH|HUM) or g!='other'))) for g in ('mech','hum','other')},'n_rows':len(rows),'n_with_times':len(dur),'label_counts':collections.Counter(lab),'model_counts':collections.Counter(mod)}
mech=[d for d,l in zip(dur,lab) if l=='mech'];hum=[d for d,l in zip(dur,lab) if l=='hum']
med=lambda x: sorted(x)[len(x)//2] if x else None
out['median_dur_s']={'mech':med(mech),'hum':med(hum)}; out['auc_dur_mech_gt_hum']=auc(mech,hum); out['n_mech']=len(mech);out['n_hum']=len(hum)
cl=[d for d,m in zip(dur,mod) if m=='claude'];gp=[d for d,m in zip(dur,mod) if m=='gpt']
out['median_dur_s_model']={'claude':med(cl),'gpt':med(gp)}; out['auc_dur_claude_gt_gpt']=auc(cl,gp);out['n_claude']=len(cl);out['n_gpt']=len(gp)
json.dump(out,open('output/results/pilot_agentlogs_timing_v2.json','w'),indent=1,default=str);print(json.dumps(out,default=str,indent=1))
