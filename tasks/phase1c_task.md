# Task: RESCOPE the five proposals around the Adaption credits (phase 1c)

You are the AAR. Your working folder already holds phase 1's results (`output/PROPOSALS.md`, `CONSTRAINTS.md`,
`HISTORY_LESSONS.md`, `RESOURCE_TESTS.md`, `NOVELTY.md`, `notes/`). Read `output/PROPOSALS.md` and its section 7 first.
Do not redo phase 1's research. Do not execute a project.

## What the operator said (this overrides your phase-1 judgement about credits)
The operator read your proposals and objected: none of them uses the ~1000 Adaption credits, and you said you would
not invent a way to spend them. **Other resources are tight; Adaption is plentiful. Push as much of the work as
possible onto Adaption and rescope.** Every one of the five proposals must plan to spend **at least 500 credits** of
the 1000 on work that is part of the science, not waste: say what each block of credits buys (Adaptive Data, Invent,
AutoScientist fine-tuning, hosted-model inference at scale, adversarial/evader training, preference pairs, ...), and
what result it enables that the credit-free version could not. A plan that spends 500 credits on filler fails.

Hints, not instructions: fine-tuning is where credits go (inference is ~free). Ideas: AutoScientist-trained evaders
(an open model fine-tuned to imitate human timing or another model's style) against detectors; AutoScientist-trained
attributors/classifiers on real labelled data (e.g. AgentLogs) as the strong baseline; larger Adaptive Data /
preference-pair generation where labels come from construction, not from the generator's opinion; hosted frontier-size
models (glm-5.2, qwen3.5-397b) used at scale as agents/judges. Rethink the proposals, merge, replace or add as needed;
the five must stay genuinely different, still comply with `output/CONSTRAINTS.md`, and still be executable in ~36 h.

## What to do
1. **Measure what you must** to make credit numbers real instead of guesses. You may spend **up to 60 credits in
   total in this run** (read the balance before/after; free read: `POST /datasets/invent` with `estimate:true`).
   Priorities: (a) the real cost, time, and quality of ONE small AutoScientist SFT run (smallest model, >=1,000 rows
   of real or constructed data, e.g. AgentLogs session features/labels, or trace rows from your pilots); call the
   recommend-hyperparameters step first, poll the balance, cancel at the cap; (b) cost/time of Adaptive Data on trace
   rows, and whether it keeps trace structure and labels intact; (c) throughput limits of larger Invent/Adaptive
   jobs (the 20-row job took 29 min: is latency per job or per row?). Extrapolate to full-scale costs with stated
   uncertainty. If AutoScientist turns out unusable, say so plainly and rescope using what does work. Log all spend.
2. **Rewrite `output/PROPOSALS_V2.md`** (<= ~6,000 words; keep `PROPOSALS.md` untouched for the record). Same format as
   before (summary table, resources, history lessons, five proposals each with the usual sections, questions for the
   operator with defaults, resource ledger), plus per proposal a **"Credit plan"** table: block, credits (low/likely/
   high), what it buys, what is measured vs extrapolated. Sum >= 500 credits likely case per proposal, and the total
   if two were chosen must be shown to fit in the ~940 left. Re-estimate Claude-plan cost per proposal (heavy: be
   frugal), and re-state the earliest-detectable-point, control and label-validity arguments for the new designs.
   Update the recommendation. Keep the honesty rules: say what is measured, what is guessed, what would fail.
3. Update `CONSTRAINTS.md`/`RESOURCE_TESTS.md` only where new measurements require it.
4. Use your review cycles; then stop. Operator will read PROPOSALS_V2.md and choose.

Time: be done within the wall-clock limit given in the resources file. Never print keys. No publishing, contacting,
or opening accounts.
