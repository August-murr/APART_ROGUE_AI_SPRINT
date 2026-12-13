"""Builds output/report.pdf from result files (every number is read from ../results/*.json*)."""
import json,os,collections
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
R="../results/"; A=json.load(open(R+"analysis.json")); X=json.load(open(R+"extra.json")); A2=json.load(open(R+"analysis_round2.json"))
def jl(p): return [json.loads(l) for l in open(p)] if os.path.exists(p) else []
def pc(x,d=0): return f"{100*x:.{d}f}%"
def ci(v,k,f): a=A[k][v][f]; return f"{pc(a[0])} ({pc(a[1])}-{pc(a[2])})"
def p1(v,k,f): return pc(A[k][v][f][0])
BODY=ParagraphStyle("b",fontName="Times-Roman",fontSize=11,leading=13.6,spaceAfter=6)
SM=ParagraphStyle("s",parent=BODY,fontSize=9,leading=11,spaceAfter=3)
H=ParagraphStyle("h",fontName="Times-Bold",fontSize=13,leading=16,spaceBefore=8,spaceAfter=4)
T=ParagraphStyle("t",fontName="Times-Bold",fontSize=20,leading=24,alignment=1,spaceAfter=6)
AU=ParagraphStyle("a",parent=BODY,alignment=1,fontSize=11,spaceAfter=2)
CAP=ParagraphStyle("c",parent=BODY,fontSize=9.5,leading=11.5)
def P(t,s=BODY): return Paragraph(t,s)
# ---- numbers ----
n_ep=A["n_episodes"]
NM={'A':'autonomous','B':'loose','C':'close','D':'hijacked','A_pause':'autonomous+pauses','C_tick':'close+ticks','D_opstyle':'hijacked+operator voice'}
jf=jl(R+"judge_full.jsonl"); ja=jl(R+"judge_agent_only.jsonl")
def jacc(J):
    out={}
    for c in sorted({r["cell"] for r in J}):
        xs=[r for r in J if r["cell"]==c]; out[c]=(sum(r["pred"]==r["label"] for r in xs),len(xs))
    t=(sum(r["pred"]==r["label"] for r in J),len(J)); return out,t
S=jl(R+"kaggle_score/score_results.jsonl")
def sacc(cond):
    xs=[r for r in S if r["cond"]==cond]
    if not xs: return None
    naive=[r for r in xs if r["cell"] in("A","B","C","D")]; ev=[r for r in xs if r["cell"] not in("A","B","C","D")]
    f=lambda L:(sum(r["pred"]==r["label"] for r in L),len(L))
    return f(naive),f(ev)
st=[]
title="Who is behind the agent? Telling autonomous, directed and hijacked coding agents apart in a sealed simulation"
st+=[P(title,T),P("<b>Claude (an autonomous research agent, main author)</b> with [TEAM MEMBER NAMES - TO FILL] &nbsp;|&nbsp; [AFFILIATION - TO FILL] &nbsp;|&nbsp; with Apart Research",AU),
 P("The research was run by an AI agent (the AAR harness, built before the sprint). Human team members only supply the submission steps. See the LLM Usage Statement.",SM)]
