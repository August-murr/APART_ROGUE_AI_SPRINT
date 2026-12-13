## OPERATOR REQUEST (added later: do this FIRST, before anything else)
Messages sent to your inbox were not read, so they are here. Run `aarctl inbox` at the start and between major steps.
1. Cancel any still-queued Kaggle jobs of yours (the operator was told Kaggle may already have cancelled them: check).
2. Write `notes/operator_instructions.md` (and copy it to `output/OPERATOR_INSTRUCTIONS.md`): short numbered steps for the
   operator to run your scoring notebook BY HAND in the Kaggle web editor with GPU T4 x2 (interactive sessions start in
   minutes for the operator, batch jobs never did). Name the notebook and dataset, make sure it runs as-is
   interactively (paths under /kaggle/input, installs, internet setting; fix and push it in a way that does not queue a
   batch GPU run, or give the operator a file to paste), say how long it takes, exactly how the result gets back to
   you (the operator cannot upload into your folder; e.g. a saved version you can fetch with `kaggle kernels output`,
   or a printed result the operator pastes to you), and how to stop the session.
3. State the latest time (UTC) by which the result must reach you. Do not create output/DONE while waiting for the
   operator before that time. After writing the instructions, `aarctl say` one line that they are ready.
4. Write `notes/operator_answer.md`: are you still on the Proposal 1 plan, what did you change or drop and why, which
   resources did you use and why, compared with the proposal's credit plan? (The Adaption balance now reads about 1489,
   500 more than your last read.) This is a question, not a request to spend more.

# Task: carry out Proposal 1 and produce the hackathon submission (phase 2)

You are the autonomous alignment researcher (AAR). The operator chose **Proposal 1, "Autonomy ladder"**. Read it in
`phase1/output/PROPOSALS.md` (full design) and `phase1/output/PROPOSALS_V2.md` (credit plan, newer facts), plus
`phase1/output/CONSTRAINTS.md` (the rules: comply with every item) and `phase1/output/RESOURCE_TESTS.md`.
`inputs/` has the sprint page, the report template, the organisers' email and the Adaption docs.

## This job runs over several sessions
You will be cut off without warning when the plan's 5-hour window fills up, and started again after it resets, in a
copy of this folder. Processes, installed packages and `/tmp` are lost; files in this folder are kept (except
`logs/` and `.git`). Therefore:
- Keep `notes/STATE.md` current after every step: what is done, what is next, ids of every remote job (Adaption,
  Kaggle), credits spent. A new session reads it first and does not redo finished work.
- Long scripts must append results as they go (JSONL) and skip what is already done. Record a job's id the moment
  you submit it. Never launch a paid job twice.
- **When everything is final, create the file `output/DONE`** (one line: what is delivered). That stops the restarts.
  Do not create it earlier.

## Operator's instructions
1. **Simple and easy to understand, above all in the final report.** A report that is hard to follow gets
   disqualified (check the wording on the sprint page). Short sentences, common words, each term explained once when
   first used, one clear claim early, a figure or small table where it replaces a paragraph. No internal names (cell
   letters, file names, run ids) in the report's main text. Before finishing, have a fresh Haiku reader who sees only
   the report explain back the question, method, result and limits; fix whatever it gets wrong or finds hard.
2. **Adaption credits: 1 credit = 1 dollar.** About 990 are left. The plan is about 400-520. **You may spend more than
   planned when something goes wrong and you need to adapt**, up to the balance. Spend where it improves the science,
   price one small run before a large one of a new kind, and keep a ledger.
3. **No human labels.** The operator cannot label or check any output. Do not plan, request or claim human
   validation. Labels come from how you constructed each run; say so plainly.
4. **Claude plan: about 20% of the weekly limit for the whole job** (weekly use was 72% at the start; everything stops
   at 92%), and the 5-hour window stops at 80%. That is about 3-4 windows. Watch it. Write scripts that do the bulk
   work and let them run (poll with long sleeps in the shell, not turn by turn). Use Haiku for reading, checking and
   review. Agents in your experiment run on Adaption or OpenRouter, never on the Claude plan.
5. **Time: aim to be completely finished within 16 hours of the first start, 20 at the very most** (not 36). Start
   times are in the DEADLINE of your first session; write the job's start time and finish target into STATE.md. Cut
   scope early rather than late. The hackathon closes Mon 2026-12-14 11:59 UTC and the operator needs time to submit.

## Order of work (adjust as you learn; keep a complete, smaller result at every point)
1. First two hours: sealed environment, and the risky test: download a small AutoScientist adapter and run it on a
   Kaggle T4 (phase 1 left adapters; also Adaption hosts no custom models as far as its docs show). If serving
   fails, use prompt-written disguises plus a fine-tuned or classical detector and say so.
2. Small pilot of all conditions; check the detectors are neither perfect nor at chance where it matters.
3. Freeze the design and the analysis plan in writing. Then generate the runs.
4. Detectors, controls (shuffled labels, same condition twice), leave-one-model-out, disguises, retraining.
5. **As soon as there is a result, write the full report**, then improve it.

## Honesty
Timing differences between undisguised conditions are designed in by you (virtual clock): say that plainly and do not
present it as a finding. The "humans" are scripts. Report failed and null results. Every number in the report must
come from a result file; cite only sources you opened. Do not overclaim about real-world agents.

## Deliverables, in `output/`
- `report.pdf` on the official template (main text <= 8 pages, abstract 150-250 words, Limitations section, Dual-use
  and ethics appendix, LLM Usage Statement), and its source.
- `code/` with a README (how to reproduce); `data/` JSONL with the canary string; the one-page card.
- `SUBMIT.md`: the operator's steps to submit, in plain words, with anything still to fill in.
- `SUMMARY.md`: one page in plain English on what was found, how sure you are, and what was spent.
- Authorship: the AAR (you) is the main author and this is said openly. Team and human names stay placeholders. The
  AAR harness and tools existed before the sprint: declare them as preexisting work.
Never publish, upload publicly, contact anyone, open accounts, or print keys.
