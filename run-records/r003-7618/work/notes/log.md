# Log (continuation run, started 07:30 UTC 2026-12-12; hard stop 09:12 UTC)
- 07:30 read notes from run 1: Adaption/OpenRouter/onBuzz/data tests existed; Kaggle test submitted 07:21:36.
- Kaggle latency job sa-latency-test-072138: output ok.txt written 07:21:57 -> started within ~20 s of submission, COMPLETE (no queue today). Quota still 30.00h GPU (tiny job).
- Spawned 2 sonnet subagents (history study; related-work/novelty). Expect: HISTORY_LESSONS.md, notes/sources.md, NOVELTY.md. Decision depends on them: proposals' novelty claims limited to what NOVELTY.md says.
- Adaption: 20-row invent job (2 credits, 0.1 credit/row) still 'running' >15 min after submission; wrote this down as a risk: invent is slow/possibly stuck, cannot rely on it as a bulk generator. Adaptive Data run on 100 uploaded rows: estimate 1 credit, 12 min (0.01/row = 10x cheaper than invent).
- onBuzz: pip nodejs-wheel-binaries + `node .../npm-cli.js install onbuzz` works; `onbuzz serve` (LOXIA_API_KEY=ONBUZZ key) starts headless and fetches 38 models; REST routes /api/agents/* exist. Agent creation not tested (bounded effort).
- OpenRouter burst of 8 parallel muse-ember requests: all 200 in <=5.5 s total (reasoning eats ~800 tokens).
07:48:04
- Hostile review (notes/review1.md) found: unsupported qwen3.8-27b, unsupported price claims (came from RESOURCES file, not measured by me), Invent timestamps not saved, hidden human steps, inflated scores, P5 'rogue' wording, P2 weak pseudonymisation. Response: fixing all in PROPOSALS.md.
- NEW MEASUREMENT: Adaption inference rate limit = 25 requests per minute per user (X-RateLimit-Limit 25; 25 sequential OK then 429 Retry-After 29-60 s) (notes/adaption_ratelimit.json). Earlier 16-burst was under the limit. This caps simulation volume: ~1,500 calls/hour => 7,200 calls ~ 5 h. Budgets in proposals must be re-expressed in calls.
- Pilot human latency (AgentLogs PR timelines, 3,000 events, 100 PRs with copilot_work_finished): median 841 s to next human event, IQR 173 s-11,841 s (output/results/pilot_human_latency.json).
- Tool loop works with function_calling on gemma-4-31b-it, deepseek-v4-flash, glm-5.3-flash (3-4 steps before hitting the rate limit in first attempt, notes/pilot_toolloop.jsonl first run overwritten by rerun).
- Review 2 (notes/review2.md) fixes applied: Retry-After figure, call counts, P1 definition (4 base + 3 evasive cells, 420 episodes), virtual-clock admission (positive control trivial by construction), P2 actor-type JSONL cut, P3 watcher cut, P4 record count and probe-regime claim corrected, caps unified (<=30 credits excl. AutoScientist; +150 if approved), ledger updated.
- Pilots done: human latency (output/results/pilot_human_latency.json), tool loop 6/6, probe ceiling (8 probes = 100% on 16 samples; single reply 37.5%), AgentLogs timing AUC 0.71/0.62.
- onBuzz source reading: agent creation via API 'waits for the user to allow it' unless from an OnBuzz window -> human gate likely.
