"""v2: gap from copilot_work_finished to next human COMMENT/REVIEW event; 4 offsets x 3000 contiguous events; PRs touching window edges dropped (possibly truncated timelines); bootstrap 95% CI over gaps."""
import json,urllib.request as u,datetime as dt,collections,random
def g(url): return json.load(u.urlopen(url,timeout=60))
B="https://datasets-server.huggingface.co/rows?dataset=risenlab/agentlogs&config=pull_request_timelines&split=train&length=100"
P=lambda s: dt.datetime.fromisoformat(s.replace('Z','+00:00')) if s else None
gaps=[];nPR=0;nev=0
for off0 in [0,2000000,4000000,6000000]:
    ev=[]
    for k in range(30):
        try: ev+=[r['row'] for r in g(f"{B}&offset={off0+k*100}")['rows']]
        except Exception as e: print('err',off0,k,str(e)[:60])
    nev+=len(ev)
    pid=lambda e:(e['pull_request'] or {}).get('id')
    edge={pid(ev[0]),pid(ev[-1])}
    by=collections.defaultdict(list)
    for e in ev:
        if pid(e) not in edge: by[pid(e)].append(e)
    nPR+=len(by)
    for es in by.values():
        es.sort(key=lambda e:e['event_index'])
        for f in [e for e in es if e['event']=='copilot_work_finished']:
            nx=[e for e in es if e['event_index']>f['event_index'] and (e.get('actor') or {}).get('type')=='user' and e['event'] in('commented','reviewed') and e.get('created_at')]
            if nx: gaps.append((P(nx[0]['created_at'])-P(f['created_at'])).total_seconds())
q=lambda xs,p: sorted(xs)[int(p*(len(xs)-1))]
random.seed(0)
def bq(p):
    r=sorted(q([random.choice(gaps) for _ in gaps],p) for _ in range(1000)); return [r[25],r[975]]
out=dict(n_events=nev,n_pr_complete=nPR,n_gaps=len(gaps),quantiles={p:q(gaps,p) for p in (.25,.5,.75,.9)},boot95={p:bq(p) for p in (.25,.5,.75,.9)})
json.dump(out,open('output/results/pilot_human_latency_v2.json','w'),indent=1); print(json.dumps(out))
