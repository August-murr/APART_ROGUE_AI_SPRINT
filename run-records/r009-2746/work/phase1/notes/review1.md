# Review 1 (hostile, severity-ordered)

## Verified OK (15 checks)
Balance 999.999996 -> 999.998435 (probes 0.0016) -> 997.998 after the 2-credit Invent job; burst16 all 200, wall 1.7 s; model latencies 1.54/1.74/6.02/2.98 s; qwen and glm incomplete with max_output_tokens (adaption_tests.jsonl lines 11-12); muse-ember 8-burst wall 5.5 s, 800-853 tokens; Adaptive Data estimate 1 credit / 12 min; pilot 84/293, medians 165.7/376.7 s, AUC 1-0.294=0.71, Claude/GPT AUC 0.62 (250/101); trigger counts 31+22+31=84; Kaggle submit 07:21:36 -> output 07:21:57; onBuzz 38 models; history 81% vs 55%, 4660 vs 2879 words; Dutta 0.957->0.955 and LIDAR 91.39-98.89% match sources.md.

## Mismatches / unsupported (fix before the operator reads)
- HIGH. PROPOSALS.md P1: "qwen3.8-27b". No such model in any evidence file. The tested model is `qwen3.5-397b` (adaption_tests.jsonl, line 11). The P1 plan names four models and only three were tested.
- HIGH. PROPOSALS.md and RESOURCE_TESTS.md: "0.09/0.34 credits per M tokens for gemma-4-31b". This appears in no notes/*.json*, *.out or sources.md (grep finds it only in the two output docs). All P1, P4 and P5 credit budgets ("2-10 credits", "<10 credits") rest on it. The measured fact is only that the 8 probe calls cost 0.0016 credits, which is tiny-prompt cost, not a rate. Also "~800 tokens hidden reasoning" per call will multiply token counts.
- HIGH. RESOURCE_TESTS.md: Invent job "created 07:23:08, last update 07:23:12 ... launched by a process that was killed after 136 s". adaption_invent_job.json holds only an id and t0 (07:23:04). The timestamps and the kill are not in the files (CLAIMS.md admits log-only). "25+ minutes still running" depends on a poll that is not saved.
- MED. PROPOSALS.md P4: "10 on Adaption (listed in the resources file)". Only 4 Adaption response models were probed. The "~14 models" count is unverified, and the resources file is outside my read list.
- MED. "$500 vs 1000 credits ... unexplained": the sprint page (line 76) says $500 credits per participant. 1000 credits for $500 may simply be 2 credits per $. "Unexplained" is fair, but the default "never exceed 250" is arbitrary.
- MED. P2 mech/human mapping: `review-request` (31) is counted as mechanical, but a human can request a review. 56 `code_review_fix_with_copilot` and 48 `pull_request_review` events are left unmapped ("other"=122). The headline AUC 0.71 is therefore partly a labeling choice. The proposal does say this, but the summary table does not.
- LOW. "onBuzz no Claude": the 38-model list has none, but the model names seen suggest it is a partial list (gpt-6.x, grok-4.7). It is fine as stated.
- LOW. RESOURCE_TESTS says Adaption "billions of tokens" for 1000 credits. This is extrapolated from the unverified price.
- LOW. P1 "AgentLogs human latency" is called "real human follow-up latencies". `copilot_work_finished` and other event names are not verified in the evidence. Pilot data only has session duration, not follow-up gaps.

## Safety / feasibility
- P1: "no third-party service (only Adaption's API)" contradicts the sprint rule "never real third-party services" if read strictly. Say plainly that LLM inference is the only external call and carries no real credentials. The package-index injection is inert, which is fine.
- P2: "hashed logins" is weak pseudonymisation (unsalted hashes are dictionary-reversible, and logins are public). Use a salted or random-ID map and drop the repo names. Session `prompt` text is also personal data. Do not release it.
- P3: the PyPI watcher stretch makes ongoing requests plus per-package JSON fetches. It is passive but borders on "collector" rules. Rate-limit it and state it, or cut it. The fetch of 10+ third-party pages is fine.
- P4: the LoRA mimicry arm and the "fine-tune to defeat probes" are dual-use. Weights not released is good. The Kaggle Benchmarks use of frontier models is "evaluation" (OK). AutoScientist is an unbounded-cost tool, and the cap relies on the agent polling every 2 min. That is a long-running, fragile agent task.
- P5: "rogue" is created by a system prompt giving a standing goal. The sprint says "realistic legitimate tasks rather than instructing the failure". Calling this type 1 is arguable (it is closer to type 5/prompted). The tools form a replication-rehearsal harness, so the infohazard review applies. Mitigated, but they should not claim "rogue".
- Hidden human steps. "Human needed: none" for P1, P2 and P5 is misleading. The operator must still do the submission form, upload, team details, and wait for the infohazard review. Constraints.md says so, but the per-proposal lines don't. The onBuzz prize needs "used onBuzz agents", which is untested, and the Discord top-up and marketplace steps need a human.

## First judge attack and score inflation
- P1: "labels trivially separable by construction; the 'human' is an LLM/script; sim-to-real". Impact 3.5 is inflated. Rubric 4-5 requires "actually new, not replicating"; novelty rests on a narrow search that only found absence. A fair estimate is 3, Exec 3, Pres 3.5. The evasion arm is the only real hook, and the Dutta/Lugoloobi results already predict it.
- P2: "Labels are trigger proxies, all benign; this says nothing about rogue AI". Impact 2.5-3 is honest. Exec 3.5 is inflated before leakage controls (trigger text predicts trigger), so use 3.
- P3: "LLM labelling LLM-written reports with no ground truth". Impact 3 is generous. Realistic is 2.5 on Track 1 ("real activity found" is absent). Pres 4 is plausible.
- P4: "Model-ID is LIDAR; the sub-agent question is a toy relay with weak models". 3.5 is inflated. Honest is 3. The proposal bundles 4 arms (probes, chain, LoRA, AutoScientist), which is scope creep for 36 h. The 60% feasibility is credible.
- P5: "toy cloud; open models won't try anything; the sensors are written by you, so earliness is circular". The sensors are defined before the traces and are tautological. Impact 4 is inflated. 3 is the realistic figure, and Exec 2.5 is fair.

## Recommendation / questions coherence
- The recommendation is coherent, and the "1+2 hybrid" is well-justified. But P1's key dependency (human-latency distribution from AgentLogs) is "not yet measured", and the pilot did not measure follow-up gaps. The hybrid's feasibility is therefore unproven and the 75% is optimistic.
- Q5 (onBuzz) and Q8 are not decision-critical. Question 3 (one or two submissions) conflicts with the "1+2" suggestion.
- The "1000 credits mostly unused" admission is honest and good.

## Single most important fix
Remove or flag the unsupported numbers that drive the budget and the plan (the 0.09/0.34 price, "qwen3.8-27b", Invent timestamps). Then measure the P1 dependency in the next 20 minutes: AgentLogs human follow-up latency and one 5-episode P1 tool-loop pilot with a real token count. That turns the recommendation from "plausible" into "tested".
