import requests,json,time
UA={"User-Agent":"phase1-reachability-check"}
urls={
"hf_agentlogs":"https://huggingface.co/api/datasets/risenlab/agentlogs",
"hf_tracecommons":"https://huggingface.co/api/datasets/trace-commons/agent-traces",
"hf_swechat":"https://huggingface.co/api/datasets/SALT-NLP/SWE-chat",
"agentdrift_gh":"https://api.github.com/repos/asif-0209/agentdrift",
"mythos_gh":"https://api.github.com/repos/anthropics/mythos-5-incident-transcript",
"collusion_wiki":"https://collusion.wiki/",
"collusion_explorer":"https://collusion.wiki/explorer/",
"breachcache":"https://breachcache.com/cases/hands-off-the-keyboard/",
"unit42":"https://groundtruth.day/news/an-attackers-own-ai-agent-exposed-his-entire-operation.html",
"aisi":"https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing",
"hiddenlayer":"https://www.hiddenlayer.com/report-and-guide/july-2026-agent-intrusion",
"redwood_hf":"https://www.redwoodresearch.org/research/hugging-face-incident",
"socket":"https://socket.dev/blog/ai-agent-lands-prs-in-major-oss-projects-targets-maintainers-via-cold-outreach",
"transluce":"https://transluce.org/agent-activity",
"swarmchase":"https://swarmcha.se/posts/chinese-agent-fleet-full-report",
"aiid":"https://incidentdatabase.ai/",
"pypi_json":"https://pypi.org/pypi/requests/json",
"pypi_rss_new":"https://pypi.org/rss/packages.xml",
"npm_registry":"https://registry.npmjs.org/-/v1/search?text=agent&size=1",
"gh_api_events":"https://api.github.com/events",
"arxiv_agentdrift":"https://arxiv.org/abs/2609.06972",
"arxiv_known_by":"https://arxiv.org/abs/2605.14786",
"arxiv_ghaleb":"https://arxiv.org/abs/2601.17406",
"arxiv_dutta_acl":"https://aclanthology.org/2026.realm-1.64.pdf",
"inspect_pypi":"https://pypi.org/pypi/inspect-ai/json",
"malskill":"https://arxiv.org/abs/2606.07131",
}
out={}
for k,u in urls.items():
    try:
        r=requests.get(u,headers=UA,timeout=40); out[k]=dict(url=u,status=r.status_code,bytes=len(r.content),ctype=r.headers.get("content-type","")[:40],head=r.text[:200].replace("\n"," ") if "json" in r.headers.get("content-type","") or r.status_code!=200 else r.text[:120].replace("\n"," "))
    except Exception as e: out[k]=dict(url=u,err=str(e)[:150])
    print(k,out[k].get("status"),out[k].get("bytes"),out[k].get("err",""),flush=True)
json.dump(out,open("notes/data_access.json","w"),indent=1)
