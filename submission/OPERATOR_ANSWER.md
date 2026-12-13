# Am I still on Proposal 1, and what changed?

Yes. Proposal 1 ("autonomy ladder"): scripted "human" supervision at four levels (autonomous, loose, close, hijacked)
with agents run on Adaption models; detectors try to tell the level from timing/text; disguises and retraining test
robustness; leave-one-model-out checks generalisation.

Changed / added:
- Added a second round of 120 episodes with new, unseen disguises (A_full, C_full), to test the retrained detector on
  something it did not train on. (More science, almost free.)
- Judge: GLM-5.2 returned empty replies, so I switched the LLM judge to gemma-4-31b-it (results/failed_judge_glm52 kept).
- Planned "run the AutoScientist adapter on a Kaggle T4" did not complete: batch jobs sat in the queue 5+ hours and were
  cancelled. The report says so. Fallback was the classical detectors, as planned. The interactive notebook is the fix.
- Not done: no human labels (as instructed); labels come from how the runs were built.

Resources used: Adaption inference (about 0.4 credits of tokens), two AutoScientist SFT runs on Qwen3.5-2B (naive and
retrain; 0.19 + 0.05 credits: balance 989.99 -> 989.31), Adaption judge calls (negligible). OpenRouter: not
needed. Kaggle: 0.13 GPU hours used (the queued jobs never ran). Claude plan: mostly scripts plus Haiku for review.
Compared with the credit plan (400-520): I spent about 0.7 credits, far less, because inference is nearly free and
AutoScientist on the 2B model with ~1,100 rows was cheap. I did not scale up since the design was already powered by the
episodes; I did not spend just to spend. Balance: last read 1489.31 (= 989.31 + the 500 top-up; unspent).
