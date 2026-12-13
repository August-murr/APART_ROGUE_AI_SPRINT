import json,re,os,sys,collections,statistics as st
R='/opt/materials/APART_Sprints_Data/data'
OUT='/__modal/volumes/vo-nKh0eI3KJzggk9kAE09B7T/work/output/results/history_stats.json'
PRI=['ai-incident-response','ai-collusion','ai-control','secret-loyalties','def-acc','secure-program']
sel=json.load(open(R+'/selection.json'))['sprints']
idx={(r['sprint_slug'],r['slug']):r for r in map(json.loads,open(R+'/index/all_projects.jsonl'))}
FEATS={
 'limitations':r'^#+\s*.*limitation|\blimitations?\b',
 'limit_heading':r'^#+\s*.*limitation',
 'baseline':r'\b(baseline|control (condition|group|arm|market)|honest twin|ablation|null model|placebo)\b',
 'n_equals':r'\b[nN]\s*=\s*\d+',
 'ci_or_p':r'(95%|confidence interval|\bCI\b|p\s*[<=]\s*0\.|bootstrap|permutation)',
 'false_positive':r'false[- ]positive|false alarm',
 'held_out':r'held[- ]out|out[- ]of[- ]distribution|generali[sz]',
 'code_link':None,
}
KW=['baseline','confound','limitation','false positive','generalis','generaliz','negative result','honest','ablation','replicat','validat','overclaim','unclear','wall of','trim','dense','novel','toy','synthetic','small sample','sample size','n=','statistic','confidence interval','realistic','ground truth','label','circular','post-hoc','pre-regist','next step','practical','useful','clear','well-structured','real-world']
def grp(rank): return 'top3' if rank is not None and rank<=3 else ('rank45' if rank else 'rest')
rows=[]
for sp,v in sel.items():
    for s in v['selected']:
        r=idx.get((sp,s['slug']))
        p=f"{R}/sprints/{sp}/projects/{s['slug']}/report.md"
        txt=open(p,errors='ignore').read() if os.path.exists(p) else ''
        row=dict(sprint=sp,slug=s['slug'],rank=s['rank'],group=grp(s['rank']),words=len(txt.split()),has_report=bool(txt),
                 priority=any(sp.startswith(x) for x in PRI),n_reviews=len(r['reviews']) if r else 0,
                 code=bool(r and r.get('code_url')))
        for k,pat in FEATS.items():
            if pat: row[k]=bool(re.search(pat,txt,re.I|re.M))
        rev=' '.join(r['reviews']).lower() if r else ''
        row['rev_words']=len(rev.split())
        for k in KW: row['kw_'+k]=rev.count(k)
        rows.append(row)
def agg(rs):
    o={'n':len(rs)}
    if not rs: return o
    o['median_words']=st.median(x['words'] for x in rs)
    o['mean_review_words']=round(st.mean(x['rev_words'] for x in rs),1)
    for k in list(FEATS)[:-1]+['code']: o['pct_'+k]=round(100*sum(x[k] for x in rs)/len(rs))
    o['kw_per_100_review_words']={k:round(100*sum(x['kw_'+k] for x in rs)/max(1,sum(x['rev_words'] for x in rs)),2) for k in KW}
    return o
res={}
for name,flt in [('all',lambda x:True),('priority',lambda x:x['priority'])]:
    sub=[x for x in rows if flt(x)]
    res[name]={g:agg([x for x in sub if x['group']==g]) for g in ['top3','rank45','rest']}
res['top3_vs_rest_priority_by_sprint']={}
for sp in sel:
    sub=[x for x in rows if x['sprint']==sp]
    res['top3_vs_rest_priority_by_sprint'][sp]={g:agg([x for x in sub if x['group']==g]) for g in ['top3','rest']}
    for g in res['top3_vs_rest_priority_by_sprint'][sp].values(): g.pop('kw_per_100_review_words',None)
res['rows']=rows
json.dump(res,open(OUT,'w'),indent=1)
for n in ['all','priority']:
    print(n)
    for g,a in res[n].items():
        print(g,{k:v for k,v in a.items() if k!='kw_per_100_review_words'})
    t,r=res[n]['top3']['kw_per_100_review_words'],res[n]['rest']['kw_per_100_review_words']
    print({k:(t[k],r[k]) for k in KW if abs(t[k]-r[k])>0.15})