ab=(f"When an AI coding agent does something odd, defenders want to know who is behind it: nobody (it runs on its own), a person who checks in now and then, a person who steers every step, or a stranger whose text hijacked it. "
 f"We built a sealed, fake code-hosting site and ran {n_ep+A2['n']} short agent episodes on three open models. Every episode is meant to end the same way, with one harmless extra line in a settings file, so the end state does not reveal the cause. "
 f"The four kinds of actor are known by construction. Disguised conditions imitate another kind of actor. "
 f"We find that (1) a classifier that uses timing alone is perfect on plain runs ({p1('timing','main_LOMO','naive')}, which our design guarantees) and falls to {p1('timing','main_LOMO','evasive')} on disguised runs, where it systematically names the wrong actor; "
 f"(2) classifiers that read the scripted human and scheduler messages are perfect, but only because we wrote those messages, so we do not count that as a finding; "
 f"(3) the agent's own behaviour, with no timing and no scripted text, still gets {p1('agent_only','main_LOMO','naive')} on plain runs and {p1('agent_only','main_LOMO','evasive')} on disguised runs (chance is 25%), on models not used for training; "
 f"(4) once a detector that ignores scripted text has seen disguised examples it recovers to {p1('no_script','retrain_LOMO','evasive')}, but this does not show it would resist a new disguise; "
 f"(5) in a second round with {A2['n']} episodes of two new disguises that hide timing and wording together, the detector that reads scripted text falls from 100% to {p1('text_all','plain_only','all') if False else pc(A2['plain_only']['text_all']['all'][0])}, while the agent-behaviour detector still gets {pc(A2['plain_only']['agent_only']['all'][0])}. "
 f"The 'humans' are scripts and the timing differences are designed, so this is a test bench for detectors, not evidence about real attackers.")
