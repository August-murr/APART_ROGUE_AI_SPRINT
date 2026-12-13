"""Assemble output/PROPOSALS_V2.md from parts in /tmp/scratch (written by hand) with measured fields substituted."""
import json,re,sys
R=lambda p:open(p).read()
head=R('/tmp/scratch/head.md'); summ=R('/tmp/scratch/summary.md'); body=R('/tmp/scratch/body.md'); props=R('/tmp/scratch/props.md'); fit=R('/tmp/scratch/fit.md'); tail=R('/tmp/scratch/tail.md')
sub=json.load(open('/tmp/scratch/subs.json'))
for k in range(1,6): props=props.replace(f'@@CP{k}@@',R(f'/tmp/scratch/cp{k}.md'))
doc=head+summ+body+props+tail+"\n"+fit
for k,v in sub.items(): doc=doc.replace(k,v)
open('output/PROPOSALS_V2.md','w').write(doc); print(len(doc.split()),'words'); print(re.findall(r'@@\w+@@',doc))
