"""Build a >=1,000-row SFT CSV from AgentLogs sessions for the AutoScientist cost test.
prompt = session metadata WITHOUT trigger type; completion = trigger group (mechanical/human) by my mapping. Real platform data, public CC BY."""
import json,urllib.request as u,datetime as dt,random,csv,collections
random.seed(1)
B="https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&split=train&length=100&config=agent_sessions"
MECH={'fix_failed_workflow','api_call_received','review-request'}
HUM={'new_agent_task_button_repo_overview','issue_assignment','issues_agent_assignment','pull_request_comment','pull_request_comment_non_copilot_pull_request','pull_request_review','code_review_fix_with_copilot'}
P=lambda s: dt.datetime.fromisoformat(s)
rows=[]
offs=random.sample(range(0,635000,100),24)
for o in offs:
    try: rows+=[r['row'] for r in json.load(u.urlopen(f"{B}&offset={o}",timeout=60))['rows']]
    except Exception as e: print('err',o,e)
out=[];cnt=collections.Counter()
for r in rows:
    t=(r.get('event') or {}).get('type'); g='mechanical' if t in MECH else 'human' if t in HUM else None
    if not g or not r.get('created_at') or not r.get('completed_at'): continue
    c,e=P(r['created_at']),P(r['completed_at'])
    p=(f"Session title: {r.get('name')}\nState: {r.get('state')}\nDuration seconds: {int((e-c).total_seconds())}\n"
       f"Start hour UTC: {c.hour}, weekday: {c.weekday()}\nPremium requests: {r.get('premium_requests')}\nError present: {bool(r.get('error'))}\n"
       f"Which kind of trigger started this agent session: mechanical (automated) or human?")
    out.append((p,g)); cnt[g]+=1
random.shuffle(out)
print(len(rows),len(out),cnt)
json.dump({'fetched':len(rows),'kept':len(out),'groups':cnt},open('output/results/sft_data_build.json','w'))
with open('/tmp/scratch/sft_train.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['prompt','completion']); w.writerows(out[:1200])
with open('/tmp/scratch/sft_heldout.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['prompt','completion']); w.writerows(out[1200:])
print('train',min(len(out),1200),'heldout',max(0,len(out)-1200))