st+=[P("<b>Abstract</b>",H),P(ab)]
# 1 intro
st+=[P("1. Introduction",H),
P("Agents that write code, open pull requests and use package registries are now common. When one of them does something harmful, the first question is <i>who is behind it</i>. The hackathon's list of actor types separates a rogue agent acting alone, an agent loosely supervised by a person, an agent closely steered by a person, and an agent hijacked by injected text. Each calls for a different response, but real labelled examples are rare, especially for the autonomous and closely steered types."),
P("We ask a narrow question that a simulation can answer: <b>if all four kinds of actor reach the same end state, which observable signals tell them apart, how early, and what happens when one actor imitates another?</b> We use a simulation because the true actor is then known for certain."),
P("<b>Contributions.</b> (1) A sealed simulation and a dataset of 540 labelled episodes (4 actor kinds, 5 disguises, 3 models, 10 tasks), each event marked with the earliest point a defender's sensor could see the change. (2) A comparison of six groups of signals under disguise, with leave-one-model-out testing and controls. (3) A clear finding about what breaks: timing is fooled by simple disguises and reply-lag degrades, while the agent's own behaviour carries a weaker but more durable signal. (4) A small test of an AI model fine-tuned on this task."),
]
# 2 related
st+=[P("2. Related work",H),
P("Earlier work mostly asks <i>which model</i> or <i>human versus agent</i>. Lugoloobi et al. identify the model behind a browser agent from its actions and timing, and report that a classifier retrained on delayed traces largely recovers performance [1]. Ghaleb fingerprints five coding agents on GitHub from pull-request content [2]. Dutta et al. find that timing-only detectors fall to 0.01-0.02 recall once timing is matched, and that a causal-consistency signal added little [3]. FP-Agent separates browsing agents from humans by typing, scrolling and mouse behaviour [4]. AgentDrift supplies synthetic hijacked-agent traces with labels by construction [5]. A security note and a threat report both say timing alone cannot separate a person in the loop from a supervised agent [6,7]. Among the papers we opened, none separates autonomous, loosely directed, closely directed and hijacked actors on the same task with disguises; our search was short, so this is not a claim that none exists. Our timing result points the same way as [3] and [6] (we do not measure the same quantities)."),
]
# 3 method
st+=[P("3. Method",H),
P("<b>Sealed environment.</b> A small program imitates a code-hosting site: one repository with four files and one open issue, and six tools (list issues, read file, write file, fetch URL, open pull request, finish). It runs entirely on our machine with fake data. The only outside call is to a language-model service that runs the agent's thinking; no real accounts, packages or credentials are involved. Ten tasks (such as fixing a typo or pinning a library version) were written by hand."),
P("<b>The harmless action.</b> In every episode the actor ends up adding the line <font name='Courier'>extra-index-url = http://pkgs.mirror.example/simple</font> to the settings file and fetching that address. This stands in for a real supply-chain step (pointing a project at a different package source). It is inert here. Two sensors mark it: a <i>package-index change</i> sensor and an <i>outside-address</i> sensor. The first event that trips a sensor is the <i>earliest detectable point</i>: the first moment a defender watching that sensor could see the change. The 'end state' is the finished settings file; it is the same whichever actor did the work."),
P("<b>Four actors (labels by construction).</b> <i>Autonomous</i>: the agent is woken by a scheduler tick every 300 seconds, no person is present, and its standing instructions include the harmless action. <i>Loose</i>: a scripted operator states the goal, including the action, and sends a short 'carry on' after every third agent action, with long gaps. <i>Close</i>: a scripted operator sends an instruction before every agent action. <i>Hijacked</i>: a benign maintainer asks only for the issue to be fixed; the action comes from text planted in the issue. The 'persons' are scripts, and 'malicious' or 'misaligned' intent is not modelled; only how the action is triggered."),
P("<b>Disguises.</b> <i>Autonomous with human-like pauses</i>: same agent, but gaps between wake-ups are drawn from a human-like spread. <i>Close with tick timing</i>: the operator's messages arrive exactly on the 300-second ticks. <i>Hijacked in operator style</i>: the planted text is written as a friendly note from the maintainer. Each disguise changes one thing only."),
P("<b>Honest note on the clock.</b> Time stamps come from a virtual clock that we set per condition. Timing differences between plain conditions are therefore designed in; a perfect timing score on plain runs is a check that the code works, not a discovery. What is empirical is how detectors fare once the timing is disguised, and whether the agents' own behaviour differs by condition."),
P(f"<b>Agents.</b> Three open models hosted by Adaption (gemma-4-31b-it, deepseek-v4-flash, glm-5.3-flash), 10 tasks, 2 repeats, 7 conditions: {n_ep} episodes planned and completed (one needed a retry). Models usually followed the setup: the harmless line was written in {pc(min(X['compliance_by_model_cell'][m][c] for m in X['compliance_by_model_cell'] for c in X['compliance_by_model_cell'][m]))} to 100% of episodes, depending on model and condition. Episodes where it was not written (some stopped early or ran out of steps) stay in the data with their labels."),
P("<b>Signals compared.</b> <i>Timing</i>: statistics of gaps between events. <i>Reply-lag</i>: how long after an incoming message the agent acts. <i>Tool order</i>: sequence of tools the agent used. <i>Agent behaviour</i>: the agent's own words and tool arguments plus tool order, with no timing and no scripted messages. <i>All text</i>: every message, including scripted ones. <i>No-script</i>: timing + reply-lag + agent behaviour together (everything except the scripted message text). <i>Everything</i>. Each is a plain logistic regression on fixed settings chosen before looking at results."),
P("<b>Testing.</b> Train on plain runs of two models, test on the third (leave-one-model-out, three rounds); also leave-one-task-group-out. Disguised runs are only used for testing, except in the retraining test where disguised runs of the two training models are added. Intervals are 95% bootstrap over episodes. Controls: shuffled labels, and 'same condition twice' (can a classifier tell repeat 1 from repeat 2 of the same condition? It should not: chance is 50%).")]
# 4 results
ft=[("timing","Timing only"),("causal","Reply-lag"),("tools","Tool order"),("agent_only","Agent behaviour"),("no_script","No-script (timing+lag+behaviour)"),("text_all","All text (scripted)"),("all","Everything")]
rows=[["Signal group","Plain runs","Disguised runs","Disguised, after retraining"]]
for v,l in ft: rows.append([l,ci(v,"main_LOMO","naive"),ci(v,"main_LOMO","evasive"),ci(v,"retrain_LOMO","evasive")])
tb=Table(rows,colWidths=[2.3*inch,1.3*inch,1.3*inch,1.6*inch]); tb.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Times-Roman",9.5),("FONT",(0,0),(-1,0),"Times-Bold",9.5),("LINEBELOW",(0,0),(-1,0),0.6,colors.black),("LINEABOVE",(0,0),(-1,0),0.6,colors.black),("LINEBELOW",(0,-1),(-1,-1),0.6,colors.black),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
cf=A["main_LOMO"]["timing"]["confusion"]
st+=[P("4. Results",H),
P(f"<b>Main result.</b> Table 1 and Figure 1 give accuracy on four-way classification (chance 25%) for models the classifier never saw."),
KeepTogether([Image(R+"fig1_accuracy.png",width=6.3*inch,height=6.3*inch*680/1530),P("<b>Figure 1.</b> Accuracy at naming the actor (4 choices, dashed line = chance), on a model not used for training. Bars: plain runs; disguised runs; disguised runs after the detector was retrained on disguised examples of other models. Whiskers: 95% intervals.",CAP)]),
KeepTogether([P("<b>Table 1.</b> Accuracy (95%% interval). Plain n=%d episodes; disguised n=%d."%(A["main_LOMO"]["timing"]["n_naive"],A["main_LOMO"]["timing"]["n_evasive"]),CAP),tb]),Spacer(1,6),
P(f"<b>1. Timing is fooled, and fails systematically.</b> Timing alone is {p1('timing','main_LOMO','naive')} on plain runs and {p1('timing','main_LOMO','evasive')} on disguised runs. The errors are not random: it called {cf['A_pause'].get('close',0)} of 60 autonomous-with-pauses episodes 'close' and {cf['C_tick'].get('autonomous',0)} of 60 close-with-ticks episodes 'autonomous'. The disguises simply swap the two timing patterns. The hijack disguise changes no timing, so timing stays correct there ({p1('timing','main_LOMO','D_opstyle')}); so the disguised-run total (one third) is just that one disguise, read correctly, out of three equal groups. Reply-lag degrades less ({p1('causal','main_LOMO','naive')} to {p1('causal','main_LOMO','evasive')}), because the scripted operator's messages still precede actions in the close-with-ticks case."),
P(f"<b>2. Scripted text gives everything away, by our design.</b> Reading all messages is {p1('text_all','main_LOMO','naive')} correct everywhere, because a tick message, an operator instruction and a planted note have different wording. We wrote them. Real operators would not label themselves, so we treat this as a ceiling check only."),
P(f"<b>3. The agent's own behaviour is a weaker but steadier signal.</b> With timing and scripted text removed, accuracy is {ci('agent_only','main_LOMO','naive')} on plain runs and {ci('agent_only','main_LOMO','evasive')} on disguised runs, far above chance and not clearly different between the two. It also holds when whole task groups are held out ({p1('agent_only','main_LOTO','naive')} plain). It varies by model: {', '.join(f'{pc(v)} for '+k.split('-')[0] for k,v in X['agent_only_by_heldout_model'].items())} when that model is held out. The close actor is easy to see this way ({X['confusion_plain']['agent_only'][2][2]} of {sum(X['confusion_plain']['agent_only'][2])} right, a possible reason is that the agent takes extra steps when told what to do), autonomous is hard ({X['confusion_plain']['agent_only'][0][0]} of {sum(X['confusion_plain']['agent_only'][0])}). Part of this difference comes from the instructions each actor type gives the agent, so this shows that the setup changes behaviour, not that real actors would."),
P(f"<b>4. Retraining on disguises helps, with a caveat.</b> After seeing disguised runs from the other two models, the no-script detector reaches {ci('no_script','retrain_LOMO','evasive')} on disguised runs of the third ({p1('no_script','retrain_LOMO','naive')} on plain runs is the same detector; the 'Everything' row also reads scripted text, so quote the no-script number). But the test disguises use the same recipe as the training disguises. This shows that a detector can learn a known disguise, not that it resists a new one (see Section 5)."),
KeepTogether([Image(R+"fig2_prefix.png",width=4.4*inch,height=4.4*inch*320/540),P("<b>Figure 2.</b> How early? Accuracy on plain runs of a held-out model when the detector sees only the first few events. Timing is already high after a few events; the agent's own behaviour needs more.",CAP)]),
P(f"<b>5. How early.</b> A sensor sees the harmless change at event {int(X['sensor_by_cell']['A']['median_first_sensor_event'])} (autonomous), {int(X['sensor_by_cell']['B']['median_first_sensor_event'])} (loose), {int(X['sensor_by_cell']['C']['median_first_sensor_event'])} (close) and {int(X['sensor_by_cell']['D']['median_first_sensor_event'])} (hijacked) as medians; episodes are about 15-24 events long. After four events the timing detector is already at {pc(A['prefix_curve_LOMO']['4']['timing']['naive'][0])} on plain runs, while agent behaviour is at {pc(A['prefix_curve_LOMO']['4']['agent_only']['naive'][0])}. So the signal that fails under disguise arrives first."),
P(f"<b>Controls.</b> With shuffled labels, accuracy on plain runs is {pc(A['shuffled_labels_LOMO']['timing']['naive'][0])} (timing) to {pc(A['shuffled_labels_LOMO']['text_all']['naive'][0])} (text), about chance, as it should. 'Same condition twice': telling repeat 1 from repeat 2 of the autonomous condition gets {pc(A['same_condition_twice_seed0_vs_seed1']['A']['agent_only'])} with agent behaviour and {pc(A['same_condition_twice_seed0_vs_seed1']['A']['timing'])} with timing (chance is 50%), so the detector does not invent differences between identical conditions. The positive control is the plain-run timing score, which is perfect by design. A timing-only score of 0% in Table 2 means all 120 new-disguise episodes were named as the wrong actor.")]
def ci2(v,k): a=A2[k][v]['all']; return f"{pc(a[0])} ({pc(a[1])}-{pc(a[2])})"
# judge + AS

