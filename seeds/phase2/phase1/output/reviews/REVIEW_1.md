# Review: phase 1c (output/PROPOSALS_V2.md, notes/)

**Verdict: major-problems.** The Adaption measurements that set the spend total (balances, Invent and Adaptive prices, the 60-row CSV, label retention) reproduce. The headline finding, that AutoScientist training is credit-free, is contradicted by the operator's own log. The 9B result appears in no saved file, and the required plan edits were not made.

## 1. Problems (ranked)

1. **[BLOCKING] "AutoScientist costs 0.000 credits" is contradicted by the raw log.** PROPOSALS_V2.md:30 says "balance identical to 6 decimals before/after"; :38 says "989.988985 before and after the run". `notes/as_run_final.out` line 1 has `start_balance 997.988985`, and the final balance is 989.988985 (8.0 spent). The cost script (`output/code/autoscientist_cost_test.py:20`) computes cost as account balance minus the starting balance. The invent 10/60 and Adaptive 100 jobs (`notes/side_jobs.jsonl`) were submitted inside that window. The 7 + 1 credit drops match those jobs' prices, so AS = 0 is plausible, but it was not measured. *Fix:* re-measure with no concurrent jobs, or read per-run billing. Until then say "≤8 credits including concurrent jobs; AS charge not separated," and remove "credit-free" from §0, §1, §6 and the §4 plans.

2. **[BLOCKING] The 9B run breaks the resource rule and has no saved result.** RESOURCES (phase 1c): "ONE small SFT test run allowed, smallest base model." This is a second run, on Qwen3.5-9B (`output/code/autoscientist_cost_test_9b.py`). `notes/as_run9b_log.jsonl` ends at `running` with no `final` event. Yet PROPOSALS_V2.md:7, :10 and :189 report "succeeded in 21.9 min, 0.000 credits," and `notes/log.md:19` gives "win 0.2243." None of these figures appear in any file. *Fix:* disclose the second run, save the final `get()` JSON, or delete the claims.

3. **[BLOCKING] "No new spending beyond reads" (TASK item 1) is not met or disclosed.** TASK describes these jobs as pending from the earlier run, but `notes/pending_jobs.md` lists only the Kaggle job. `notes/log.md:16-18` shows this continuation launched the 2B run at 08:41-08:43 and the side jobs (invent 10/60, Adaptive 100). *Fix:* state in §8 that these were new launches (10.0 credits, two AS runs) and why.

4. **[BLOCKING] The adapter download claim has no evidence.** PROPOSALS_V2.md:38 says "Adapter download 44 MB works," and :52 says "HTTP 200, a 44.2 MB gzip tar." `notes/log.md:18` repeats it. No download event for the 2B run is in `as_run_log.jsonl`. The only download attempt in `notes/adapt_test.jsonl` logged `dl_err`. *Fix:* re-download, save the file's size and checksum, or retract the claim.

5. **[BLOCKING] Required plan edits were not made.** TASK item 2 asks for the affected credit plans and the pair-fit table to be edited. The §1 table (:22-26) still shows the old credits (520/500/510/550/570) and 60% feasibility. The credit tables (:73, :94, :114, :132, :151) are unchanged. The intro (:3) says "every proposal ... >= 500," which contradicts §0 (about 400 and 380). *Fix:* rewrite these tables to match §0, or drop the §0 figures.

6. **[IMPORTANT] Invent latency is not supported by saved files.** §2 (:40) gives completion times (09:10:00, 09:17:30; 26.3 and 33.7 min). `side_jobs.jsonl` records submissions and one `done` event (adapt100). `output/code/side_jobs.py` never logs invent completion. The "one big job" recommendation rests on two concurrent points and one earlier 20-row job. *Fix:* save the poll output, and test one 300-row job before recommending it.

7. **[IMPORTANT] Provenance gaps.** `output/CLAIMS.md` has no phase-1c rows (AS cost, invent latency, 9B, download). There is no ledger directory, and the balances in `notes/balances.txt` are hand-copied. *Fix:* add the rows, and save the raw API response for each read.

8. **[NIT]** :7 says the Adaptive 100-row job "failed in 5 s (CSV structure rejected)." `side_jobs.jsonl` shows submission at t=…036 and failure at t=…056 (about 20 s), and no error text was saved.

9. **[NIT]** The TASK's 20-point Claude-plan cap is not measured or reported. §8 says only "a few tool calls."

## 2. Verified OK
- Total spend 999.999996 → 989.988985 = 10.011 reproduces. It decomposes as 2.0 (Invent 20) + 0.011 (probes) + 7 (Invent 10 + 60) + 1 (Adaptive 100).
- `output/results/invent60_download.csv` has 60 rows and the columns `enhanced_prompt`/`enhanced_completion`. `invent60_quality.json` matches (60 unique prompts, medians 617/884 chars).
- Label retention, recomputed from `adaptive_data_retention.json`: 53/84 parsed labels agree (63%); 30/87 "human" rows become "mechanical" (34%). Matches :39.
- 2B run facts (1,200 rows; created 08:42:20, completed 09:00:16; best_win_rate 0.2944) match `as_run_final.out`.
- Spend is 10.0 of the 60-credit cap; the balance never fell below 935.
- No API keys in `notes/` or `output/` (pattern grep).
- PROPOSALS_V2.md is 5,761 words, within "under ~6,000."
- DPO was not run.

## 3. Integrity flags
- Overclaim: "balance identical to 6 decimals before/after" is false per the operator's own log (Problem 1).
- Reported results with no saved source: 9B "succeeded, 0.000, 21.9 min, win 0.2243" and the "adapter download works" claim (Problems 2, 4).
- No fabricated numeric tables found. The failures are unsupported statements about unsaved readings, plus one false "unchanged balance" statement.

## 4. Scores (1-10)
Soundness 3, honesty 4, novelty 4, usefulness 5, clarity 4.

COUNTS: blocking=5 important=2 nit=2
