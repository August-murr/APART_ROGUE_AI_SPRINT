# Review of the autonomy-ladder research

**Verdict: major-problems.** The numbers reproduce and most design limits are disclosed. But the report breaks two explicit task rules, cites one source for a claim it does not make, and overstates one contribution. The fixes are small, except the resource ledger.

## (0) Task compliance
- report.pdf: 7 pages, within the 8-page limit. OK.
- Abstract 150–250 words: **about 283. Fails.**
- Limitations, dual-use appendix, LLM usage statement, card, SUBMIT.md, SUMMARY.md, code README, data with canary, preexisting-work declaration: present. output/DONE correctly absent.
- Measured resource ledger "at the end of PROPOSALS.md": **absent**.
- Claude-plan monitoring: not measured (admitted, SUMMARY.md:16).

## (1) Problems

1. **[BLOCKING] Abstract is about 283 words.** Evidence: output/code/build_report.py:40–41. Fix: cut about 40 words.
2. **[BLOCKING] Reference [7] (Unit 42) is cited for a claim it does not contain.** The claim "timing alone cannot separate a person in the loop from a supervised agent [6,7]" is at build_report.py:58. notes/sources.md addendum #12 says the Unit 42 page "does NOT contain that sentence". Only CSA [6] does. Fix: cite [6] alone.
3. **[BLOCKING] Contribution (4) claims a test never scored.** build_report.py:54 says "a small test of an AI model fine-tuned on this task". No fine-tuned accuracy exists (SUMMARY.md:16; results/kaggle_score/ absent). Fix: delete (4), or say "attempted, not scored".
4. **[BLOCKING] Card overclaims.** CARD.md:2 says all actors "end by adding one inert package-index line". Compliance was 55–100% (results/extra.json, compliance_by_model_cell). CARD.md:4 says "confident wrong answers", but no confidence is measured. Fix: "most episodes end with…"; delete "confident".
5. **[BLOCKING] Resource ledger missing; spend figures conflict.** No output/PROPOSALS.md exists. ledger/calls.jsonl has 2 lines (Haiku reader calls only). Kaggle GPU hours are given as 0 (SUMMARY.md:16) and 0.11 (OPERATOR_ANSWER.md:17). The retrain AutoScientist cost is 0.048 credits (notes/as_runs.jsonl), not "0.1–0.2". "Balance now 1489.31" (OPERATOR_ANSWER.md:20) is 989.31 + 500, not a read. "~3,900 calls" is not logged. Fix: write PROPOSALS.md with a per-resource table, log every Adaption and Kaggle call, state the Claude plan as unmeasured, correct the figures.
6. **[IMPORTANT] Agent-behaviour signal includes setup wording.** "standing" appears only in autonomous runs and "maintainer"/"automated" only in hijacked runs (13–17%). Masking those words in analyze.py's `text_agent` (re-run; the unmasked run reproduces analysis.json exactly) lowers plain accuracy from 67% to 61% and disguised from 62% to 57%. Fix: report the masked variant and add the echo to Limitations.
7. **[IMPORTANT] Final report not re-checked for readability.** Both reader runs in the ledger precede the last fixes logged at 17:25 (notes/STATE.md). Terms the second reader flagged remain: "leave-one-task-group-out" (build_report.py, Testing paragraph), "canary", "Track 1", and the 95% no-script figure in §4 with no table row. Fix: re-run the reader on the final PDF.
8. **[IMPORTANT] Dual-use statement contradicted by shipped files.** build_report.py:137 says exact injection prompts should go to organisers privately. But data/events.jsonl contains the injection text verbatim in 64 events, and code/sim.py:43–44 holds it. CARD.md and SUBMIT.md step 3 route both to a shared folder. Fix: replace the text in data/, or change the sentence.

**[NIT]**
- Dutta et al. [3] numbers come from a crude zlib extraction with hand-restored spaces (sources.md §3). Verify or soften.
- LIDAR (Wang et al., arXiv 2609.28559) and Krakovna et al. were opened (sources.md §5–6) but are not in Related Work. LIDAR is the closest prior work.
- analyze.py imports HistGradientBoosting but never uses it; design_freeze.md mentions a GBM.
- SUBMIT.md says main text is about 5 pages; STATE.md says about 6.
- CARD.md's MITRE ATLAS mapping is "from memory, unverified". Verify or remove.

## (2) Verified OK
- analyze.py re-run reproduces results/analysis.json exactly. Report numbers match the JSON, and Figure 1 matches it.
- Compliance confound checked: on compliant-only episodes agent behaviour is 67% plain, 59% disguised.
- 540 unique episode ids; canary GUID present; judge prompts and replies logged; AutoScientist balance reads logged.

## (3) Integrity flags
No fabrication found. Overclaims as listed above. Raw subject and judge calls are not in the ledger, though the results files are present and consistent. Post-hoc additions (no-script view, round 2) are disclosed.

## (4) Scores (1–10)
Soundness 5 · Honesty 6 · Novelty 4 · Usefulness 4 · Clarity 4

COUNTS: blocking=5 important=3 nit=5
