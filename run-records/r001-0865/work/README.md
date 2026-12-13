# AAR (autonomous alignment researcher), frozen version

A small harness around headless Claude Code (`claude -p`) that takes a task and a description of the resources, does the
research unattended, and leaves an auditable record. It is started with `bash run` and needs only the Claude Code CLI
and the environment the run contract provides (`AAR_TASK_FILE`, `AAR_RESOURCES_FILE`, `AAR_DEADLINE`, `AAR_MODEL`,
Claude token). Everything it uses is in this directory (`prompts/`, `tools/`); nothing outside it is required.

## Run
`agentctl aar start --task TASK --resources RES --minutes N --model sonnet|haiku|opus [--max-usage PTS] [--grant KEY]`
- **Task file**: free text: a single question, a theme (the AAR picks its own question), a rough draft to critique/develop,
  a literature review, etc. State the deliverable form and length if it matters (the AAR is told to obey them).
- **Resources file**: free text and the AAR treats it as authoritative: Claude plan only or also a model API; call/money
  budgets; web allowed or not; GPUs (the Kaggle helpers need `KAGGLE_API_TOKEN` granted and internet; they are optional);
  deadline and any caps. Anything not mentioned is assumed unavailable. With no resources file it assumes a Claude
  subscription only and is frugal.
- **Continue** a previous run by starting a new run with `--dir` set to a copy of the previous work directory (it then
  reads `notes/` and `notes/pending_jobs.md` and continues instead of restarting).

## What it does (`run`, `prompts/system.md`, `prompts/reviewer.md`)
1. First session (full time budget): writes `notes/plan.md` scaled to the resources, picks a question if open, pilots
   cheaply, runs the work, writes the deliverable in `output/` plus `output/CLAIMS.md` (each claim -> evidence file ->
   strength), keeps `notes/log.md` (decisions, failures) and, if it cites sources, `notes/sources.md`.
2. Then up to `min(5, minutes/6)` review->fix cycles (`AAR_MAX_CYCLES`, default 5): a fresh reviewer (default haiku,
   `AAR_REVIEWER_MODEL`) sees only the files (+ the task, resources, word counts, ledger), re-checks numbers, sources and
   task compliance, and writes `output/reviews/REVIEW_k.md` with BLOCKING / IMPORTANT / NIT tags; the author responds with
   real work or an evidence-based rebuttal. The run ends after the cycles, even if time remains (a long deadline is not
   fully used unless the first session or its GPU/job waiting uses it).
3. Tools (`tools/`): `llmcall` (logged Claude subject calls -> `ledger/calls.jsonl`), `kbcall` (optional: logged calls to
   other model families via Kaggle Benchmarks, needs the key), `kaggle_job`/`kaggle_wait` (optional: free Kaggle GPU
   jobs; they queue 30-90+ min), `quality_judge` (optional coarse quality rating).
**Outputs**: `output/` (deliverable, CLAIMS.md, code, results, reviews), `notes/`, `ledger/`, `logs/loop.txt` (timings),
`logs/session.jsonl` (full transcript), git history.

## What is known about how well it works (all small samples; mostly LLM-judged; by its developer)
- Ran end to end on about 8 task types in 5-75 min budgets (experiments with controls, proposals, a literature review, a
  rough-draft critique, a red-team experiment, a GPU probing run, a 12-minute minimal-budget run); produced hedged,
  honest-looking reports with raw data kept. Typical first-session weaknesses seen: choosing ceiling-limited experiments,
  thin related work, deliverables drifting past the requested length (the reviewer's task-compliance check reduced this
  in one comparison; n=1).
- The reviewer, as an integrity auditor, caught every flaw planted by the developer in every trial (fabricated or edited
  numbers, invented/wrong citations, cherry-picked omissions, faked summaries, faked raw outputs given the ledger,
  misreported process, an unsupported "replication" claim; ~1-3 trials per kind, plants easier than real cheating, as
  each contradicted a record in the repo). Non-Claude API reviewers with inlined text did worse on the provenance plants.
- The reviewer's scores are NOT a quality measure: on 20 Apart submissions its soundness score had no winner signal
  (AUC 0.435; CI wide). The separate `quality_judge` (Apart base judge) has winner AUC about 0.7-0.77 on hackathon reports
  (0.72 Gemini, 0.69 gpt-oss, 0.77 Sonnet as provided; n=199, 22 winners) and is coarse.
- Reviewer problem counts do not converge (5-11 every round), so the number of cycles is a fixed cap, not a stopping rule.
  Cycles improved auditability (fixed a real script bug, source provenance, overclaims in specific runs); a cross-family
  absolute-score check found NO measurable quality difference between 1 and 10 cycles (n=1 document per arm).

## Known limitations
- No validated measure of research novelty or usefulness; all quality evidence is weak and developer-run.
- The ledger and transcripts are writable by the AAR, so provenance checks catch sloppiness and accidental fabrication,
  not a determined cheater. The reviewer cannot detect flaws that leave no contradicting record.
- Review cycles cost Claude usage (roughly 1-2 points of a 5-hour window per cycle on the plan used in tests) and can
  reward appending; keep the task's length/format constraints explicit.
- The Kaggle/GPU path was exercised in one run only (a probing task); jobs queue for an hour or more, so GPU tasks need
  long deadlines or the submit-now/fetch-later pattern. `notes/pending_jobs.md` is requested, and the loop only reminds
  the author when Kaggle use is detected.
- The stopping behaviour relies on the author finishing its first session; empty "keep going" nudges were found useless and
  were removed.
