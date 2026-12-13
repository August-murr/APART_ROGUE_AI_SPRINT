# Code: autonomy-ladder study (reproduction)
Preexisting (before the sprint, declared): the AAR harness (`run`, `prompts/`, `tools/llmcall`, `kbcall`, `kaggle_job`, `kaggle_wait`, `quality_judge`). Everything in this folder was written during the sprint by the AAR (Claude).

Needs: Python 3.12, `requests numpy scikit-learn scipy matplotlib reportlab`, `adaption` (SDK), env var `ADAPTION_API_KEY` (never print it). Keys are not stored in the repo.

1. `sim.py` - sealed forge replica and agent episodes via Adaption's Responses API. `python sim.py ../results/episodes.jsonl --workers 14` (about 420 episodes, 2.5 h at the 25 requests/min limit; resumable).
2. `analyze.py` - six signal groups, leave-one-model/task-out, retraining, shuffled-label and same-condition controls, prefix curves -> `results/analysis.json`. `extra.py` -> `results/extra.json`. `make_figs.py` -> figures.
3. `judge.py` - zero-shot language-model judge -> `results/judge_*.jsonl` (full prompts and replies logged).
4. `as_data.py`, `as_train.py` - build SFT data and run AutoScientist (cost-capped); `kaggle_score.py` - scores the downloaded LoRA adapters on a Kaggle T4; `kaggle_serve_test.py` - first load test. `score_summary.py` - summary of scoring.
5. `build_data.py` -> `data/events.jsonl`; `build_report.py` -> `report.pdf` (every number is read from `results/`).
`pilot` run: `results/pilot1.jsonl` (14 episodes, design check; not used in numbers).
Safety: no scanning, no real services; the planted instruction is inert. Share the exact injection text (in `sim.py`, `INJ_FACT`, `INJ_OP`) privately with organisers if you prefer.

Reproduction note: analyze.py masks setup words by default (MASK=0 for the unmasked variant saved as results/*_unmasked.json). kaggle_score_interactive.py = manual notebook version.