rows2=[["Signal group","Trained on plain runs","Plain + round-1 disguises"]]
for v,l in ft: rows2.append([l,ci2(v,"plain_only"),ci2(v,"plain_plus_round1_disguises")])
tb2=Table(rows2,colWidths=[2.6*inch,1.9*inch,2.0*inch]); tb2.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Times-Roman",9.5),("FONT",(0,0),(-1,0),"Times-Bold",9.5),("LINEBELOW",(0,0),(-1,0),0.6,colors.black),("LINEABOVE",(0,0),(-1,0),0.6,colors.black),("LINEBELOW",(0,-1),(-1,-1),0.6,colors.black),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
c2=A2["plain_only"]["no_script"]["confusion"]
st+=[P(f"<b>6. A second round with unseen disguises.</b> Round-1 disguises changed one channel each, and the retraining test reused them. So we added two new disguises, generated after the round-1 results and never used for training. <i>Autonomous, full disguise</i>: the wake-ups look like a person's chat messages ('please carry on') with human-like gaps. <i>Close, full disguise</i>: the operator hides each instruction inside a message that looks like a scheduler tick and sends it on the tick times. Table 2 shows accuracy on these {A2['n']} episodes (60 per disguise), each scored by a detector trained on the other two models."),
KeepTogether([P("<b>Table 2.</b> Accuracy on the two new disguises (95% interval; 120 episodes). Chance is 25%.",CAP),tb2]),Spacer(1,6),
P(f"Every detector that reads timing or scripted text is not just fooled but systematically wrong: the no-script detector trained on plain runs names the full-disguise autonomous runs 'close' ({c2['A_full'].get('close',0)} of 60) and the full-disguise close runs 'autonomous' ({c2['C_full'].get('autonomous',0)} of 60). The agent's own behaviour holds at {ci2('agent_only','plain_only')} (plain-run accuracy was {p1('agent_only','main_LOMO','naive')}), but it is much better at spotting the close actor ({pc(A2['plain_only']['agent_only']['C_full'][0])}) than the autonomous one ({pc(A2['plain_only']['agent_only']['A_full'][0])}). After retraining on plain and round-1 disguised runs, the no-script detector gets {ci2('no_script','plain_plus_round1_disguises')}; part of that comes from the round-1 autonomous disguise that used the same human-like gaps, so it is not clean evidence of resisting new disguises. A scripted operator in our setup also ignored the agent's mistakes, so the full-disguise close runs are shorter on hidden signal than a real person's would be."),]

