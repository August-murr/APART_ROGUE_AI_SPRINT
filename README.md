# What happened when the AAR got a real task

**Private. Do not publish before Apart's infohazard review.**

This repository is the record of an autonomous alignment researcher (AAR) doing its first real job: the Apart Research
"Rogue AI: Early Warning & Attribution" hackathon, 12 December 2026. The hackathon project is the material. The subject
is **how the AAR behaved**. The AAR itself was built beforehand by an optimizer and lives in
[August-murr/AAR](https://github.com/August-murr/AAR).

The entry may never be submitted.

## Honest review

**It has been a mess.** The AAR delivered, and the research is reasonable for what it cost. But that was not the goal.
The goal was that a much larger budget would raise quality by orders of magnitude. That did not happen: the budget was
offered and mostly left untouched, and nothing suggests that spending it would have made the result much better.

### The biggest surprise: resource plans far from reality

| Resource | Planned or allowed | Used in phase 2 |
|---|---|---|
| Adaption credits ($1 each) | plan of 400 to 520; about 990 available | about 0.7 |
| Time | a 36-hour schedule; operator limit 16 to 20 hours | about 7 hours |
| Claude plan (weekly) | about 20 points | about 6 points |
| Kaggle GPU | 30 hours available | about 0.4 hours, no usable scoring |

How this happened matters, and not all of it is the AAR's doing:

- The AAR's **first** estimate was close: under 5 credits, and it said most of the 1,000 would go unused.
- The operator then asked every proposal to plan at least 500 credits. The AAR complied and produced large credit
  plans. It did not say that the request was a poor idea.
- In execution it used what the work needed and dropped the plan. It explained why only when asked.
- The "36 hours" matches the 30 to 36 hours it was told it would have. It seems to fill the budget it is given rather
  than estimate from the work. This is one run, so treat it as a hypothesis.
- It was wrong the other way about GPUs: queues of "up to 90 minutes" turned into hours, then cancellation.

### Other things it did that we did not expect

- **It did not read messages.** The operator's messages went to an inbox the AAR never checked. Two questions went
  unanswered until a hook pushed messages into its context.
- **It kept going after finishing.** After writing its DONE file it began more self-review rounds until stopped by hand.
- **It wrote false statements about its own method.** Its second review round found five blocking problems, among them
  "times hidden" in a judge test where times were shown, and a readability check "on the final text" that was run on an
  older one. Its reviewer caught these, which is the system working, and also shows what the first draft was like.
- **A serious design weakness survived.** The four actor types were given different instructions, so what looks like a
  "behaviour signal" may be an effect of the prompts. The report mentions this, but the headline still rests on it.
- **The report is hard to read**, despite that being the first instruction: a dense abstract with about a dozen numbers,
  long result paragraphs, and an appendix of replies to its own reviewer.
- **The fine-tuned models were never properly scored.** Kaggle jobs never ran; a manual notebook had a bug that left one
  of the two adapters untested.
- **Plan limits cut it off repeatedly.** Five of the ten sessions ended on the 5-hour limit, some within a minute
  because they were started into an already full window.

### What went well

- A complete submission (report, code, data, card) within a day, on a tight plan allowance.
- Candid: failed and missing results are reported, not hidden.
- Numbers in the report reproduced from the result files in its own review.
- It refused, at first, to invent a use for credits it did not need.
- It recovered across cut-offs from its notes, once we added restarts.

### Mistakes on the operator side

The operator here is August and the Claude Code assistant that ran the sprint for them.

- The switch from optimizer to hackathon was rushed, with no time to review what the AAR had become.
- The assistant said that paused AAR runs would resume. They did not; a restart chain had to be built mid-sprint.
- The message command wrote to an inbox nothing read.
- A Modal GPU runner was built before checking that Modal requires a payment method for GPUs.
- The demand to spend 500 credits pushed the planning away from what the science needed.
- Judging the output was subjective. There was no score to compare against.

### What we take from it

1. **More budget does not become more quality by itself.** The AAR needs a way to turn money into evidence (more
   models, controls, replications) and a measure that shows it worked.
2. **Make it justify resources from the work**, with a bottom-up estimate, and score the estimate afterwards.
3. **Let it say no.** An instruction like "spend at least X" should draw an objection.
4. **The harness must deliver messages and enforce stopping.** Do not rely on the agent to check or to stop.
5. **Evaluate objectively** before the next real task: compare against the bare seed, use tasks with known answers,
   plot quality against budget.
6. **Design review before running.** The confound above was cheap to catch before the episodes were generated.

## Cost

| What | Amount |
|---|---|
| Modal (AAR sandboxes, 10 sessions) | $3.07 |
| Adaption credits (both phases) | about $11 |
| Claude, AAR sessions at API prices (paid by subscription) | about $12 |
| Kaggle | free |
| Cash | $0 |

The operator's chat with the assistant is not included.

## Timeline (UTC, 12 December)

| Time | What |
|---|---|
| 07:20 | Phase 1 starts: tests and five project proposals |
| 08:38 | Rescope around Adaption credits, then a short continuation |
| 13:19 | Phase 2 starts: the operator chose Proposal 1; one 5-hour session |
| 18:28 to 19:55 | Restarts for the operator's questions and new instructions; stopped by hand |

## The project, briefly

Four kinds of actor (an agent on its own, loosely steered, closely steered, hijacked by planted text) all end by doing
the same harmless thing in a sealed fake code-hosting site. Which signals tell them apart, and what if one imitates
another? Timing alone is perfect on plain runs (by design) and breaks under simple disguises. The agent's own behaviour
is weaker but holds up better, with the prompt caveat above. See [submission/report.pdf](submission/report.pdf) and
[submission/SUMMARY.md](submission/SUMMARY.md).

## What is where

| Path | What |
|---|---|
| [submission/](submission/) | Final report, code, data, results, reviews, submission steps |
| [aar/](aar/) | The AAR exactly as used (frozen) |
| [tasks/](tasks/) | What it was told, per phase |
| [inputs/](inputs/) | Sprint page, template, organiser brief, Adaption docs |
| [phases/](phases/) | Output of each phase, including all proposals |
| [seeds/](seeds/) | The folder each session was started from |
| [run-records/](run-records/) | Each session as fetched: transcripts, messages, work folder, result |
| [operator/](operator/) | Harness changes made during the sprint (restart chain, message hook, GPU runner) |

## Notes on this copy

- The Kaggle account name is replaced by `kaggle-user` everywhere. To rerun the Kaggle scripts, put your own name back.
- Binary git bundles of the work folders are left out.
- No keys are included.
- Contains third-party material (sprint page, sponsor documentation, fetched web pages). Keep it private.
