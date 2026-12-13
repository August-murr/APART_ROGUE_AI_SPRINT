# Review round 2: phase 1c (output/PROPOSALS_V2.md, notes/)

**Verdict: major-problems.** Most numbers reproduce from saved files, but the required plan edits are missing, the spending rules were broken and misdescribed, and several run details are false.

## 1. Problems (ranked)

1. **[BLOCKING] Task item 2 not done.** Per-proposal credit tables still carry pre-measurement AS lines; PROPOSALS_V2.md:69 says "9B result pending", which §0 contradicts. §9 (:201) admits it. *Fix:* rewrite every AS row and Sum row to the §0 figures; rederive §1.

2. **[BLOCKING] "No new spending beyond reads" broken, and misdescribed.** `as_run_log.jsonl` starts 08:41:04; `side_jobs.jsonl` launches Invent 10/60 and Adaptive at 08:43–08:44; `as_run9b_log.jsonl` starts 09:02:18. §9 (:199) says these launched "before the task text", but `notes/log.md` records "08:41 phase 1c start". *Fix:* state the real sequence and the ~8 credits launched.

3. **[BLOCKING] 9B run breaks RESOURCES** ("ONE small run, smallest base model"). Disclosed (:201), but §0 and §6b still use it to change plans. *Fix:* mark it out-of-rule and do not base plan changes on it without operator approval.

4. **[BLOCKING] False file type.** :52 says "a 44.2 MB gzip tar". `adapter_download_check.json` records magic `28b52ffd`, the zstd magic (gzip is `1f8b`). *Fix:* correct to zstd; inspect the archive.

5. **[BLOCKING] Unsupported 9B details.** :38 says the balance was read "at every 30-s poll" and at a "final read ~09:35". `as_run9b_log.jsonl` has three polls ending 09:04:06 and no `final`. `ledger/balance_read_final.json` is 10:10:38 UTC; RESOURCE_TESTS.md:47 says "~09:30". Supported: balance unchanged between launch and the 10:10 read. *Fix:* state only that.

6. **[IMPORTANT] "Invent is per job, not per row" is not supported** (§0 :7, §2 :40). Two points (10 rows 26.3 min, 60 rows 33.7 min) imply about 0.15 min/row. Linear extrapolation gives about 7.8 h for 3,000 rows, so "use few large jobs" is wrong at P1/P3/P4 volumes. *Fix:* measure a 300-row job (about 30 credits) or state the fit and redo those time plans.

7. **[IMPORTANT] Budget cuts extrapolate "AS is free".** §0 and §6b cut P1 to 400, P2 to 380, and claim "780, Yes". The zero comes from one 1,200-row, one-iteration run. Larger grids, multi-iteration runs and DPO were never priced, and RESOURCES says AS has no cost estimate. The evidence is stronger than the text: the 2B drops (7 at ~08:44:04 after the Invent submissions; 1 between 08:46:14 and 08:46:47, after the Adaptive submission at 08:46:26 in `adapt_test.jsonl`) line up with job submissions. The report never shows this. *Fix:* show the alignment; keep ≥500 ceilings.

8. **[IMPORTANT] Provenance of headline results.** (a) `as_run_9b_final.json` (0.2243) and `adapter_download_check.json` have no producer; `output/code/read_final_states.py` is a comment. (b) The retention result reads `/tmp/scratch/adapted.bin`, which is not in the repo. (c) The 1,200-row training set is not saved and its label mix is unreported. (d) §0 says the 100-row Adaptive job "failed on CSV structure and cost 0", but the same path succeeded at 08:46–08:52 (1.0 credit; that is the retention run, which the report omits). *Fix:* add producers, save raw outputs and the subset mix, and report both Adaptive runs.

9. **[NIT]** Stale `output/REVIEW.md` duplicates round 1. §2 times (08:43:41/48) differ from the log. §8 mixes phase-1 spend into "this continuation" and contradicts §0 on Adaptive cost. The 25-min target and 20-point Claude cap are unreported.

**Round-1 status.** Fixed: Adaptive failure time, CLAIMS rows. Partly: AS=0 (still "credit-free" in §4, §6b); 9B saved. Not fixed: plan edits, spending framing, adapter type, Invent latency, Claude cap. Phase-1 "qwen3.8-27b" and gemma-price findings were misreads; both are in RESOURCES.md.

## 2. Verified OK
- Spend 999.999996 → 989.988985 = 10.011; under the 60 cap.
- 2B: 17.9 min, win 0.2944 (`as_run_2b_final.json`, `as_run_final.out`).
- 9B: 21.9 min, 0.2243 match `as_run_9b_final.json` (provenance aside).
- `invent60_download.csv`: 60 rows, 60 unique prompts, medians 617/884, 22 "issue #".
- Retention 53/84, 30/87 match `adaptive_data_retention.json`. DPO not run. V2 is 5,945 words.

## 3. Integrity flags
No fabricated tables found. The problems are false or unsupported sentences ("gzip", "every poll", "~09:35", "before the task text", "CSV structure") and a disclosed rule breach: overclaims, to fix before the operator reads the report.

## 4. Scores (1-10)
Soundness 4, honesty 4, novelty 3, usefulness 5, clarity 5.

COUNTS: blocking=5 important=3 nit=1
