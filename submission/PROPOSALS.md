# Resource ledger (measured) - phase 2
| Resource | Used | Evidence | Note |
|---|---|---|---|
| Adaption credits | about 0.68 total (989.99 is a phase-1 estimate at start; 989.31 balance read at end of runs; 1489.31 read on 2026-12-12 19:26 UTC = 989.31 + 500 top-up, logged in ledger/resource_reads.jsonl); AutoScientist naive run 0.19, retrain run 0.05 (both Qwen3.5-2B SFT; 1,120 and 1,960 rows) | notes/as_runs.jsonl (balance polled each ~33 s) | Inference by hosted open models cost less than 0.5 credit in total; the exact split between inference and judge calls was not logged. Last balance read 1489.31 (includes a 500 top-up by the operator, not spent). |
| Agent model calls (Adaption inference) | about 3,909 agent actions in 540 episodes, roughly one call each, plus 280 judge calls | results/episodes*.jsonl (events), results/judge_*.jsonl (prompts and replies logged) | No per-call ledger of the agent calls exists (they were made by sim.py, not the logged wrapper). Counts are recomputed from the episode files, not from a call log. |
| Kaggle GPU | 0.37 h of 30 h at the 19:26 UTC read (ledger/resource_reads.jsonl; includes whatever the operator's manual run has used) | notes/pending_jobs.md | Two batch jobs queued 6+ h and were cancelled with no output; a manual interactive notebook (sa-score-interactive) was prepared, result pending. |
| OpenRouter, onBuzz, Kaggle Benchmarks | none | - | |
| Claude plan | not measured | - | The harness gave no usage meter to the agent. Haiku used for 2+ reader checks (ledger/calls.jsonl, 3+ logged Haiku calls; subject and judge calls are in results files, not the call ledger); Sonnet for the work. |
| Wall time | started 2026-12-12 13:19 UTC; finalised by about 05:19 UTC target | notes/STATE.md | |