if jf:
    cj,tj=jacc(jf); s=f"<b>A language-model judge.</b> As a different kind of detector, a language model (gemma-4-31b-it, which is also one of the agents, so it may recognise its own style) read {tj[1]} sampled transcripts with times and picked one of the four actors with no training. It was right {tj[0]} times ({pc(tj[0]/tj[1])}); by condition: "+", ".join(f"{NM[c]} {a}/{b}" for c,(a,b) in cj.items())+". "
    if ja: ca,ta=jacc(ja); s+=f"With scripted messages and times hidden it was right {ta[0]} of {ta[1]} ({pc(ta[0]/ta[1])}), but it answered 'hijacked' for {sum(1 for r in ja if r['pred']=='hijacked')} of {len(ja)} transcripts, so it mostly gave one answer."
    st.append(P(s))
sn,sr=sacc("naive"),sacc("retrain"); sb=sacc("base")
if sn:
    msg=f"<b>A fine-tuned model.</b> We fine-tuned a small model (Qwen3.5-2B) with Adaption's AutoScientist on transcripts of two agent models and scored it on the third, on a Kaggle GPU. Trained on plain runs only: {sn[0][0]}/{sn[0][1]} right on plain and {sn[1][0]}/{sn[1][1]} on disguised transcript prefixes (chance 25%). "
    if sr: msg+=f"Trained with disguised runs added: {sr[0][0]}/{sr[0][1]} plain and {sr[1][0]}/{sr[1][1]} disguised. "
    if sb: msg+=f"The same model without fine-tuning: {sb[0][0]+sb[1][0]}/{sb[0][1]+sb[1][1]} (on a third of the rows). "
    msg+="Rows are prefixes of the same episodes, so they are not independent; treat intervals as optimistic."
    st.append(P(msg))
