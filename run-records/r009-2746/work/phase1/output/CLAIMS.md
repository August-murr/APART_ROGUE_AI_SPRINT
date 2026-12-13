# CLAIMS (phase 1): claim -> evidence file -> strength

| Claim (where) | Evidence | Strength |
|---|---|---|
| Adaption balance 1000 credits; I spent 2.011 | `notes/adaption_tests.jsonl` (balance_before), `notes/balances.txt`, `notes/balance_final.txt` | verified-by-code (API reads); the second read is in `notes/log.md`/transcript only, rerunnable |
| Invent = 0.1 credit/row (estimates 10/100/500/1200 credits) | `notes/adaption_tests.jsonl` invent_estimate | verified-by-code |
| 20-row Invent job took ~29 min (07:23 -> 07:52), succeeded; rows coherent but labels circular | `notes/adaption_datasets_poll_final.json`, `notes/adaption_datasets_poll_0748.json` (still running), `notes/invent_sample_raw.bin` | verified by API reads; quality judgement is mine, n=20 |
| Adaptive Data 100 rows = 1 credit, ~12 min | `notes/adaption_adapt_estimate.json` | verified-by-code (estimate only, no run) |
| Responses API: 16 parallel OK, 1.7 s wall; probes cost 0.0016 credits | `notes/adaption_tests.jsonl` (burst16, balance_after_probes) | verified-by-code, single measurement |
| Muse Ember 14/14 OK; Gemma 4 free 429 | `notes/openrouter_tests.jsonl`, `notes/openrouter2.out`, `notes/openrouter_burst.jsonl` | verified-by-code, small n |
| Kaggle tiny job finished ~21 s after submit | `notes/kaggle_submit_time.txt`, `/tmp/kout/ok.txt` timestamps (not kept in repo; log in `notes/log.md`) | partly verified; single observation |
| onBuzz CLI runs headless, fetches 38 models | commands in `notes/log.md`; server log not kept in repo | LLM-run observation, unverified by saved file; rerunnable |
| AgentLogs sizes, fields; trigger counts; 0 automation ids in 400 tasks | `notes/data_samples.json`, `notes/agentlogs_event_types.json`, `output/code/test_data_samples.py` | verified-by-code (samples of 400-500 rows) |
| Pilot AUC 0.71 / 0.62 | `output/results/pilot_agentlogs_timing.json`, `output/code/pilot_agentlogs_timing.py` | verified-by-code; n=500, unadjusted, trigger grouping is my assumption |
| History statistics (81% vs 55% etc.) | `output/results/history_stats.json`, `output/code/history_stats.py` | verified-by-code (regex counts on a selected sample; produced by a subagent, not re-run by me) |
| History lessons 1-7 | `output/HISTORY_LESSONS.md` with file paths | anecdote (subagent's reading of reviews), not re-verified by me |
| Related-work statements (Dutta, Ghaleb, LIDAR, Lugoloobi, AgentDrift) | `notes/sources.md`, `output/NOVELTY.md` | opened by a subagent, quotes recorded; I spot-checked 4 quotes against sources.md only |
| Score estimates, feasibility %s, spend estimates | judgement in `PROPOSALS.md` | unverified estimates |
| Adaption inference limit = 25 requests/min/user | `notes/adaption_ratelimit.json`, `output/code/probe_adaption_ratelimit.py` | verified-by-code, single measurement; per-model vs global untested |
| Tool loop completes 6/6 on 3 hosted models; 31 calls cost 0.0015 credits (notes/balances.txt) | `notes/pilot_toolloop.jsonl`, `notes/pilot_toolloop_tokens.json`, `output/code/pilot_toolloop.py`; balances read before/after (in the run transcript; `notes/log.md`) | verified-by-code, n=6 episodes, one mock task |
| Human follow-up gap (comment/review after work finished), complete timelines: median 3,106 s (CI 2,128-4,249), p90 210,456 s, 431 gaps / 369 PRs | `output/results/pilot_human_latency_v2.json`, `output/code/pilot_human_latency_v2.py` (v1: 841 s, superseded: included merges/closes, truncated timelines) | verified-by-code, 4 windows of 3,000 events (not random sample) |
| Hostile review findings and fixes | `notes/review1.md` (subagent), fixes listed in `notes/log.md` | LLM review; fixes applied by me |
| onBuzz headless server fetched 38 models | `notes/onbuzz_headless_serve.log` (key redacted) | observation, saved log excerpt |
| Kaggle tiny job started ~21 s after submit | `notes/kaggle_submit_time.txt`, `notes/kaggle_ok_mtime.txt` | single observation |
| Probe pilot by probe count: 1 probe 0.70 (n=128), 2: 0.91, 4: 0.97, 8: 1.00 (n=16; Wilson 0.81-1.00), 4 models; v1 mixed-probe single reply 0.375 | `output/results/pilot_probe_k_arms.json`, `output/code/pilot_probe_k_arms.py`, `output/results/pilot_probe_ceiling.json`, `notes/pilot_probe_replies.json` | verified-by-code; tiny sample, TF-IDF + logistic, CV on 16 samples |
| Quote 'timing alone cannot separate...' is from the CSA note, not Unit 42 | `notes/fetched/csa.html` (1 match), `notes/fetched/unit42.html` (0 matches) | verified-by-code |
| AgentDrift README facts (CC BY 4.0, Llama-3.3-70B, task-disjoint split) | `notes/fetched/agentdrift_readme.html` | verified-by-code (grep) |
| AgentLogs trigger groups: mech 84 / human 293 / other 122 (21 other types) | `output/results/pilot_agentlogs_timing_v2.json` | verified-by-code |
| 9B AS run: 21.9 min, best_win_rate 0.2243, cost 0.000 (balance constant 989.988985 from launch to final read, no concurrent job) | `output/results/as_run_9b_final.json`, `notes/as_run9b_log.jsonl`, `ledger/balance_read_final.json` | verified-by-code (cost clean; win rate is platform-LLM-judged) |
| 2B AS run: 17.9 min, win 0.2944; cost NOT isolated (8.0 drop = concurrent Invent/Adaptive jobs) | `output/results/as_run_2b_final.json`, `notes/as_run_final.out` | verified-by-code (time/win); cost unverified |
| Invent 10/60 rows finished 26.3/33.7 min after submit; 0.1 credit/row | API `updated_at` read once; `notes/side_jobs.jsonl` (submissions) | single read, not saved polls; weak |
| Invent 60-row output unique, templated | `output/results/invent60_quality.json`, `invent60_download.csv` | verified-by-code |
| AS adapters downloadable: 2B 44,176,755 B, 9B 110,756,194 B | `output/results/adapter_download_check.json` | verified-by-code (not loaded/served) |
| Invent time vs rows: 3 points fit ~0.15 min/row; per-job vs per-row unresolved | API `updated_at` (single read), `notes/side_jobs.jsonl` | weak, extrapolation |
| 2B AS cost alignment: 7.0 drop after Invent submissions, 1.0 after Adaptive submission | `notes/as_run_log.jsonl`, `notes/side_jobs.jsonl`, `notes/adapt_test.jsonl` | verified-by-code (timing alignment, not proof of 0) |
