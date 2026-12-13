# Log (phase 2)
- 13:19 start. Plan: sim (7 cells x3 models x10 tasks x2 seeds), 6 signal groups, LOMO. Pilot 14 eps: all models complied -> no agent-ceiling issue.
- Kaggle serve test submitted 13:21, still queued >4h at 17:25 (free GPU queue). Fallback chosen: classical detectors + LLM judge; AS adapters scored only if Kaggle runs.
- Failure: first judge (glm-5.2) returned empty replies (reasoning used the token budget); discarded to results/failed_judge_glm52, switched to gemma-4-31b-it with 6000 tokens.
- Failure: sim lost 1 episode to an API timeout (UnboundLocalError in post); refilled by rerun.
- Hostile review 1 (self): round-1 'evasive' retraining reuses the same disguise recipes, and scripted text leaks labels -> response: added no_script view and a second round with two NEW disguises hiding both channels (120 eps). Result: text/timing detectors fall to ~0%, agent behaviour 57%.
- Haiku reader 1 and 2 (results/haiku_reader_*.txt): found undefined codes, 'every model followed' overclaim, 95 vs 100 mismatch, 'confidently' overclaim. Fixed in report.
- Spend: Adaption 0.68 credits (989.989 -> 989.314). Far below plan; design needed no more.