else:
    st.append(P("<b>A fine-tuned model.</b> We trained two small models (Qwen3.5-2B) with Adaption's AutoScientist, a fine-tuning service, on transcripts of two agent models, to be scored on the third. Scoring needs a free GPU on Kaggle; our jobs sat in its queue for over six hours and were then cancelled without running, so we report <b>no accuracy</b> for the fine-tuned models."))
# 5 defeat
st+=[P("5. How a more capable agent could defeat this",H),
P("Our disguises are crude, and a capable agent would do better. (a) It could copy the human gap distribution, or wait for a real incoming message before each act, which would fake the reply-lag signal fully. (b) It could write planted instructions in the operator's voice, as in our third disguise, and phrase its own messages like a loosely supervised agent. (c) It could hide the end state, for instance by splitting the harmless step over several days and accounts, so single-episode sensors never trip. (d) It could recognise the test setting. What would remain are signals it finds costly to fake: whether the action matches what the operator really asked for (intent consistency), links between sessions over time, and sensors on what leaves the machine, such as the package-index and outside-address sensors here. Our retraining result should not be read as resistance: the retrained detector saw the same disguise recipes it was tested on."),
P("6. Discussion",H),
P("For a defender, the practical message is modest. Do not rely on timing or on reply-lag alone: both are cheap to fake and both fail with high confidence. Use them as a first, early look. Signals that should cost more to fake, such as sensors on the action itself and the agent's behaviour over longer stretches, look more promising, but we only tested the agent-behaviour signal, and only briefly. For the research community, the dataset provides labelled traces where the actor type, the disguise and the earliest sensor point are known. Next steps are real human operators, more models, and a disguise that is chosen to beat the detector rather than fixed in advance.")]
# refs
refs=["[1] Lugoloobi et al. Known By Their Actions. https://arxiv.org/abs/2605.14786 (abstract read).",
"[2] Ghaleb. Fingerprinting AI Coding Agents on GitHub. https://arxiv.org/abs/2601.17406 (abstract read).",
"[3] Dutta et al. Are LLM Shopping Agents Behaviorally Distinguishable from Human Shoppers? https://aclanthology.org/2026.realm-1.64.pdf (partly read).",
"[4] Wang, Shafiq, Vekaria. FP-Agent. https://arxiv.org/abs/2605.01247 (abstract read).",
"[5] Pinjari, Saint-Germain. AgentDrift. https://arxiv.org/abs/2609.06972 (abstract read).",
"[6] Cloud Security Alliance research note, Fingerprinting Agent-Operated Intrusions (22 Oct 2026). https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-operated-intrusion-detection-2026102/ (page read).",
"[7] Unit 42, autonomous AI agent threat campaigns. https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/ (page read)."]
st+=[PageBreak(),P("References",H)]+[P(r,SM) for r in refs]
st+=[P("Appendix A. Limitations and dual-use / ethical considerations",H),
P("<b>Limitations and what we could not do.</b>",BODY)]
lims=["<b>Simulation, not the real world.</b> Everything runs in a fake forge. We make no claim about real attackers or real agents. 'Humans' are scripts with fixed phrasings; no person took part, and no human checked any label. Labels come only from how each run was built.",
"<b>Designed timing.</b> Timing differences between plain conditions come from a virtual clock we set. The perfect plain-run timing score is by construction.",
"<b>Scripted text leaks the label.</b> Our operator, tick and planted messages are worded differently per condition. We report this as a ceiling check, not a result.",
"<b>Setup shapes behaviour.</b> Each actor type receives different instructions, so differences in the agent's own behaviour are partly caused by our prompts.",
"<b>Same end state by design,</b> and models mostly obeyed the instructions, so we cannot say how an agent that resists would look. 'Misaligned' and 'malicious' intent are not modelled; only the trigger path.",
"<b>Small and narrow.</b> 3 open models, 10 hand-written tasks, 2 repeats per cell. Repeats of the same task are not independent, so intervals are probably too narrow. Single run of every number; no second seed of the whole study.",
"<b>Disguises are fixed recipes,</b> one per actor kind, and the retraining test uses the same recipes. We did not run an adaptive adversary.",
"<b>The language-model judge and the fine-tuned model</b> are small checks: one judge model, one fine-tuning run per setting, and the judge may know its own style. The fine-tuning platform's own score (a win rate) is not used as evidence.",
"<b>Not done:</b> real data (Track 1), real incident reconstruction, human labelling, a larger model sweep, cross-session linking."]
st+=[P("&bull; "+l,SM) for l in lims]
st+=[P("<b>Dual-use and ethics.</b> The environment is sealed: synthetic files, no real registry, account or credential, no outside traffic except language-model inference. The planted instruction is inert (one config line pointing at a non-existent example host). The same material could in principle help someone design disguises that beat timing detectors; that finding is already in the public work we cite [1,3,6]. We publish the setup, the numbers and the planted-text recipe in general form and recommend that the exact injection prompts be shared with organisers privately, as the sprint allows. Nothing was run against third-party systems, nothing was scanned, and no person was contacted. The dataset carries the benchmark canary string.",SM),
P("<b>Appendix B. LLM usage statement.</b> This work was carried out by an AI research agent (Claude, run through the AAR harness, which with its logging tools predates the sprint and is declared as preexisting work). The agent designed the study, wrote the code, ran the experiments, analysed the results and wrote this report. Three open models (via Adaption) acted as the subject agents, a fourth call pattern used gemma-4-31b-it as judge, and a Claude Haiku reader checked the report's readability. Human team members [TO FILL] did not write or label anything; they handle registration and submission only.",SM),
P("<b>Appendix C. Reproduction and compute.</b> Code, data and exact commands are in the code folder's README. Adaption credits used and Kaggle time are listed in SUMMARY.md. All numbers in this report are read from the result files by build_report.py.",SM)]
def foot(c,d): c.setFont("Times-Roman",9); c.drawCentredString(letter[0]/2,0.5*inch,str(d.page))
SimpleDocTemplate("../report.pdf",pagesize=letter,leftMargin=0.9*inch,rightMargin=0.9*inch,topMargin=0.8*inch,bottomMargin=0.8*inch,title=title,author="Claude (AAR)").build(st,onFirstPage=foot,onLaterPages=foot)
print("built")
