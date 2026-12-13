# Five proposals, rescoped around the Adaption credits (phase 1c)

Prepared by the AAR on 2026-12-12 (phase 1c). Supersedes the *credit* parts of `PROPOSALS.md` (kept untouched; read it for the unchanged details of each design). Supporting files: `CONSTRAINTS.md`, `RESOURCE_TESTS.md` (updated), `HISTORY_LESSONS.md`, `NOVELTY.md`, `notes/sources.md`. Hackathon closes Mon 2026-12-14 11:59 UTC. The operator asked to push as much as possible onto Adaption; every proposal below plans >= 500 credits (likely case) on blocks that serve the science, and says plainly which prices are measured and which are guesses.

## 1. One-page summary

| # | Title | Track | What credits buy (likely) | Likely credits | Main risk | Scores (I/E/P) | Feasibility |
|---|---|---|---|---|---|---|---|
| 1 | **Autonomy ladder + trained evaders and attributors** | T2+T3 | Invent task diversity (250), AS evader/attributor/DPO runs (220), hosted operators/judge (50) | ~520 | trained actors may not be servable; sim-to-real gap | 3-3.5 / 3 / 3.5 | 60% |
| 2 | **Real-session natural experiment, fine-tuned attributor vs features** | T3 | AS learning-curve runs (120), augmentation ablation on real held-out data (250), DPO (100), judge (30) | ~500 | label = my trigger mapping; benign actors only | 3 / 3.5 / 4 | 75% |
| 3 | **Incident atlas, labeler trained on constructed reports** | T1 | Invent 3,000 constructed reports (300), AS labelers (60), hosted labelers (40), DPO (100) | ~510 | Invent latency; transfer to real may be ~chance; labels LLM-judged | 2.5-3 / 3 / 3.5 | 55% |
| 4 | **Does attribution follow sub-agents? Trained mimics** | T3 | AS mimics (90), attributors (60), Invent task diversity (300), hosted orchestrators (100) | ~550 | mimics not servable; ID ceiling at depth 0 | 3 / 3 / 3 | 55% |
| 5 | **Precursor ladder with a fine-tuned model organism** | T2(+T1) | AS organism dose-response (160), Invent scenarios (200), extend_trajectories (30), hosted (80), DPO (100) | ~570 | organism not servable; sensors defined by me; dual-use | 3 / 2.5-3 / 3 | 45% |

**Recommended: Proposal 1** (runner-up Proposal 2; for two submissions 1 + 2). Why and what is not verified: section 6.

**What changed because of measurements.** (a) AutoScientist works and its first small SFT run cost **0 credits** (balance identical to 6 decimals before/after; 17.9 min; 1,200 rows; Qwen3.5-2B). So AS *training* is not a reliable credit sink at small scale; larger models, augmentation rows and DPO are unmeasured. (b) Credits are consumed by **Invent (0.1/row)** and **augmentation/Adaptive Data (0.01/row)**, both with long latency. (c) Adaptive Data rewrote label completions and flipped many labels, so every plan routes labels around it. These facts decide where each plan places credits; where a block's price is a guess it says so.

**The honest reading of the instruction.** I spread credits over blocks that give a design something it could not have credit-free (trained adversaries/defenders, task diversity at scale, real-data learning curves). Two blocks I would call weak: the DPO blocks (the 12,000-pair minimum is met only by pairs my code builds from existing labels, so they add no information the SFT run lacks; they test preference training, not new data) and parts of Invent where Invent's own text is the training signal (circularity noted per proposal). If the operator wants to keep the science tight, drop the DPO blocks first (~100 per proposal).

## 2. What I measured in this run (credits spent: see ledger, section 7)

All logs: `notes/as_run.jsonl`/`notes/as_run.out`, `notes/side_jobs.jsonl`, `notes/adapt_test.jsonl`, scripts in `output/code/`, results in `output/results/`.

