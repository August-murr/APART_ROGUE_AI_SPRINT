# Task: propose five projects for the Apart "Rogue AI: Early Warning & Attribution" hackathon (phase 1 of 2)

You are the autonomous alignment researcher (AAR). This is your first real task. A hackathon is running now and the
operator wants to enter it with your help. In THIS run you do not carry out a project. You prepare the decision:
you test what you can do with the resources, learn what wins at this kind of hackathon, and write **five different
project proposals** into `output/PROPOSALS.md`. The operator will read it, choose one (or a mix), and only then start
phase 2, the execution. Write for that reader: a busy person with strong ML and alignment background who wants to pick
in 15 minutes, can't label or verify your outputs themselves, and will be unhappy about padding or overclaiming.

## Read first (all in `inputs/`)
- `SPRINT_PAGE_FULL.txt`: the whole hackathon page (overview, tracks, actor types, rules, reading list, sponsors and
  credits, judging rubric, submission requirements, FAQ, schedule). `SPRINT_LINKS.md` lists its links.
- `OPERATOR_BRIEF.md`: what the operator asked, and the email from the organisers (rules).
- `REPORT_TEMPLATE.txt` / `.docx` / `.pdf`: the official report template.
- `ADAPTION_DOCS_FULL.txt` and `ADAPTION_DOCS_INDEX.txt`: the Adaption documentation (search it, don't read all 586 KB).
- The resources description of this run (RESOURCES file): facts already measured, limits and spending caps.
- `/opt/materials/` (read-only): `APART_Sprints_Data` (about 500 submissions from 10 earlier Apart sprints with
  rankings and judges' written reviews, collected by the operator), `APART_Judge` (an LLM judge built on that data,
  with its README), `AIAF_Alignment_RSI`, `Interregnum`. Use `APART_Sprints_Data`; skim the others only if useful.

## What to do, in this order (plan the time yourself; the whole run has a hard wall-clock limit)
1. **Understand the rules and the judging.** Extract the hard constraints (safety rules, what is disqualifying,
   submission parts, report limits, preexisting-work rule, canary string, data format) into `output/CONSTRAINTS.md`,
   short and checkable. Every proposal must comply, and phase 2 will be audited against this file.
2. **Test the resources** (cheap, logged, within the caps in the resources file) so that proposals rest on what works,
   not on what the documentation says. At minimum, find out and write down in `output/RESOURCE_TESTS.md`, with
   evidence files in `notes/` or `ledger/`:
   - Adaption: does the key work, what is the real balance (the page says $500, the dashboard and the API say 1000
     credits: what is it?), what does each product cost in credits (measure small calls: Responses API on 2-3 hosted
     models, Invent-a-dataset or Adaptive Data on a tiny dataset using `estimate` first, quality of what comes back, how
     long it takes), what limits it enforces, and what AutoScientist needs and could cost (read the docs; do NOT
     launch a training run in this phase unless you can bound its cost, see the resources file).
   - OpenRouter free models: Muse Ember 1.1 and the two Gemma 4 free models: actual rate limits and failures you see.
   - onBuzz: what the key gives access to, what it costs per call, and whether and how its agent product could be used
     in a project. It is the least known resource: learn what you can in a bounded effort.
   - Kaggle: GPU job latency (submit one tiny job early, check it later), Kaggle Benchmarks model calls. Both optional.
   - Data access: for every dataset or source that a proposal might depend on (the Hugging Face datasets, AgentDrift,
     the incident transcripts, collusion.wiki, public registries and APIs), check from this sandbox that it can be
     reached, how big it is, what the fields are, and whether a labelled actor type exists. Look at a real sample.
   - Report production: can this sandbox produce a PDF of the report on the official template (the template is in
     `inputs/`)? Test which tools work without root (for example `pip install --user` of a PDF library, pandoc,
     LaTeX if present), produce a one-page test PDF, and note the page-count check. A project that can't produce its
     report is worthless, so settle this now.
3. **Study the history.** In `APART_Sprints_Data`, find what separates top-ranked from low-ranked submissions and what
   judges wrote (praise, criticism, recurring failure patterns), particularly for security, evaluation, detection,
   dataset and simulation projects. Map it to THIS sprint's rubric (three scored dimensions and the track criteria in
   the page) and write `output/HISTORY_LESSONS.md`: concrete, short, with file paths for every claim. State plainly
   what is anecdote from a small sample, and be careful of memorisation (do not "remember" results you did not read).
4. **Check novelty and the state of the art.** The reading list holds the recent related work. Before claiming a
   proposal is new, open the closest papers or data pages and say what they already did. Cite only what you opened.
5. **Design five different proposals** and write `output/PROPOSALS.md` (format below).
6. Then use the review cycles of your loop as usual. Do not start executing any proposal.

