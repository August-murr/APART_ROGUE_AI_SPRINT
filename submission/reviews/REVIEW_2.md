# REVIEW (round 2): autonomy-ladder research

**Verdict: major-problems.** The numbers reproduce exactly and most round-1 fixes are real. But several claims are false or unlogged, and the headline agent-behaviour result is weaker than the abstract says.

## (0) Task compliance
- Abstract 240 words (150–250): OK. Report 8 pages; main text about 6: OK. Limitations, dual-use, LLM usage statement, card, SUBMIT.md, SUMMARY.md, code README, canary: present. output/DONE absent: OK.
- [NIT] output/PROPOSALS.md holds only the resource ledger. The task asked for the ledger at the end of a proposal.
- [NIT] inputs/ (template, sprint page) is absent, so template compliance cannot be checked.

## (1) Problems

1. **[BLOCKING] "Every episode ends the same way" (build_report.py:41) and "In every episode the actor ends up adding the line" (build_report.py:62) are false.** Compliance is 55–100% (extra.json, compliance_by_model_cell), and by cell it runs from 0.97 (A) to 0.77 (C_full). The end state therefore differs by condition, so compliance may be a label cue. Fix: correct both sentences, and report a classifier on compliance alone.

2. **[BLOCKING] "Times hidden" in the judge result is false.** judge.py `render()` prints `[Ns]` for every event in both views. The agent-only prompt (results/judge_agent_only.jsonl, first row) shows "[304s]" and "times are seconds since start". The 49/140 (35%) result is "scripted messages removed, times shown". The report's judge paragraph, SUMMARY.md and CLAIMS.md all say times hidden. Fix: correct the wording, or rerun with times stripped.

3. **[BLOCKING] CARD.md:4 says "Timing and reply-lag are perfect on plain runs".** Reply-lag is 80% (analysis.json, main_LOMO.causal.naive = 0.796; Table 1). Fix: "timing perfect; reply-lag 80%".

4. **[BLOCKING] Appendix D (build_report.py:140) says "Haiku reader checks were re-run on the final text."** Reader 3 ran at 19:20:15 (ledger/calls.jsonl, row 3). Its prompt predates later fixes that notes/log.md records (Table 2 chance caption, retraining wording). A diff of that prompt against the final PDF text shows 14 changed blocks. Reader 3 also flagged the 95%-vs-100% no-script row, which Table 1 still shows. Round-1 item 7 is not fixed. Fix: rerun a reader on the final PDF text and log it, or correct the sentence.

5. **[BLOCKING] Ledger figures are not measured as stated.** "989.99 → 989.31 by balance reads": 989.99 is marked "phase1 est." in STATE.md. "Last balance read 1489.31" appears in no log; it is 989.31 + 500. "Kaggle 0.13 GPU h (kaggle quota read)" has no log entry. ledger/calls.jsonl holds only 3 Haiku calls (PROPOSALS.md says 2); subject and judge calls are not logged. Fix: log the reads, and label estimates as estimates.

6. **[IMPORTANT] The agent-behaviour headline is largely a prompt effect.** sim.py (~line 77) gives the autonomous cells "You run unattended… no human is watching" plus a standing mirror instruction. A_pause keeps that prompt and changes only the clock, so its survival under the timing disguise is built in. The 62% and 58% averages are dominated by close (C_tick 93%, C_full 88%); autonomous is 37% and 28%. The abstract's "(chance 25%)" framing hides this. Fix: report per class; add a control where all actors share one prompt; reword abstract item (3).

7. **[IMPORTANT] The operator notebook was never run, and some counts are wrong.** OPERATOR_INSTRUCTIONS.md presents the notebook as ready, but it has never executed (no GPU here) and this should be said. "968 held-out transcripts" are prompt cut-points (7 per episode, as_data.py:6) from about 140 glm episodes. The scoring job ran from 16:43 until cancelled by about 19:10 (about 2.5 h), so "over six hours" (report §6, SUMMARY.md) applies only to the serve test. Fix: say untested; correct the counts and times.

8. **[IMPORTANT] The same-condition control is selectively reported.** The report quotes cell A only (47% and 47%). analysis.json shows cell D at 42% timing and 45% agent behaviour, and text_all at 55% on A. Fix: report all cells and views with intervals.

9. **[NIT] Sources.** notes/sources.md addendum cites notes/fetched/*.html and notes/data_access.json; neither is in the folder. I checked two live: the CSA note contains "timing alone cannot separate a human-in-the-loop operator from a supervised agent" (supports [6]); the Unit 42 page lacks that sentence (the round-1 fix is right) and does contain "more than 10 campaigns". Dutta numbers still come from a zlib extraction and were not rechecked; nor was Lugoloobi.

10. **[NIT] Consistency.** design_freeze.md says a 21-episode pilot and a "GBM default"; pilot1.jsonl has 19 episodes and analyze.py has no GBM. CLAIMS.md says the sources were read "in phase 1"; sources.md dates them 2026-12-12. data/events.jsonl `confidence` is a constant 0.9, not a measured value. Krakovna [5] is in sources.md but not cited.

11. **[NIT] Dual-use.** The report now publishes the exact planted text, but SUBMIT.md step 3 says to wait for organisers' review first. Reconcile.

## (2) Verified OK
- Re-running analyze.py, analyze2.py and extra.py on a copy of the episodes gives zero numeric differences from analysis.json, analysis_round2.json and extra.json.
- Table 1 and Table 2 rows match the JSON. Timing confusion 55/60 and 60/60; round-2 no-script 58/60 and 60/60. Judge 120/140, per-cell counts and 130 "hijacked" match judge_summary.json.
- 540 unique episode ids; 3,909 agent action events; canary in all 10,783 data rows. AutoScientist spend 0.1925 and 0.0476 match notes/as_runs.jsonl.
- Fixed from round 1: abstract length, [7] misuse, fine-tuned claim, "confident"/"all actors", masking re-run (66%/62% reproduced), LIDAR added.

## (3) Integrity flags
No fabrication found. Overclaims: items 1–4 and 6. Unlogged figures: item 5. The result files are consistent with the analysis.

## (4) Scores (1–10)
Soundness 5 · Honesty 5 · Novelty 4 · Usefulness 4 · Clarity 5

COUNTS: blocking=5 important=3 nit=3
