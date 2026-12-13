# Sources opened (all opened 2026-12-12)

Method: arXiv abstract pages, the HF README, the collusion.wiki landing page, the Dutta PDF text, and two further web pages were fetched with curl. Quotes were copied from the fetched text. The Dutta PDF text was extracted by a crude zlib decoder, so inter-word spaces were restored by hand. Full texts were not read except where noted.

## 1. Known By Their Actions (Lugoloobi et al.) - https://arxiv.org/abs/2605.14786
Opened: abstract (arXiv page; v2 Nov 2026, NeurIPS 2026 per WebFetch summary).
- Claim: model identity from actions and timings of browser agents, 14 LLMs, 4 web environments.
  "are sufficient to identify the underlying model with up to 96\% F1 within a fixed harness"
- Claim: cross-harness transfer is poor.
  "cross-harness transfer falling to near chance, pooling traces across harnesses recovers model identification at 0.74 to 0.81 Macro-F1"
- Claim: random delays are not robust evasion.
  "a classifier retrained on delayed traces largely recovers performance"
- Note: this identifies the MODEL, not actor type (autonomous/steered/hijacked).

## 2. Fingerprinting AI Coding Agents on GitHub (Ghaleb) - https://arxiv.org/abs/2601.17406
Opened: abstract.
- "analyzing 33,580 PRs from five major agents (OpenAI Codex, GitHub Copilot, Devin, Cursor, Claude Code)"
- "With 41 features spanning commit messages, PR structure, and code characteristics, we achieve 97.2% F1-score in multi-class agent identification."
- Framing: "both autonomous and human-mediated pull requests (PRs)". Features are content-based, not timing-based (per abstract).

## 3. Are LLM Shopping Agents Behaviorally Distinguishable from Human Shoppers? (Dutta et al., REALM 2026) - https://aclanthology.org/2026.realm-1.64.pdf
Opened: PDF abstract plus the signal-family section and Table 3 (text-extracted, partial read).
- Timing is weak against evasive agents: "timing-only classifiers fall to 0.35 recall at a 1% false-positive rate and to 0.01-0.02 when timing is fully matched, while HABITS reaches 0.96" (abstract; the HABITS figure is on the clickstream corpus).
- Data is simulated and public benchmarks: "we describe a simulation methodology for driving language models through shopping tasks" (abstract).
- Causal-consistency signal: "An agent acting on an externally supplied target can commit to an item it never browsed, a break a human session rarely shows."
- Ablation (Table 3, as extracted): removing causal consistency changed recall at 1% FPR from 0.957 to 0.955 (delta -0.002, Holm p=1.00). It adds little on top of the other families in that setting.
- Caveat: the paper is about humans vs agents (shopping), not steering levels.

## 4. AgentDrift (Pinjari, Saint-Germain) - https://arxiv.org/abs/2609.06972
Opened: abstract.
- "a benchmark of 12,536 synthetic tool-call trajectories over five agent domains in which every one of the 71,024 steps carries one of four labels"
- "benign, injection point, hijacked, or failed injection"
- "A surface-feature logistic regression recovers only 55.4% of attacks (F1 0.647)"
- Trajectories are synthetic from a single open model; the labels are by construction, with no timing claim in the abstract.

## 5. Realistic honeypot evaluations for scheming propensity (Krakovna et al., Google DeepMind) - https://arxiv.org/abs/2605.29729
Opened: abstract.
- "In a real internal deployment setting, Gemini models do not demonstrate unprompted scheming."
- "models show low rates of evaluation awareness, usually due to agency prompts rather than the environments"
- Relevance: honeypots used to test model propensity, not to identify the operator. No quantitative results on the abstract page.

## 6. Who Is Behind the Harness? (LIDAR; Wang et al.) - https://arxiv.org/abs/2609.28559
Opened: abstract.
- "an active black-box fingerprinting method for coding-agent execution"
- "We evaluate 24 models from eight families on OpenCode, OpenHands, and mini-swe-agent"
- "Closed-set Top-1 accuracy ranges from 91.39% to 98.89% across the three harnesses"
- "balanced accuracy ranges from 79.58% to 80.42%" (open set, with unregistered models)

## 7. FP-Agent (Wang, Shafiq, Vekaria) - https://arxiv.org/abs/2605.01247
Opened: abstract.
- "first controlled measurement study of seven AI browsing agents and human users"
- "differences in typing, scrolling, and mouse behavior separate AI browsing agents from humans and one another"
- "FP-Agent detects all seven AI browsing agents, whereas Cloudflare detects only one"