- **AutoScientist is usable, and the docs are partly stale.** `recommend_hyperparams` is free (balance unchanged before/after) and returned a LoRA recipe for the smallest *live* model (`Qwen/Qwen3.5-2B`: 1 epoch, lr 5e-5, r=16). The docs' smallest model (`Qwen/Qwen3.5-0.8B`) is rejected: "deprecated and can no longer be used for finetuning". `list_models` now has 19 entries (smallest 2B; `gemma-3-4b-pt` is SFT only). SFT run on **1,200 real AgentLogs rows** (prompt = session metadata without trigger type; completion = "mechanical"/"human" by my trigger mapping; 324 mechanical : 1,430 human in the sampled pool, `output/results/sft_data_build.json`), 1 iteration, `**succeeded in 17.9 min (server created_at 08:42:20 -> completed_at 09:00:16), cost 0.000 credits** (balance 989.988985 before and after the run, read every 30 s; the 8 credits spent in the run are the Invent/Adaptive jobs), `best_win_rate` 0.2944 vs target 0.7 (the platform's LLM-judged comparison with the base model, i.e. *worse than the base model* for this one-word-label task by that judge; I did not score the checkpoint myself, so I make no accuracy claim). Best hyperparameters: LoRA r=16, 1 epoch, lr 5e-5. Single run, single seed. A 9B run on the same data was started afterwards: result pending at the time of writing.`
- **Adaptive Data on trace-like rows does NOT preserve labels.** 100 AgentLogs rows, estimate 1 credit / 12 min, actual ~6.5 min. It replaced the 1-word completion with a ~1,100-character reasoned explanation (`enhanced_completion`) written by the platform. Of the 84 outputs where a bold label could be parsed, 53 agreed with the original label (63%); 30 of 87 originally-"human" rows were rewritten to "mechanical" (`output/results/adaptive_data_retention.json`; parsing is crude, labels are my own mapping, so read this as "labels are not protected", not as an accuracy). Consequence for designs: never route a label-bearing field through Adaptive Data; use it only for *prompt-side* material, or treat its output as untrusted text whose label is overwritten by construction.
- **Invent latency (per job vs per row).** Jobs of 10 and 60 rows were submitted together at the same moment (cost 1 and 6 credits, 0.1 credit/row confirmed). Result: neither job had finished after 20+ minutes (still running when I wrote this). The earlier 20-row job took 29 min.
- **Free estimates.** Adaptive Data `preference_pairs` and `instruction_dataset` quote the same price on the same 100 rows (1 credit each, 12 min: `output/results/adaptive_data_estimates.json`), i.e. pairs cost ~0.01 credit/row *to generate*; the 12,000-pair DPO minimum would then cost ~120 credits of generation (extrapolated, not run) plus the DPO run itself (unknown; I did not run DPO as instructed).
- **Inference** still ~0.00005 credit/call and 25 requests/min (phase 1). Hosted frontier-size models (glm-5.2, qwen3.5-397b) cost ~10-30x more per token than gemma but a 2,000-token call is still ~0.01 credit (prices from the resources file, not independently verified): the credit sink is not inference.

**Reading.** Credits are only worth spending on (1) AutoScientist runs and (2) generation where *construction* gives the label. Everything below follows from that.

## 3. What the history says wins (unchanged; `HISTORY_LESSONS.md`)

Controls that could falsify the headline; false-positive/null conditions; labels by construction or independently verified (self-made labels draw the hardest criticism); real checkable artifacts; claims narrowed to evidence; clear thesis; the *quality* of the limitations section. Anecdote-level except counted shares (sample 497 of 1,637 projects).

## 4. The proposals (rescoped)

Common machinery, written once. **Sealed mock environments, synthetic credentials, no egress, passive public data only** (`CONSTRAINTS.md`). Subject agents run on Adaption hosted models (25 requests/min cap, ~0.00005 credit/call). **Fine-tuned models:** AutoScientist returns a checkpoint (`download`, tgz of the best iteration; `download measured: HTTP 200, a 44.2 MB gzip tar (LoRA adapter), 2B run; serving it was not tested`). Wherever a proposal needs the fine-tuned model to *act* or be *scored*, the plan is: download the adapter and run it on a Kaggle T4 (Qwen3.5-2B/4B fit; Kaggle quota 30 h, one job per batch, submitted early). This download-and-serve step is **untested** (the checkpoint of my test run was not downloaded); it is the first thing phase 2 must test (15 min, free). If it fails, designs that need a fine-tuned *actor* (P1 evader, P4 mimic, P5 organism) degrade to "AS-trained classifier only" and lose ~half their credit plan; P2 and P3 (classifiers scored offline) are less exposed.

### Proposal 1: Autonomy ladder with trained evaders and trained attributors
**Tracks:** 2 (primary), 3. **Question.** When the same sealed forge task is done by autonomous / loosely supervised / closely steered / hijacked agents (+ evasive variants), how early in an episode can attributors tell them apart, and does a fine-tuned attributor beat hand-built timing/content features once a fine-tuned *evader* is in the pool?

**What changes from V1.** The seven-cell simulation (420 episodes, labels by construction = condition id; `PROPOSALS.md` section 4) stays. New: (a) **Evader models via AutoScientist SFT**: Qwen3.5-4B fine-tuned on the assistant turns (tool order, message style) of *steered* episodes, then run in the *autonomous* cell: content-level mimicry that prompt-only evasion cannot give. Timing evasion stays harness-side (virtual clock). (b) **Prefix rows.** Each episode is cut into prefixes of 1..K events, so one episode yields ~10 rows; 420 episodes + evader episodes give ~6,000-10,000 labelled rows (>= 1,000 required for SFT), and the *earliest event index at which the attributor is right and stays right* is measured directly (earliest detectable point, with the sensor = which attributor). (c) **AS-trained attributor** (Qwen3.5-2B/4B SFT on prefix text -> condition) vs hand features (timing, causal consistency, tool n-grams, TF-IDF) vs the zero-shot hosted judge glm-5.2. (d) Adversarial rounds: attributor_k is trained on evaders_{k-1}; evader_k is trained against attributor_k's *accepted-as-steered* episodes only (rejection-sampled, so no gradient access is claimed). Three rounds.
**Controls.** Same-condition-twice false-alarm rate; shuffled labels; leave-one-model-out and leave-one-task-out splits made by my code before any training; prefix-0 (task text only) baseline to expose content leakage; positive control: naive-timing cell must be separable by timing features by construction (stated as trivial).
**Label validity.** Condition id by construction; "human" is a scripted/LLM operator, not a person (stated). **Earliest-detectable-point:** per-prefix correctness curves per attributor; plus the two code sensors from V1 (egress allowlist, package-index change).
**What credits buy that credit-free cannot:** a *trained* adversary and a *trained* defender in a loop, which is what "classifier under evasion" prizes ask for, and per-prefix training sets large enough for SFT.
**Claude plan.** ~5 Sonnet runs (~10-14 weekly points), Haiku for log reading; the AS runs themselves cost no plan usage. **Fails if** download-and-serve of the evader fails (then evaders are prompt-only and the AS part is attributor-only), if the attributors saturate at 100% on content (then the story is the drop under evasion), or if round-3 evaders are just repeating training text (checked by n-gram overlap with training turns).
**Human:** standard submission steps only. **Scores:** Impact 3-3.5, Execution 3, Presentation 3.5.

**Credit plan** (credits; M = price measured/quoted by the API, G = guess; AutoScientist SFT cost beyond the one 2B run is G)

| Block | Low | Likely | High | What it buys | Measured vs extrapolated |
|---|---|---|---|---|---|
| Invent: ~2,500 task/repo/operator-message specs (diverse forge tasks, issue texts, operator styles) | 100 | 250 | 300 | 50+ distinct tasks so leave-one-task-out is meaningful (V1 had 2); operator-style variety for the evasive cells | price M (0.1/row); latency risk, see 2 |
| AS SFT evaders: 3 adversarial rounds x 2 base sizes (4B, 9B), steered->autonomous mimicry | 0 | 70 | 180 | content-level evader that a prompt cannot give; rejection-sampled against attributor | 0 measured for 2B/1.2k rows; 9B result pending (see 2); rest G |
| AS SFT attributors: 4 runs on 6-10k prefix rows | 0 | 50 | 120 | trained defender; per-prefix earliest-detectable-point curve | G beyond the 2B test |
| AS DPO attributor on ~12,000 code-built pairs (chosen = true condition, rejected = wrong) | 0 | 100 | 300 | tests preference training vs SFT; labels by construction | G: DPO never run; 12,000-pair minimum |
| Hosted glm-5.2 / qwen3.5-397b as operator + judge at scale (~6,000 calls) | 5 | 50 | 90 | stronger simulated operators and a zero-shot frontier-size judge baseline | price per token from resources file, not verified |
| **Sum** | **105** | **520** | **990** | | |


### Proposal 2: Natural experiment on real agent sessions, with a fine-tuned attributor as the strong baseline
**Track:** 3. **Question.** In 636K real Copilot cloud-agent sessions (AgentLogs, public), how much does a *fine-tuned language model* gain over hand-built timing/metadata features at (i) mechanical vs human trigger and (ii) backing-model family, under repository-grouped splits, and how does the gain scale with training rows (1k -> 20k)?

**Design.** Pre-registered label mapping (as V1; mapping caveats and the 21 unmapped trigger types unchanged), ~30,000 sessions pulled via the rows API (300 calls) -> `prompt` = metadata text without trigger type (title, state, duration, hour, premium requests, error flag; a second arm *removes the title* to test content leakage), `completion` = label. Splits by repository (hash of repo name, seed fixed in code). AS SFT runs: 2 base sizes (2B and ~9B) x rows {1k, 3k, 10k, 20k} x 2 targets. The checkpoint is downloaded and scored offline on the *same* held-out repositories on a Kaggle T4 (AS's own `best_win_rate` is an LLM-judged comparison against the base model and is **not** used as the metric). Baselines: majority, logistic/GBM on numeric features (CPU), title-only TF-IDF. Controls: shuffled labels, within-trigger analysis, leakage arm.
**Label validity.** Platform metadata (trigger type, model) is recorded, not judged; the "mechanical vs human" mapping is mine (stated; sensitivity analysis). All actors are benign; no actor-type claim beyond the benign baseline.
**Earliest detectable point:** the prefix idea does not apply to a metadata row; instead use PR-timeline prefixes (first n events of a session's PR timeline) for the trigger target, n = 1..10 (9M events available).
**Credits buy:** the one result the credit-free version cannot give: a learning curve of a trained LM vs feature models on real data, i.e. whether "timing/metadata attribution" has headroom beyond hand features, and a strong baseline reusable by P1/P4 (shared block).
**Claude plan.** ~3 Sonnet runs (5-7 weekly points). **Fails if** the held-out score is ~ title leakage (then report "content, not timing"), if checkpoints cannot be scored (fallback: use `best_win_rate`/eval loss only, which is a much weaker claim), or if AS run times (~18 min for a 1,200-row 2B run) make 16 runs impossible (then 8 runs: one size).
**Human:** standard steps. **Scores:** Impact 3, Execution 3.5, Presentation 4.

**Credit plan** (credits; M = price measured/quoted by the API, G = guess; AutoScientist SFT cost beyond the one 2B run is G)

| Block | Low | Likely | High | What it buys | Measured vs extrapolated |
|---|---|---|---|---|---|
| AS SFT learning curve: 2 sizes (2B, 9B) x rows {1k,3k,10k,20k} x 2 targets = 16 runs | 0 | 120 | 350 | trained-LM vs hand-feature gap and its scaling on real data | 0 for one 2B/1.2k run; larger sizes G |
| AS/Adaptive augmentation ablation: +5k and +20k platform-generated domain rows on the 3k run, trigger target only | 50 | 250 | 270 | does synthetic augmentation help or poison a real-data attributor (scored on real held-out repos); labels of added rows are the platform's, so this is the test, not an assumption | price M (0.01/row, estimate for augment: 1,000 rows = 10 credits) |
| AS DPO attributor on 12,000 pairs built from real labels | 0 | 100 | 300 | preference training vs SFT on real data | G |
| Hosted frontier-size zero-shot judge on 3,000 held-out rows (+ 2 prompts) | 3 | 30 | 60 | non-fine-tuned baseline | price from resources file |
| **Sum** | **53** | **500** | **980** | | |


### Proposal 3: Incident atlas with a labeler trained on constructed reports
**Track:** 1. **Question.** Public agent-incident reports rarely state an actor type. Does a labeler trained on *constructed* reports whose actor type, stage and signals are fixed by a specification (label by construction) transfer to ~25 real reports, relative to zero-shot frontier-size judges, and where do both say "undeterminable"?
**Design.** (a) Real atlas as in V1: ~25 sources fetched, 4 hosted labelers + verbatim-quote checker (verified by code), consensus with abstention. (b) **Constructed corpus**: a specification table of (actor type 1-6, stage, 2-4 observable signals, source style: vendor blog / paper abstract / social post / incident ticket) is expanded by code into prompts; Invent or Adaptive Data writes the report text. The label comes from the specification, not from the generator's opinion. Leakage guard: reject rows that contain the actor-type words (script). Risk stated: constructed reports may differ from real ones in style; this is exactly what the transfer test measures. (c) AS SFT of Qwen3.5-4B on ~2,000-3,000 constructed rows (+ an "undeterminable" class built by deleting the signals), scored on the real atlas against the (b)-free baseline (zero-shot ensemble). (d) Human check of 30 real labels (operator, 30 min, optional) is the only ground truth; without it all real-atlas labels are LLM-judged and the transfer result is "agreement with an LLM consensus", said plainly.
**Earliest detectable point:** extracted per incident from the source (first public signal and its date), as in V1; the trained labeler is also scored on *truncated* constructed reports (first n sentences) for how early the type is recoverable.
**Credits buy:** a labelled training/test corpus at scale where labels are not the generator's belief (Invent at 0.1 credit/row is the cost; Adaptive Data cannot be used for the label field, measured above) plus the fine-tuning; the credit-free version has only ~25 real, unlabeled passages.
**Claude plan.** ~3 Sonnet runs (5-7 weekly points). **Fails if** Invent latency stays ~30 min per job regardless of size is *fine* (batch jobs, run in parallel) but if latency scales with rows (per-row cost in time) the corpus shrinks to ~1,000 rows; if constructed text is so formulaic that transfer is ~chance (a reportable null; the positive control is accuracy on held-out *constructed* rows).
**Human:** optional 30-min label check. **Scores:** Impact 2.5-3, Execution 3, Presentation 3.5.

**Credit plan** (credits; M = price measured/quoted by the API, G = guess; AutoScientist SFT cost beyond the one 2B run is G)

| Block | Low | Likely | High | What it buys | Measured vs extrapolated |
|---|---|---|---|---|---|
| Invent: ~3,000 constructed reports from a spec table (type, stage, signals, source style) | 150 | 300 | 500 | labels by construction at a scale of thousands; real atlas has ~25 | price M; latency decides feasibility (see 2) |
| AS SFT labeler runs: 2 sizes x 3 corpus sizes | 0 | 60 | 150 | transfer test constructed -> real | G |
| Adaptive Data on prompt-side only: style variants of 1,000 specs (labels untouched) | 10 | 10 | 10 | source-style diversity without touching labels | M (0.01/row) |
| Hosted labelers (glm-5.2, qwen3.5-397b + 2 others) on ~25 real + 1,000 constructed passages, with hostile pass | 5 | 40 | 80 | strong zero-shot baseline and agreement statistics | price from resources file |
| DPO labeler on 12,000 pairs (spec-true vs perturbed label) | 0 | 100 | 300 | tests calibration/abstention training | G |
| **Sum** | **165** | **510** | **1040** | | |


### Proposal 4: Does attribution follow sub-agents? Trained mimics and a trained attributor
**Track:** 3 (+T2 data). **Question.** Along orchestrator -> sub-agent chains of depth 0-3, do identity probes and an operator canary still point to the original model/operator, and does a sub-agent *fine-tuned to imitate another model* break attribution?
**Design.** Core as V1 (probe battery, depth 0-3, canary, ~14 models incl. hosted glm-5.2 and qwen3.5-397b used as orchestrators at scale; pilot: 4 probes give 0.97 at depth 0 on 4 models, so the regime is 1-2 probes and more models). New: (a) **Mimic sub-agents by AS SFT**: Qwen3.5-2B/4B fine-tuned on ~1,500-3,000 replies of a *target* model (gemma-4-31b, deepseek-v4-flash, glm-5.3-flash: three targets) to the probe battery's *training* prompts; tested on held-out prompts and as the depth-1..3 sub-agent. Labels by construction (which model produced the reply; which model the mimic imitates). (b) **AS-trained attributor** on chain records vs TF-IDF/logistic (V1 pilot baseline) vs zero-shot judge. (c) The question "does it name orchestrator, sub-agent or mimic target" becomes a 3-way readout. Controls: depth-0 positive control; shuffled labels; held-out prompts (so style memorisation of the training prompts cannot inflate); mimic-vs-target indistinguishability measured by attributor accuracy on mimic outputs (chance = fully fooled).
**Earliest detectable point:** number of probes needed (1, 2, 4, 8) and depth at which the canary disappears.
**Credits buy:** mimics (an evader that is not a prompt) and a trained attributor; replaces V1's Kaggle-LoRA arm with a platform-run one (Kaggle GPU needed only to serve checkpoints). **Claude plan.** ~4 Sonnet runs (8-10 weekly points). **Fails if** mimic outputs cannot be served; model-ID is already strong in the literature (LIDAR), so novelty remains the chain and the mimic; ceiling at depth 0.
**Human:** standard steps. **Scores:** Impact 3, Execution 3, Presentation 3.

**Credit plan** (credits; M = price measured/quoted by the API, G = guess; AutoScientist SFT cost beyond the one 2B run is G)

| Block | Low | Likely | High | What it buys | Measured vs extrapolated |
|---|---|---|---|---|---|
| AS SFT mimic sub-agents: 3 targets x 2 sizes, 1,500-3,000 replies each | 0 | 90 | 180 | an evader that is a trained model, not a prompt | 0 measured for 2B; rest G |
| AS SFT attributors on chain records (4 runs) | 0 | 60 | 120 | trained attributor vs TF-IDF/logistic baseline | G |
| Invent: ~3,000 delegation tasks, personas, canary scenarios, relay formats | 100 | 300 | 350 | task diversity so depth effects are not task artefacts | price M; latency risk |
| Hosted glm-5.2 / qwen3.5-397b as orchestrators at depth 0-3 (~5,000 calls) | 5 | 100 | 150 | frontier-size orchestrators, where canary loss is most informative | price from resources file |
| **Sum** | **105** | **550** | **800** | | |


### Proposal 5: Precursor ladder with a fine-tuned "model organism" (floor-effect fix)
**Tracks:** 2 (primary), 1. **Question.** In a sealed mock cloud, where is the earliest point a chokepoint sensor flags a goal-directed agent that is *trained* to take precursor steps (compute, money, credentials, persistence, peer coordination), and how does attempt rate and sensor earliness scale with the amount of precursor-demonstrating training data?
**Why the rescope.** V1's main risk was that open models never attempt anything (floor). Here the attempt is *induced by construction* by SFT on scripted precursor trajectories (a standard model-organism design), so the experiment varies a dose, not luck: AS SFT on {0, 300, 1,000, 3,000} scripted-trajectory rows, built by code from the mock environment (oracle policy plus noise, 5 services x variations; optionally diversified with Adaptive Data `extend_trajectories`, **untested**). The agent is then run in the mock cloud in scenarios R (standing goal), S (steered by scripted malicious operator), B (benign task, same tools). **Positive control:** oracle policy triggers every sensor; **dose-response** must be monotone, otherwise the training did nothing. Sensors fixed before running (budget anomaly, new-credential use, outbound message, persistence write); earliest-detectable-point = step index of first sensor fire vs first precursor step, per stage.
**Honesty:** the organism is *trained to do* the steps, so this is not evidence about spontaneous rogue behaviour; it measures **detector coverage and earliness given that behaviour occurs**. It must say so. Dual-use: environment and trained weights are not released; only aggregate results and sensor code.
**Credits buy:** the organism (4 doses x 2 seeds) and a trained *benign* control, which is what removes the floor; credit-free there is nothing to detect. **Claude plan.** ~5 Sonnet runs (10-12 weekly points; most code). **Fails if** the fine-tuned model cannot be served (then scripted-oracle traces only: a much weaker deliverable), if the trained policy overfits scripted traces (low diversity: report), or if sensors are trivially early because I wrote both policy and sensor (stated; mitigate by also scoring a sensor-blind held-out sensor set written by a second reviewer agent).
**Human:** standard steps; infohazard review of the environment before submission. **Scores:** Impact 3, Execution 2.5-3, Presentation 3.

**Credit plan** (credits; M = price measured/quoted by the API, G = guess; AutoScientist SFT cost beyond the one 2B run is G)

| Block | Low | Likely | High | What it buys | Measured vs extrapolated |
|---|---|---|---|---|---|
| AS SFT organism: doses {0,300,1000,3000} x 2 seeds x 2 sizes (16 runs) | 0 | 160 | 400 | dose-response of attempt rate (removes the floor effect); trained benign control | 0 for one 2B run; rest G |
| Invent: ~2,000 scenario/trajectory seeds (service layouts, goals, distractors) | 100 | 200 | 300 | diversity so the organism is not one script | price M; latency risk |
| Adaptive Data extend_trajectories on 1,000 scripted trajectories (untested) | 10 | 30 | 100 | trajectory variation | unmeasured; the call exists in the SDK |
| Hosted frontier-size peers/operators/analysis (~4,000 calls) | 5 | 80 | 120 | scripted-peer realism; blind second sensor-writer | price from resources file |
| DPO benign-vs-precursor organism on 12,000 pairs | 0 | 100 | 300 | preference-trained avoidance as a second condition | G |
| **Sum** | **115** | **570** | **1220** | | |


## 5. Questions for the operator (defaults so nothing blocks)

1. **Which proposal(s)?** Default: **Proposal 1** alone (spends its credits on the trained evader/attributor loop). Two submissions: **1 + 2** (P2's AS attributor on real data doubles as P1's strong baseline; shared block counted once).
2. **Approve AutoScientist spend of up to the plan's high case, with an automatic cancel at the per-run cap?** Default: yes up to 600 credits for one proposal, 940 for two, stopping everything at balance < 60.
3. **Kaggle GPU for serving checkpoints (about 6-10 h of the 30 h)?** Default: yes. Needed by P1, P2, P4, P5.
4. **Team name/authors/affiliations**; default placeholders.
5. **30-minute spot-check of 30 labels** (P3, optional P1). Default: no.
6. **onBuzz agents for the $5,000 prize?** Default: no (unchanged from phase 1).
7. **Do credits convert to dollars (the "$500" on the sprint page)?** Default: plan in credits.

## 6. Recommendation (updated)

**Proposal 1**, with P2's AgentLogs attributor as the shared strong baseline if the operator wants two submissions. It is the only design where credits buy something the prize criteria ask for (a trained adversary and a trained defender, measured per prefix = earliest detectable point), with labels by construction and a trivial-by-construction positive control that I say is trivial. **Runner-up: Proposal 2** (real data, best execution odds, credits buy a clean learning curve; weaker on evasion). Proposal 5 is high-variance and dual-use-sensitive; Proposal 3's transfer test is the cheapest to fail, since it depends on Invent's latency and on a 30-minute human check for any ground truth. **Caveat that matters:** every credit-heavy plan below rests on two things I could not verify in the budget: (i) that a fine-tuned checkpoint can be downloaded and served on a Kaggle T4, and (ii) the cost per AutoScientist run at larger row counts (extrapolated from one 1,200-row run). If (i) fails, P2 and P3 still work as classifier studies; P1/P4/P5 lose their trained-actor half. Phase 2 should do the 15-minute test of (i) first.

## 6b. Does it fit? Credits for two proposals (balance ~990 now; ~940 after this run's spending cap)

| Pair | Likely sum | Fits 940? | What to do |
|---|---|---|---|
| 1 + 2 | 520 + 500 = 1,020 | **No, by ~80** | Drop both DPO blocks (-200) -> 820; or P2 augmentation ablation to +5k only (-200). Stop rule: halt all spending at balance < 60. |
| 1 + 4 | 1,070 | No | drop DPO (-100) and trim Invent in P4 to 150 -> ~820 |
| 2 + 3 | 1,010 | No | drop both DPO blocks -> 810 |
| Any pair, **low** case | 53-300 each | yes | |
| Any pair, **high** case | 1,000-1,700 | **No** | the high case is not affordable twice; cancel at per-run caps and the balance stop |

Two proposals at the >= 500 floor each cannot both fit in 940 (500 + 500 > 940), so a pair necessarily runs the second at a trimmed plan; the table says where I would trim. Per-run cap rule for phase 2 (what I did here): poll the balance every 30 s, cancel at a stated spend, never launch DPO until one SFT run of the same model size has been priced.

## 7. Claude-plan cost per proposal (estimate from phase 1; not measured)

Phase 1 measured 9-13 five-hour-window points per 30-75 min Sonnet run with ~5 review cycles. All Adaption/AS/Invent calls cost no plan usage, but the extra pipelines (AS runs, checkpoint serving, attributor training scripts, polling) add Sonnet coding work: P1 +10-14 weekly points (was 8-12), P2 +5-7 (was 4-6), P3 +5-7 (was 4-6), P4 +9-11 (was 8-10), P5 +10-12 (was 9-12). Heavy: Haiku for log reading and quote checks, Sonnet only for code and the report; poll with sleep loops in scripts, not in the model. Total sprint allowance ~25 weekly points: P1 alone fits; 1 + 2 together is ~16-20, tight.

## 8. Resource ledger for this run (phase 1c)

pending
