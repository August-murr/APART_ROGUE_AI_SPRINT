# Review of phase-1 research (output/, notes/)

**Verdict: major-problems.** Measurements mostly reproduce, but PROPOSALS.md breaks a length rule, several citations lack saved evidence, and some pilot claims overreach.

## 1. Problems (ranked)

1. **[BLOCKING] Length rule violated.** TASK.md: each proposal "at most about 700 words". Counted: Proposal 1 (PROPOSALS.md:46-68) ~1,100 words; Proposal 5 (:118-134) ~1,045; Proposal 4 (:103-117) ~813. Fix: cut each to ~700. Total (5,651) is in range.
2. **[BLOCKING] Misattributed quote.** PROPOSALS.md:91: "CSA and Unit 42 note that 'timing alone cannot separate...'". Only the CSA note says this (notes/sources.md #11; checked on the live page). Fix: attribute to CSA only.
3. **[BLOCKING] False pilot description.** PROPOSALS.md:84 says `code_review_fix_with_copilot` is among the 122 unmapped sessions. output/code/pilot_agentlogs_timing.py puts it in the HUM set. Fix: correct it and recount from the script's sets.
4. **[BLOCKING] Cited fetches not saved.** notes/sources.md #11-12 say "full page text (curl)", but no fetched text is in notes/. data_access.json has no CSA entry and records a different Unit 42 URL (groundtruth.day) from the one cited. RESOURCE_TESTS.md:33 states AgentDrift README facts (leakage warning, task-disjoint split, CC BY 4.0, Llama-3.3-70B generator) while sources.md #4 says only the abstract was opened. I checked the live pages and README: the quotes and facts are true. This is a provenance gap, not fabrication. Fix: save fetched text, match URLs.
5. **[IMPORTANT] Resource brief not met.** TASK asks for different resource profiles, one leaning on Adaption credits and one on Kaggle GPU, with credits as the main resource. Every core spends under 10 credits; Kaggle GPU appears only in Proposal 4's optional arm. Fix: give one proposal a bounded, credit-funded core (Adaptive Data, ~0.01 credit/row, measured), or say in the summary the brief is not met.
6. **[IMPORTANT] Main attributor is a signal the closest paper found redundant.** Proposal 1 (:51) builds on causal-consistency features. Dutta et al. Table 3 (live PDF, Setting A): removing causal consistency gives 0.957 to 0.955, delta -0.002, Holm p=1.00; only goal-directedness matters. Fix: use goal-directedness as baseline; pre-state causal features are expected null.
7. **[IMPORTANT] Pilots overstated.** (a) "8 probes ... sit at ceiling" (PROPOSALS.md:110) rests on 16 concatenated samples over 4 classes; a 95% binomial bound on 16/16 is about 79-100%. (b) The latency pilot (output/code/pilot_human_latency.py) uses 1,000-row windows, which truncate PR timelines and drop gaps. 138 gaps means the p90 (1.5M s) rests on about 14 values. Proposal 1 still says its human timing "is not invented" from this. Fix: add intervals, use complete timelines, run the 2- and 4-probe arms.
8. **[NIT]** Proposal 1 title says "five actors" (:46); the design has four conditions plus evasions (summary, :9).
9. **[NIT]** The AutoScientist 150-credit bound relies on a `cancel` call no saved note documents. The tool name is `recommend_autoscientist_hyperparameters` in RESOURCE_TESTS.md:10 but `recommend_hyperparams` in Proposal 4 (:112).
10. **[NIT]** Adaption spend differs: CLAIMS.md:5 says 2.00, the others 2.011. The final 997.988985 read is in no raw file (notes/balances.txt is hand-copied). The Invent job was last polled at 07:48, yet the report is dated 09:10, so "cannot consume further credits" is unchecked.
11. **[NIT]** Kaggle "COMPLETE" and quota figures appear only in notes/log.md. The "no queue today" finding is one 21 s observation.
12. **[NIT]** RESOURCE_TESTS.md:21 says ~4 onBuzz chats; the log has 2.
13. **[NIT]** Claude share "not measured" (:154); ledger names Sonnet, though the resources file asked for Haiku on bulk work. "13 calls/min sustained" is inferred.
14. **[NIT]** Proposals 2-5 lack "never does" lines; no record of the `aarctl say` messages.

## 2. Verified OK
- history_stats.py re-run: every number reproduces.
- All 26 review phrases in HISTORY_LESSONS.md exist in the source data; sample sizes match.
- Raw Adaption files: rate limit, tool loop 6/6 and tokens, prices.
- Live checks: LIDAR, AgentDrift, Lugoloobi, Dutta numbers and quotes match.
- Caps respected (Adaption 2.01 of 30; OpenRouter about 21 of 60).
- Unverifiable here: inputs/ is absent (prizes, track criteria, sprint-page quotes).

## 3. Integrity flags
No fabrication found. Provenance gaps: no ledger/ directory; hand-copied balances; unsaved fetches (item 4); Dutta quotes hand-restored from PDF extraction (sources.md #3), numbers verified live. Overclaim: "at ceiling" (item 7).

## 4. Scores (1-10)
Soundness 5, honesty 7, novelty 4, usefulness 5, clarity 5

COUNTS: blocking=4 important=3 nit=7
