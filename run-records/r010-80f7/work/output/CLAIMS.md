# Claims -> evidence -> strength
All numbers are produced by `code/analyze.py`, `code/analyze2.py`, `code/extra.py`, `code/judge_summary.py` from `results/episodes.jsonl`, `results/episodes2.jsonl`; the report is built by `code/build_report.py` reading those result files. "Verified-by-code" = recomputable from raw episodes by the scripts; it does NOT mean the label is validated by a human (no human checked anything; labels are by construction).

| Claim in report | Evidence file | Strength |
|---|---|---|
| 420 + 120 episodes generated, 7+2 conditions x 3 models x 10 tasks x 2 repeats | results/episodes.jsonl, episodes2.jsonl, episodes.log | verified-by-code |
| Timing-only 100% plain, 33% disguised (leave-one-model-out) | results/analysis.json (main_LOMO.timing) | verified-by-code; plain 100% is by construction (virtual clock) |
| Timing swaps autonomous-with-pauses to "close" (55/60) and close-with-ticks to "autonomous" (60/60) | analysis.json (main_LOMO.timing.confusion) | verified-by-code |
| Scripted text 100% everywhere, 0% in round 2 | analysis.json, analysis_round2.json | verified-by-code; leak by design |
| Agent behaviour 66% plain / 62% disguised / 58% round 2; per-model 54-74% (setup words masked; unmasked 67/62/57 in analysis_unmasked.json, analysis_round2_unmasked.json) | analysis.json, analysis_round2.json, extra.json | verified-by-code; behaviour partly caused by our prompts; single run; intervals optimistic (non-independent episodes) |
| Retraining on round-1 disguises gives 89% (no-script) | analysis.json (retrain_LOMO) | verified-by-code; same disguise recipes in train and test |
| 78% (no-script, round 2 after retraining), 60% timing | analysis_round2.json | verified-by-code; round-1 autonomous disguise shares human-like gaps with the new one |
| Earliest sensor event medians; accuracy after 4 events | extra.json, analysis.json (prefix_curve_LOMO) | verified-by-code; sensors are defined by us |
| Controls: shuffled labels ~chance; same-condition-twice ~chance | analysis.json | verified-by-code |
| LLM judge 120/140 with scripted text visible, 49/140 with scripted messages removed (times still shown) | results/judge_full.jsonl, judge_agent_only.jsonl, judge_summary.json (prompts and replies logged) | LLM-judged; one judge model (gemma-4-31b-it, also a subject model); first attempt with glm-5.2 returned empty replies and was discarded (results/failed_judge_glm52/) |
| Fine-tuned model accuracy | results/kaggle_score/ if present | see report: stated as NOT scored unless that folder exists |
| Related-work statements | notes/sources.md | quotes recorded at opening time (2026-12-12); notes/fetched/ copies are not in the delivered folder; abstracts mostly, not full texts |
| Adaption credits spent < 1 (0.19 + 0.05 for the two AutoScientist runs; whole phase 989.99 -> 989.31) | notes/as_runs.jsonl, PROPOSALS.md | measured by balance reads |
| Report appendix D (response to review) and the masking limitation | results/analysis_unmasked.json vs analysis.json | verified-by-code; reviewer's own masked numbers (61%/57%) not reproduced, ours differ by word list |
