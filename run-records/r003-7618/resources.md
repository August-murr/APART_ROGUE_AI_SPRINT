# Resources for phase 1c (rescoping run) — supersedes phase-1 caps where stated

Everything in the phase-1 resources description still holds (same keys, limits, facts) EXCEPT:
- **Adaption spending cap for this run: 60 credits total** (balance now ~997.99). The goal is to know what a full
  project would cost; the 5 proposals themselves should plan >= 500 credits each. AutoScientist: ONE small SFT test
  run allowed, smallest base model, cancel when it has cost 45 credits; never run DPO now. Hard rule: if the balance
  falls below 935 at any read, stop spending.
- Claude plan: the 5-hour window pause is 65% (it may be already near it when you start; the infrastructure will pause
  and resume you, don't fight it), weekly pause 95%. Be frugal: this run should use at most 20 points of the 5-hour
  window. Prefer Haiku subagents for reading. Non-Claude calls (Adaption, OpenRouter) cost no plan usage.
- OpenRouter <= 40 requests, Kaggle: none needed, onBuzz: none needed.
- Hard stop for this run: see AAR_DEADLINE; write PROPOSALS_V2.md early and refine.
# Resources and limits for this run (phase 1: tests and proposals)

Written by the operator's assistant on 2026-12-12 ~07:20 UTC from measurements made that morning. Everything here was
checked live unless it says "unverified". This file is authoritative: anything it does not mention, assume you don't have.

## Time
- **Hackathon deadline: Sunday 2026-12-13 23:59 AoE = Monday 2026-12-14 11:59 UTC.** About 52 hours after this run
  starts. The operator needs time to read your proposals, choose, and then phase 2 (execution + report + packaging)
  must fit before that. So phase 1 is a hard **120-minute** run: use roughly 25 min for reading, resource tests and
  history study each, 30 min for the proposals, and the rest for review cycles. Check `date +%s` against `$AAR_DEADLINE`.
- Phase 2 (after the operator chooses) will have roughly 30-36 hours of wall-clock, split into runs of several hours.

## The Claude plan (your own thinking and every `claude` call, reviewers included)
- One Claude Pro subscription shared with the operator. For the whole sprint the operator allows about **25 points of
  the weekly limit** (weekly use was 66% when this run started; the infrastructure ends everything at 91%) and the
  5-hour window pauses everything at 65%. This run is also capped by `--max-usage 40` points of the 5-hour window.
- Measured earlier: a 30-75 minute Sonnet run with about 5 review cycles costs 9-13 points of the 5-hour window and
  about 1-2 weekly points. So the Claude plan is not the tightest resource, but phase 2 needs most of it: spend
  frugally now (about one fifth of the sprint's share). Haiku is far cheaper than Sonnet; use it for bulk calls.
- Everything non-Claude (below) costs no plan usage: prefer it for bulk work, subjects, judges and generation.

## Adaption credits: the main resource (key: `ADAPTION_API_KEY`)
- **The balance is 1000 credits** according to the API (`available_credits` in an `estimate=true` response) and the
  operator's dashboard. The sprint page says "$500 in Adaption Platform credits per participant, $1,000 per winning
  team member"; how credits relate to dollars is unknown, so treat **1000 credits** as the budget. Unused credits stay
  on the account; new monthly credits are added on top. The plan is the free tier (invent up to 5,000 rows per request).
- Phase 1 spending cap: **at most 30 credits** in total, measured by balance before and after (read it for free with
  `POST /datasets/invent {"prompt":"x","rows":10,"estimate":true}` -> `available_credits`). Phase 2 will have the rest.
- Python SDK: `pip install adaption` (0.21.0), reads `ADAPTION_API_KEY`. HTTP base: `https://api.prod.adaptionlabs.ai/api/v1`
  with `Authorization: Bearer $ADAPTION_API_KEY`. Docs: `inputs/ADAPTION_DOCS_FULL.txt` (search it) or
  https://docs.adaptionlabs.ai (its `llms.txt`). Products: **Adaptive Data** (improve, expand, translate, localise
  datasets; preference pairs), **Invent-a-dataset** (generate a dataset from a prompt), **AutoScientist** (fine-tunes an
  open model with SFT or DPO on your dataset and returns the best checkpoint; automates data and recipe iteration),
  and a **Responses API** for hosted models and "inference stacks" with tools.
- Measured so far: `GET /datasets` works (no datasets). `POST /datasets/invent` with `estimate:true`: 10 rows =
  1 credit. One tiny Responses call to `gemma-4-31b-it` cost about 0.000004 credits. Hosted models for the key:
  gemma-4-26b-a4b-it, gemma-4-31b-it, glm-5.3-flash, glm-5.2, qwen3.5-397b, qwen3.8-27b, deepseek-v4-flash,
  nemotron-SEA-LION-v4.8-120b-a12b, qwen-SEA-LION-v5-397b-a17b-plus, deepseek-v4.1-flash-1017. Prices in credits per
  million tokens (input / output): gemma-4-31b 0.09/0.34, gemma-4-26b-a4b 0.077/0.26, deepseek-v4-flash 0.045/0.14,
  glm-5.3-flash 0.15/0.50, qwen3.8-27b 0.039/1.25, qwen3.5-397b 0.55/3.5, glm-5.2 1.4/4.4. So **model inference through
  Adaption is almost free in credits** (tens of millions of tokens per credit-hundreds) and could serve as a large
  free subject/judge/simulation engine; verify this, and check rate limits, concurrency and any terms in the docs.
- `GET /autoscientist/models` lists trainable base models (for example Gemma 3 4B, Gemma 4 31B, Qwen 3.5 0.8B/4B/9B,
  Llama 3.2 3B, gpt-oss 20B/120B). Documented limits: SFT needs at least 1,000 rows for the small models; alignment
  (DPO) needs at least 12,000 preference pairs; the free plan caps rows per launch. **AutoScientist has no cost
  estimate before launch** ("training can consume credits") and its cost is unknown: **do not launch a training run in
  phase 1**. A proposal that depends on it must say how its cost would be bounded first (for example the smallest run,
  watching the balance, stopping early) and what happens if it costs most of the budget. The MCP/tooling docs mention a
  "recommend hyperparameters" step that may be free: check.
- Use only what the terms allow. Adaption is a sponsor offering these credits for the hackathon; use them for the
  project, not to mine free inference for unrelated purposes.

## OpenRouter (key: `OPENROUTER_API_KEY`), free models only
- Endpoint `https://openrouter.ai/api/v1/chat/completions` (OpenAI-style). The key has a **$0.50 lifetime spending cap**
  (expires 2027-01-10): consider paid models unavailable. Use the `:free` models.
- Free models listed: `meta/muse-ember-1.1:free` (1M context), `google/gemma-4-26b-a4b-it:free`,
  `google/gemma-4-31b-it:free`, several `nvidia/nemotron-3*:free`, `liquid/lfm-3-1.7b:free`, `recursive/flint-*:free`,
  `scaledown/toolcall:free`.
- **Limit: 1,000 free-model requests per day for the key, one pool shared by all free models** (`GET /api/v1/key` shows
  `free_model_daily_requests`; failed requests don't count; the counter lags about a minute).
- Measured: `muse-ember-1.1:free` works (a one-word answer still used ~170 completion tokens of reasoning, so give
  `max_tokens` generously). Both Gemma 4 free models returned **HTTP 429 every time** ("rate-limited upstream, shared pool",
  Google AI Studio) in six tries over several minutes: unreliable. Phase 1 cap: at most 60 free requests.

## Kaggle (key: `KAGGLE_API_TOKEN`; tools in `tools/kaggle_job`, `tools/kaggle_wait`, `tools/kbcall`; optional)
- A key to the operator's personal Kaggle account. **GPUs only, no TPUs** (TPU jobs silently run on a CPU).
  **30 GPU hours** this week (2x T4), all unused now; it **refreshes only on Saturday 2026-12-19**, after the sprint,
  so these 30 hours are everything for the hackathon, shared with the operator. `kaggle quota` shows what is left.
  Nothing enforces a limit: notebooks outlive sandboxes and keep using hours, so always set a timeout
  (`kaggle kernels push -t SECONDS`).
- **GPU jobs wait in Kaggle's queue from about 2 minutes to about 90 minutes** (seen: 85-90 min once).
  Submit early and do other work while it queues.
- Everything you create there must be private, named with prefix `sa-`; don't change or delete anything that exists;
  never submit to competitions or post anything. No internet restrictions known inside notebooks.
- **Kaggle Benchmarks model calls** (same key): $10/day and $100/month of free calls to about 40 models from other
  families (Claude, GPT, Gemini, Grok, Kimi, Gemma...). Today: $10.00 left of the day, $97.74 of the month. `kaggle
  benchmarks quota`. Kaggle offers it for evaluating models: use it where models are tested, compared or used as
  judges, not as a general engine. Phase 1 cap: $0.50.

## onBuzz (key: `ONBUZZ_API_KEY`): the least known resource (sponsor: Loxia)
- The page says every participant gets **$50 in onBuzz starter credits** and that onBuzz is "an AI agent harness for
  software development": desktop app, browser workspace (https://onbuzz.loxia.ai), or CLI (`npm install -g onbuzz`,
  then `onbuzz web`). There is a **$5,000 team prize in onBuzz credits** for the highest-rated project that used onBuzz
  agents (judged on the same criteria as all others). Whether this key holds those credits is unverified.
- Found by the operator's assistant by reading the public npm package (no public API docs exist): the hosted backend is
  `https://loxia-api-g7hrb8bxdae8a2h7.z02.azurefd.net`. The key is valid there (`Authorization: Bearer $ONBUZZ_API_KEY`;
  a bad key gets 401). `GET /llm/models` lists 38 models with per-1K-token prices (OpenAI GPT-4/5/6 families, Grok,
  Kimi, DeepSeek, Llama 4, image/speech models; **no Claude**). `POST /llm/chat` with JSON
  `{"message": "...", "messages": [], "model": "gpt-5.4-nano", "stream": false}` returned the answer plus token usage. The
  balance can't be read with this key (the endpoints that report it need a login session).
- It is the sponsor's backend for its own app and undocumented: the terms are unread. Treat it as: **test lightly and
  find out what it could give a project** (phase 1 cap: about 20 calls, below the equivalent of $0.50), tell the
  operator what you learn, and don't build a plan on bulk use of the raw endpoint. If the real value is the agent
  harness itself, say what that would need (a human? a browser?) and whether you could run it headless in the sandbox.

## Compute: this sandbox and Modal
- Your sandbox: 2 CPU, 4 GiB RAM, no GPU, no root, internet access; it ends at the deadline. It runs on the operator's
  Modal account, which has limited credit: don't leave the sandbox idle on purpose. You have no Modal access, and no
  other machine than Kaggle's GPUs. Files outside the working directory vanish when the run ends.
- Python and Node packages can be installed with `pip install --user` / `npm`; Debian packages can't.

## What you can't do (will not be provided)
No GPU on Modal, no paid model APIs beyond the caps above, no ability to receive inbound network traffic (so no live
honeypot), no accounts to create, no email, no Discord.

## Reporting
Keep a measured **resource ledger** (what each resource cost in this phase) and put it at the end of PROPOSALS.md.
Send the operator at most two short messages with `aarctl say`: one when `output/PROPOSALS.md` is first complete and
one at the end (what is ready, what is in doubt).
