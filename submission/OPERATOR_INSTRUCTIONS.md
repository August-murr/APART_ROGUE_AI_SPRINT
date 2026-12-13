# Run the scoring notebook by hand (about 25 minutes of GPU)

What it does: loads the small fine-tuned model (Qwen3.5-2B + two adapters trained on Adaption) and checks how well it
labels 968 held-out prompts (7 cut-points per episode from about 140 held-out episodes, so not independent).
**Untested warning:** I could not run this notebook myself (no GPU here); it has never executed end to end. The time (about 25 min) is an estimate. If it errors, paste the error to me. The report is already complete without it; this only adds one extra result.

Notebook: **sa-score-interactive** (private, your account (Kaggle Username)). Dataset it reads: **sa-adapters** (already attached).
Link: https://www.kaggle.com/code/(Kaggle Username)/sa-score-interactive

1. Open the link, click **Edit** (or "Copy & Edit" is not needed; it is your own notebook).
2. Right side, **Session options**: Accelerator = **GPU T4 x2**; Internet = **On** (needed to download the base model and
   packages). Check that Input shows the dataset **sa-adapters**.
3. Click **Run All** (do NOT use "Save Version" / "Save & Run All": that is a batch job and will queue for hours).
4. Wait about 20-30 minutes. The cell prints progress ("naive 0", "naive 100", ...) and ends with "finished" and a block
   between `RESULT_BEGIN` and `RESULT_END` (one line of JSON, about 1.5 KB).
5. **Copy that one JSON line and send it to me** (reply in the inbox). That is how the result gets back; you cannot
   upload into my folder. (Optional extra: Save Version -> "Quick Save" keeps the output; I can then try
   `kaggle kernels output (Kaggle Username)/sa-score-interactive`. Not needed.)
6. **Stop the session**: top right "Session" box -> power/stop icon (or Run -> Stop Session), so it stops using GPU hours.
   If you do nothing, Kaggle stops idle sessions itself after a while, but stop it to save hours.

If the first cell prints "NO GPU" you forgot step 2. If pip or the model download fails, check Internet = On.

**Latest time the result must reach me: 2026-12-13 03:00 UTC.** After that I finalize without it (the report says the
fine-tuned-model scoring was not obtained). Nothing else depends on it; do not wait past that time.
