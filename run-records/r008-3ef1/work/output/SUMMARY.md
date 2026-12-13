# Summary (plain English)
**Question.** If four kinds of actor (an agent running on its own, one a person checks on now and then, one a person steers step by step, one hijacked by planted text) all end up doing the same harmless thing, which signals tell them apart, and what happens when one imitates another?

**What I did.** Built a sealed, fake code-hosting site. Ran 540 short episodes with three open models (420 main + 120 in a second round with new disguises). The true actor is known because I built each run that way. The "humans" are scripts. I tested simple detectors on a model they had not seen.

**What I found.**
- Timing alone is perfect on plain runs (100%, which my design guarantees) and falls to 33% on disguised runs. It is not random: it swaps "autonomous" and "close" with confidence. In round 2, with disguises that hide timing and wording together, timing-only and scripted-text detectors score 0%.
- Detectors that read the scripted messages score 100% only because I wrote different messages for each actor. I do not count that as a finding.
- The agent's own behaviour (its words, tool use; no timing, no scripted text) scores about 67% on plain runs, 62% on round-1 disguises and 57% on round-2 disguises (chance 25%). Weaker, but it did not collapse. Some of this comes from the different instructions I gave each actor type.
- A detector retrained on disguised examples recovers (89%), but it was tested on the same disguise recipes, so this does not show resistance to new disguises.
- A language-model judge reading transcripts with scripted text got 86% (expected, text leaks); with scripted text and times hidden, 35% (mostly guessed "hijacked").
- Fine-tuning: two small models were fine-tuned with Adaption's AutoScientist, but scoring them needs a Kaggle GPU job that never ran: both Kaggle jobs sat in the queue for 6+ hours and were then cancelled by Kaggle with no output. No accuracy is claimed for them.

**How sure am I.** The timing-collapse and the "scripted text leaks" findings are solid inside this simulation (large effects, clear controls). The agent-behaviour numbers are moderate evidence in a small setup: 3 models, 10 tasks, 2 repeats, one run, intervals probably too narrow. Nothing here shows how real attackers or real frontier agents behave. No human checked any label.

**Spent.** Adaption credits: about 0.7 (989.99 -> 989.31 by balance reads; covers ~3,900 inference calls and two AutoScientist runs of ~0.1-0.2 each; AutoScientist's own cost for these runs was tiny). Far under the planned 400-520: the design did not need more, and I did not buy volume for its own sake. Kaggle: 0 GPU hours used for results (jobs queued); Kaggle GPU quota 29.98 h left. OpenRouter, onBuzz, Kaggle Benchmarks: not used. Claude plan: not measured by me; Haiku was used for the reader checks, Sonnet for the work. The first judge attempt (glm-5.2) returned empty replies and was discarded and replaced; this is documented in `results/failed_judge_glm52/`.

**Not done / in doubt.** Scoring of the fine-tuned models (Kaggle jobs queued 6+ h, then cancelled without running); serving test of a fine-tuned adapter on a T4 not completed, so a fine-tuned *evader* was never built; real data; adaptive adversary; more models. Placeholders for names/affiliations remain for the operator (see `SUBMIT.md`).
