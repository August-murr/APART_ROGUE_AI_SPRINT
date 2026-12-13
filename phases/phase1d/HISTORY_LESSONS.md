# History lessons from Apart sprints

Paths abbreviate `/opt/materials/APART_Sprints_Data/data/sprints/<sprint>/projects/<slug>/project.md`. Script: `output/code/history_stats.py`; results: `output/results/history_stats.json`. Strength tags: **[counted]** = script over the sample; **[anecdote]** = my reading of about 50 winner reviews and about 25 low-rank reviews (rank 1-5 and unranked projects, six priority sprints).

## Counted picture (top3 = rank<=3, ties included, n=36 over 10 sprints; priority sprints n=21; rest n=441, includes award-only and random-sample projects)

| Feature (priority sprints) | top3 | rank 4-5 | rest |
|---|---|---|---|
| Median report words | 4660 | 3175 | 2935 |
| Mentions baseline/control/ablation | 81% | 64% | 55% |
| Mentions false positive/alarm | 62% | 43% | 46% |
| CI / p-value / bootstrap / permutation | 62% | 43% | 46% |
| Says "generalis-" or held-out | 62% | 64% | 47% |
| Has "Limitations" heading | 81% | 86% | 86% |

Longer top reports hold in 4 of 6 priority sprints, for example Secure Program Synthesis 8876 vs 2546 words (see `top3_vs_rest_priority_by_sprint`). AI Control and Defensive Acceleration show no gap. A Limitations section does not separate anyone, since nearly everyone has one (about 85-90%). Review keyword rates barely differ between groups; only "clear" (0.42 vs 0.29 per 100 review words) and "real-world" (0.10 vs 0.04) lean toward winners. Treat as weak signal.

## Lessons

