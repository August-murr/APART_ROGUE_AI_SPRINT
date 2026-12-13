"""Pilot: human follow-up latency after copilot_work_finished in AgentLogs PR timelines (first ~3000 contiguous events from 3 offsets). Logs output/results/pilot_human_latency.json"""
import json,urllib.request as u,datetime as dt,collections,statistics
def g(url): return json.load(u.urlopen(url,timeout=60))
B="https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&config=pull_request_timelines&split=train&length=100"
P=lambda s: dt.datetime.fromisoformat(s.replace('Z','+00:00')) if s else None
ev=[]
for off0 in [0,3000000,6000000]:
    for k in range(10):
        try: ev+= [r['row'] for r in g(f"{B}&offset={off0+k*100}")['rows']]
        except Exception as e: print('err',off0,k,str(e)[:80])
byPR=collections.defaultdict(list)
for e in ev: byPR[(e['pull_request'] or {}).get('id')].append(e)
gaps=[];types=collections.Counter(); n_pr_with_finish=0
for pid,es in byPR.items():
    es=sorted(es,key=lambda e:e['event_index'])
    fin=[e for e in es if e['event']=='copilot_work_finished']
    if fin: n_pr_with_finish+=1
    for f in fin:
        t0=P(f['created_at'])
        nxt=[e for e in es if e['event_index']>f['event_index'] and P(e['created_at']) and (e.get('actor') or {}).get('type')=='user']
        if nxt:
            types[nxt[0]['event']]+=1; gaps.append((P(nxt[0]['created_at'])-t0).total_seconds())
q=lambda xs,p: sorted(xs)[int(p*(len(xs)-1))] if xs else None
out=dict(n_events=len(ev),n_pr=len(byPR),n_pr_with_finish=n_pr_with_finish,n_gaps=len(gaps),next_human_event_types=types.most_common(6),
 gap_seconds_quantiles={p:q(gaps,p) for p in (0.1,0.25,0.5,0.75,0.9)})
json.dump(out,open('output/results/pilot_human_latency.json','w'),indent=1); print(json.dumps(out,indent=1))