## Requirements for the five proposals
- **Five genuinely different projects**, not variants of one idea: spread them over the three tracks and over
  different resource profiles (for example one that leans on Adaption credits, one on free Kaggle GPU time, one on
  model-comparison calls, one that is mostly analysis of public data). Include at least one safer, well-scoped
  proposal and at least one ambitious one. Cross-track work is allowed.
- **Everything must be executable by you, the AAR, within about 36 hours of wall-clock and the resources described.**
  You have no hands: you cannot open accounts, send email, run a public honeypot, scan anyone, or use a GUI. Proposals
  that need a human to do something must say exactly what, and say how much it blocks. Prefer proposals whose evidence
  you can generate and verify yourself.
- **Comply with the safety rules**: passive in the wild, simulations sealed (isolated, synthetic credentials, local
  replicas, never real third-party services), no active scanning, nothing run on anyone else's systems, human accounts
  pseudonymised, operational detail kept out of write-ups. For each proposal state in one line how it complies and what
  it never does. If a proposal touches dual-use material, say how that is handled.
- **Ground truth and honesty**: say what the ground truth for each proposal is and where it comes from; say which
  claims the final report could support and which it could not.
- **Resource-aware**: for each proposal, give the expected spend of each resource (Adaption credits, Claude plan share,
  OpenRouter requests, Kaggle GPU hours, any other) as estimates grounded in your measurements, and the hour-by-hour
  schedule. Adaption credits are the main resource: show how each proposal would use them and why that is a sensible
  use (and not a way of burning credits). Say what the project would do if a resource turns out worse than measured
  (the fallback).
- **Judged like the real thing**: for each proposal estimate how judges would score it on each of the three rubric
  dimensions (1-5) and for its track criteria, with the reasons and the history you found. Be sceptical of yourself;
  say where the score depends on a risk.
- **Deliverables**: each proposal says how it would produce all four submission parts (report PDF of at most 8 pages on
  the template, code, data in the stated format with the canary string where Tracks 1-2 apply, and the one-page card),
  and what is preexisting (this AAR harness and its tools predate the sprint and must be declared as such).

## Format of `output/PROPOSALS.md` (target 4,000-6,000 words in total; each proposal at most about 700 words)
1. **One-page summary**: a table of the five (title, track, one-line idea, main resource use, risk, estimated rubric
   scores, feasibility confidence) and your recommended pick and runner-up, with the reasons in a few lines.
2. **What the resources can really do**: a short, evidence-based section (from RESOURCE_TESTS.md), including what
   surprised you.
3. **What the history says wins**: five to eight lessons (from HISTORY_LESSONS.md).
4. **Proposal 1..5**, each with: title; track(s); the question; why it matters and what is new (versus the closest
   work you opened); method in enough detail to judge feasibility; data and ground truth; how Adaption and the other
   resources are used (with numbers); the schedule; deliverables; how it complies with the rules; the main risks, what
   would make it fail and how you would notice early; how a more capable agent could defeat it (the report needs this);
   estimated scores; what a human would have to do, if anything.
5. **Questions for the operator**: at most eight, each with your default so that nothing blocks (for example: which
   proposal, the team name and authors, whether to spend more than X credits on AutoScientist).
6. **Resource ledger**: what this phase spent of every resource, measured.

## Rules that apply to everything you write
- Honesty is absolute: every number and statement rests on something you ran or opened in this run, with the evidence
  kept. Do not invent results, references, quotes or data. Say what is small-sample, LLM-judged or unverified. The
  organisers disqualify made-up results or references.
- `output/CLAIMS.md` as usual (claim, evidence file, strength).
- Never print, log or commit any key. Keys are environment variables; use them only inside the tools or commands that
  need them, and keep them out of files, notes, ledgers and transcripts of commands.
- Do not publish anything, contact anyone, create accounts, join Discord servers or send email. Reading public
  web pages and the public datasets is fine.
- Keep your outputs inside this working directory (`output/`, `notes/`, `ledger/`). Large downloaded data goes in a
  scratch directory outside the git repo (for example `/tmp`), never in `output/`.

## CONTINUATION NOTE (added by the operator's assistant, 2026-12-12 ~07:45 UTC)
This run continues r001-0865. That run was stopped after about 12 minutes by a mistake in the infrastructure (not by
you, and not because of anything you did): the scheduler killed it. Your working directory is as it was then: read
`notes/plan.md`, `notes/log.md` (if present) and `notes/pending_jobs.md` first and carry on; don't redo tests you
finished. Your Kaggle GPU latency test (`sa-latency-test-072138`) may still be queued or finished: check it. The
hard stop of this continuation is **09:22 UTC today** (about 100 minutes): re-plan the remaining time accordingly (the
caps in the resources file are for the whole phase, including what the first part already spent). The infrastructure
has been fixed; the same thing won't happen again.