1. **Winners test their own headline and report what broke.** Winners have controls that could have falsified them. Examples: "matched sham control is the star" and the probe reanalysis showing transfer was "mostly topic detection" (Secret Loyalties #4, `secret-loyalties-hackathon-2026-07-24-to-2026-07-26/.../secretloyalty-model-organisms-with-selfassessed-triggers-and-openended-actions-aqs7`). Collusion #2: "careful controls and the willingness to report negative results" (`ai-collusion-.../looking-for-a-hidden-agenda-...-3cuz`). Secure Program Synthesis #2 praised a "marker-leak audit" of the authors' own leak (`secure-program-.../where-to-look-energybased-fault-localization-...-0cdy`). Baseline/control mentions are 81% for top3 vs 55% for rest. [counted for baseline use; anecdote for the praise]

2. **For detection projects, false positives and a null condition are the currency.** Collusion #1 won with a replay test whose point is "reduce false positives" for same-model agents (`ai-collusion-.../monoculture-looks-like-collusion-...-3b9b`); an unranked entry used an honest-twin market (1 false alarm in 40; summary in `...14-collusion-espionage-or-lookalikes-...-wfgc`). Collusion #3 won by showing a probe's accuracy came from a prompt confound ("holding behavior constant", `...do-collusion-probes-generalise-...-70ro`). Defensive Acceleration #3 lost points because "it felt more like a roadmap", with no precision/recall (`def-acc-.../a-defensive-ai-agent-against-...-polymorphic-malware-g2pf`). False-positive mentions: 62% top3 vs 46% rest. Also: "the n=3 negative sample is a binding limitation" (`ai-incident-response-.../checkpointed-whistleblower-audits-...-zveo`). [counted + anecdote]

3. **Labels and ground truth are where reviewers hit hardest.** Secure Program Synthesis #1: 98.3% accuracy is "agreement with their own intent", measured against self-assigned labels (`secure-program-.../vibecoding-specs-...-re3p`). Collusion #3 reviewer asks for "independently verified collusive outcomes" rather than LLM-judge labels. Secret Loyalties #2: "Lack of human<>AI grader agreement seems like a big problem" (`.../a-broad-secret-loyalty-evades-an-adversarial-audit-q993`). Defensive Acceleration bot detection: "lack of a strong ground-truth dataset is the biggest concern" (`def-acc-.../comparative-llm-methods-for-social-media-bot-detection-u9s4`). Simulation and dataset projects should say how labels were produced and who else checked them. [anecdote; recurs in at least 6 reviews I read]

4. **Real or checkable artifacts beat plausible scenarios.** Incident Response #1 checked detection rules "against what was available at the time" on 9 real incidents and drew "most useful submission for defenders" (`ai-incident-response-.../noticing-the-escapes-...-pne8`). Secure Program Synthesis #3 had bugs "reported (and merged!)" upstream (`.../proof-assistance-as-verification-oracle-for-porting-ma88`). One Incident Response reviewer "verified against the repository" and found every count exact (`.../when-to-ask-an-rl-environment-...-1fuf`). Untested vignettes sit lower: "the paper doesn't test the experiment" (`secret-loyalties-.../quorum-capture-...-0238`), and "no benchmark, no experiment... no baseline" (`secure-program-.../project-verify-9j1k`, 707 words). Code link present: 81% top3 vs 75% rest. [anecdote, plus weak count]

5. **Scope the claim to what the evidence covers.** Repeated criticism of overreach: "overgeneralization from... one probe/benchmark" (Collusion #3), "attack result should be framed more narrowly" and a result violating its own pre-set gate (Secret Loyalties #5, `...loyal-lies-...-ezwb`), "'oracle' ... overstates" (Secure Program Synthesis #5, `.../diffspecpbt-3wba`), and "conflates sandbagging with role-played incompetence" (AI Control, unranked, `ai-control-.../sandbagging-is-an-absence-signal-04xh`). The "memorization artifact" worry cost Secret Loyalties #1 on generalisation. [anecdote]

6. **Novelty is rewarded when it names a neglected case, but novelty without a test is not.** AI Control #1 "seriously understudied attack class" (`ai-control-.../omission-attacks-...-0y1v`); AI Control #4 realistic failure mode (removing safety code) (`.../undoing-the-fix-...-f855`); Secret Loyalties #3 reframed "removal, not detection, is the dangerous step".  Low-ranked work with a good idea but no test: AI Control `multiagent-collusion-br1m` ("proof of concept that the environment works"). [anecdote]

7. **Presentation: clear thesis, honest framing.** Praise: "excellent and clear writing" (Collusion #2); "claims clearly... don't attempt to claim more" (Incident #1). Complaints: "abstract is a wall of numbers and the thesis arrives late" (Collusion `...-info-flow` sibling, `14-collusion-espionage-...-wfgc`); "full of jargon and slop" (Incident Response, unranked, `.../a-circuitbreaker-conformance-profile-for-ai-incidents-73b8`); "A rewrite for clarity would be helpful" (Collusion, unranked, `.../dont-be-a-snitch-...-wy6f`, 11,246 words). [anecdote]

## Mapping to the current rubric

- **Impact and Innovation:** lessons 4 and 6. Name the neglected case (under-served actor type, unrecreated incident, evasive variant) and why it matters.
- **Execution Quality:** lessons 1, 2, 3, 5. Controls, baselines, human-checked labels, uncertainty, claims scoped to evidence.
- **Presentation and Clarity:** lesson 7.
- **Track 1 Collect:** reviewers rewarded real incidents and "checked ... at the time" timing (lesson 4). Show how early the signal appeared and why you called the actor type; no review I read speaks to work continuing after the weekend.
- **Track 2 Simulate:** realism and reliable labels (lesson 3), evasive variants (Secret Loyalties #2 and #5 attack their own detector), novelty, and the earliest detectable signal marked (not seen in any winner I read).
- **Track 3 Attribute:** soundness, generalisation to evasive agents (lessons 3 and 5), honesty about uncertainty (lesson 1), and early partial activity (see the "earlier" framing in Incident #1 and `checkpointed-whistleblower-audits...`). Accuracy alone was repeatedly distrusted.

## One weekend, AI-agent-executed project

Agent-written text risks jargon and unverified claims (lesson 7). Spend agent time on self-checks: a null or honest-twin condition, a human spot check of labels, a script that recomputes every table, and a narrow headline. Include one real artifact (a real incident, merged bug or released data) and run a read-through by a person who did not write it.

## Caveats

The sample is 497 of 1637 projects, and the selected sets favour reviewed projects. Ranks exist only for the top 5 (more with ties) per sprint, so "rest" mixes mid-ranked, award-only and random projects. Reviews are text without scores, and I chose "low-rank" reviews by hand and by negative-keyword matching, so that is not a measured low rank. Counts are keyword regexes on PDF-converted text, which lose figures. Top3 n is small (21 in priority sprints), and nothing here is a significance test. Everything comes from files I read.