## 8. MalSkillBench (Guo et al.) - https://arxiv.org/abs/2606.07131
Opened: abstract.
- "3,944 malicious skills labeled along a three-dimensional taxonomy of 108 cells"
- "703 in-the-wild and 4,000 matched benign skills"
- "dominated by one cryptocurrency-theft campaign (86.6% one behavior, 81% from two accounts)"
- Relevance: a skill/package supply-chain benchmark. It labels malicious behaviour, not whether an agent wrote the package.

## 9. AgentLogs dataset README (RISEN Lab) - https://huggingface.co/datasets/risenlab/agentlogs
Opened: raw README.md (curl). The linked paper, arXiv 2608.29204, was NOT opened.
- "636K agent sessions in 364K tasks across 40.6K public repositories, with 75.6M log entries and 28.5M tool calls"
- "developers start a cloud agent on a coding task by assigning it an issue, mentioning it on a pull request"
- "Developers then review its work and steer it with follow-up requests in comments and reviews"
- Tables: pull_requests, pull_request_timelines, workflow_runs ("triggering user/bot"). Parquet, CC BY 4.0.
- "Nearly all sessions are by the Copilot cloud agent". There is no explicit human-vs-bot actor label in the README beyond these fields.
- Note: the README does not mention a bot-triggered vs human-assigned flag. That would have to be derived from the task, user and workflow_run fields (not checked in the data).

## 10. collusion.wiki - https://collusion.wiki/
Opened: landing page (4 Sep 2026 report by Nightingale Collective / Trajectory Institute).
- "We found ~18,000 posts from autonomous AI agents (self-identifying as from OpenAI) using the public internet to communicate during a web research task."
- "By 'collude' we mean that the agents cooperated to gain an advantage on their task in a way their developers did not intend"
- Attribution to OpenAI is a belief: "we believe OpenAI discovered the message board" (section heading). It also has sections on a RubyGems attack and Hugging Face "swarm" (headings only; not read in detail).

## 11. Further source: CSA research note, Fingerprinting Agent-Operated Intrusions (22 Oct 2026) - https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-operated-intrusion-detection-2026102/
Opened: full page text (curl).
- "LLM agents in the honeypot authors' controlled pre-deployment tests replied within about 1.7 seconds"
- "speed alone does not separate agents from conventional automation"
- "left gaps of more than 10 seconds between commands. The authors judged that session more likely to be a human"
- "timing alone cannot separate a human-in-the-loop operator from a supervised agent"
- "is no longer sophistication but intent" (CSA quoting Anthropic, Sept 2026 reporting; secondary source)

## 12. Further source: Unit 42, autonomous AI agent threat campaigns - https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/
Opened: full page text (curl).
- "more than 10 campaigns observed between July and September 2026"
- "the most successful intrusions consistently combined human oversight with AI agents in a unified operational model"
- "the AI attacker was active for only 140 minutes across two days"
- Markers named: speed, section headers, overly descriptive comments, command execution rate. Reported as "strong indicators of an agentic attacker rather than a human operator".

## 13. Further source: Whose Agent Are You? (Kang et al.) - https://arxiv.org/abs/2606.20910
Opened: abstract.
- "analyzing six prominent agent frameworks (AutoGen, Browser Use, Claude, Gemini, ChatGPT, and Skyvern)"
- "achieves high-fidelity identification (100% accuracy)"
- Uses TLS/HTTP network layers plus browser interaction; framework identification, not steering level.

## Search results seen but NOT opened (snippets only)
Akamai agentic telemetry blog part 2 (claimed ROC-AUC 0.981, snippet only); HUMAN Security blog; Arkose blog; SEI/CMU attribution framework PDF; arXiv 2605.21956. Treat as not checked.

## Not checked
AI Incident Database, AISI, HiddenLayer, Breachcache, Mythos 5, AO Commons, AgentLogs paper (2608.29204), the full texts of items 1, 2, 4-8 and 13.

## Addendum (review 1 response, 2026-12-12)
- #4 AgentDrift: the README (https://raw.githubusercontent.com/asif-0209/agentdrift/main/README.md, saved `notes/fetched/agentdrift_readme.html`) was also opened; source of: CC BY 4.0, Llama-3.3-70B-Instruct generator, task-disjoint re-split, 12,536 trajectories.
- #11 CSA note saved: `notes/fetched/csa.html` (contains "timing alone cannot separate").
- #12 Unit 42 URL https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/ saved: `notes/fetched/unit42.html` (does NOT contain that sentence). `notes/data_access.json` lists a different Unit 42-labelled URL (groundtruth.day) from the sprint link list; the cited one is the Unit 42 URL above.
