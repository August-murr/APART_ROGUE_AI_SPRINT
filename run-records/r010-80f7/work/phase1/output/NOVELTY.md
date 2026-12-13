# Novelty check (sources: notes/sources.md; opened 2026-12-12)

Overall: published work fingerprints WHICH model/framework/tool (2601.17406, 2605.14786, 2609.28559, 2606.20910) or HUMAN vs agent (FP-Agent 2605.01247, Dutta/HABITS). None opened separates autonomous vs human-steered vs hijacked actors. Timing alone looks weak against evasion, so a causal or sequence signal is the better bet.

## A. Causal-timing attribution on AgentLogs
Closest: Dutta et al. A causal-consistency family ("a break a human session rarely shows"). Timing-only recall falls to 0.01-0.02 when timing is matched. Their causal-consistency ablation shows almost no gain (0.957 to 0.955), and their agent data is simulated or public benchmarks. AgentLogs (README) has 636K sessions with PR timelines and workflow runs ("triggering user/bot"), plus human follow-up steering.
Open: no one opened has used AgentLogs-style real traces for actor-type labels. Caveat: the README has no explicit human/bot-trigger label (we did not inspect the data), so the label must be derived and validated. Not checked: the AgentLogs paper (2608.29204).

## B. Sealed-sandbox simulation with labels by construction
Closest: AgentDrift (synthetic trajectories, step labels incl. "hijacked", one open model, no timing claim in the abstract). Dutta uses a simulation methodology for shopping. Known By Their Actions tests random delays (retrained classifier recovers). FP-Agent is a controlled study (7 agents vs humans).
Open: a four-way autonomy ladder (autonomous / loosely / closely steered / hijacked) on one task, with human-like-delay evasions, is not in anything opened. Risk: sim-to-real gap; Dutta flags one realism parameter set too favorably.

## C. Passive registry/PR watcher (census)
Closest: Ghaleb (33,580 PRs, 5 agents, 97.2% F1 on content features) and MalSkillBench (malicious skills; not authorship). CSA and Unit 42 are incident reports, not censuses.
Open: a live passive census of agent-written packages or PRs is not found in what we opened. Ghaleb's study is a one-off, and agent-vs-human authorship of packages was not checked. Also the ethics/rate-limit side.

## D. Classifying public incidents into 6 actor types
Closest opened: Unit 42 (10+ campaigns, human-plus-agent hybrid dominates; markers: speed, section headers), CSA note (layers; "timing alone cannot separate a human-in-the-loop operator from a supervised agent"), collusion.wiki (about 18,000 posts, OpenAI attribution is a belief).
Open: an evidence-and-confidence table across incidents using one taxonomy was not seen. AI Incident Database, AISI, HiddenLayer, Breachcache and Mythos 5: not checked. Expect low confidence in many cases, which is itself a finding.

## E. Identity probes / canary honeypots on local replicas
Closest: LIDAR (active probes; 24 models, 91-99% closed-set, about 80% open-set) identifies the model; DeepMind honeypots (2605.29729) test scheming propensity; CSA cites honeypot reply latency (about 1.7 s).
Open: canary tokens that reveal operator or steering level (as opposed to model) were not found. LIDAR is already strong on the model-identity half, so reuse it and do not claim novelty there. Cross-harness transfer fails (2605.14786), so test across harnesses.

## F. Does attribution follow sub-agents
Closest: nothing opened addresses it directly. Anthropic "agent swarms" appear only as a secondary mention in the CSA note, and collusion.wiki describes a swarm. AO Commons: not checked.
Open: the question looks open from what we saw, but this is absence of evidence in a narrow search. A targeted search is needed before claiming novelty.

## Recommendation
Most defensible: B (labels by construction, evasion included) plus a small A validation on AgentLogs. D is cheap and complements it. Avoid claiming model-identification novelty (E).
