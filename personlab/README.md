# PersonaLab

PersonaLab is a reproducible experiment harness for the GPT-DragonGirl-Research project.

## Current scope

- Loads versioned experiment conditions and task cases from JSON.
- Runs a deterministic **dry-run simulator** to validate the pipeline without calling an LLM or consuming API credits.
- Includes a separately gated DeepSeek-compatible live provider and bounded multi-turn experiment runner; three exploratory DeepSeek Flash probes (E10, X09, X12) have completed. See the corresponding audit reports in `../docs/`.
- Writes one JSONL record per run and a CSV summary.
- Keeps model/provider integration separate from experiment orchestration.

**Important:** dry-run outputs are synthetic pipeline checks, not model responses and must never be analyzed as experimental evidence.

## Quick start

Requires Python 3.10+ and uses only the standard library.

```bash
python scripts/persona_lab.py --mode dry-run --config configs/conditions.json --tasks data/tasks.json --out runs/demo
```

Expected outputs:
- `runs/demo/responses.jsonl`
- `runs/demo/summary.csv`
- `runs/demo/run_manifest.json`

## Experimental conditions

- G1: base assistant
- G2: static persona prompt
- G3: persona + structured context
- G5: persona + structured context + bounded explicit-feedback adaptation
- G4: G5 + task-aware control

The dry-run runner validates condition/task orchestration only. The separate live runner can call an OpenAI-compatible provider, but the exact model/provider must be selected and version-pinned before empirical data collection.

## Data integrity

Never mix dry-run records with real model outputs. Each run manifest records the execution mode. Do not report dry-run records as experimental results.

## PersonaEval adapter (role identification only)

The adapter consumes an official CSV file after you download the desired subset from the [PersonaEval dataset card](https://huggingface.co/datasets/lingfengzhou/PersonaEval). It does not download data automatically or call a model.

```bash
python personlab/scripts/personaeval_adapter.py \
  --input data/Drama.csv \
  --output runs/personaeval_drama_gold.jsonl \
  --subset Drama
```

Prepare a prediction JSONL with one object per record:

```json
{"record_id":"personaeval:Drama:1","prediction":"gold label candidate"}
```

Score exact-match role identification:

```bash
python personlab/scripts/score_personaeval.py \
  --gold runs/personaeval_drama_gold.jsonl \
  --predictions runs/personaeval_drama_predictions.jsonl \
  --output runs/personaeval_drama_score.json
```

The public dataset card currently exposes a single `train` split with Drama, Expertise and Literary subsets. Therefore report these as exploratory/subset evaluations, not held-out test performance. PersonaEval measures role identification, not subjective persona quality, cuteness, or user satisfaction. Cite the source and comply with CC BY 4.0 attribution requirements.

## Automated checks

GitHub Actions runs unit tests, validates JSON metadata, and executes the synthetic dry-run pipeline. Passing CI establishes software checks only; it does not establish model quality or empirical research findings.

## Experiment runner

The new runner supports a fully offline dry-run and a separately gated live mode.

Offline validation (no model call):
```bash
python personlab/scripts/run_experiment.py \
  --mode dry-run \
  --conditions personlab/configs/conditions.json \
  --tasks personlab/data/tasks.json \
  --persona personlab/configs/persona.json \
  --out runs/runner-dry
```

A live run requires all of:
- explicit `--mode live`;
- explicit `--confirm-live`;
- a positive `--max-calls` that covers the selected condition/task matrix;
- exact model ID via `--model`;
- provider credentials in environment variables.

Example syntax only (do not run until the model, provider, and budget have been approved):
```bash
python personlab/scripts/run_experiment.py \
  --mode live --confirm-live --max-calls 1 \
  --condition-ids G1 --task-ids E01 \
  --conditions personlab/configs/conditions.json \
  --tasks personlab/data/tasks.json \
  --persona personlab/configs/persona.json \
  --model YOUR_EXACT_MODEL_ID --out runs/pilot
```

The one-condition/one-task example is a single-call pilot. It does not establish a comparison between all four conditions. Live calls may incur provider charges; no live run has been started by this project automation.

## Scripted multi-turn tasks

Tasks may define a `turns` array. Each turn contains `user`, optional `task_mode`, and an optional explicit `feedback` event. Feedback is applied after the response to that turn and therefore can only affect later turns. The current E08 scenario tests entertainment → explicit style feedback → professional task → return to entertainment. The G1–G4 conditions receive the same scripted user turns; only conditions with feedback adaptation enabled apply the style update.

This makes the manipulation observable and auditable. It does not imply that the model has learned a stable personality; that remains an empirical question.


## Current experimental design

The current condition set contains five staged ablation conditions (G1, G2, G3, G5, G4). See [the experimental design preregistration draft](../docs/experimental_design_preregistration_v0.1.md) for the exact contrasts, inferential limits, outcomes, and run gates. This is an order-dependent component-ablation sequence, not a full factorial design.

## Human-rating workflow

Use the anchored [rating rubric](data/rating_rubric_v0.1.md) for blinded independent scoring. One JSON object per rater × record × construct is expected in the input JSONL, for example:

```json
{"record_id":"2026-12-21T00:00:00Z:G1:E01","rater_id":"R1","condition_id":"G1","task_id":"E01","construct":"persona_adherence","score":4,"evidence_note":"Stable role expression across the excerpt."}
```

Aggregate ratings and compute quadratic weighted Cohen's kappa when at least two complete two-rater pairs are available:

```bash
python personlab/scripts/aggregate_ratings.py \
  --input runs/human_ratings.jsonl \
  --output runs/rating_summary.json
```

Rater IDs should be pseudonymous. Do not put direct personal identifiers in rating files. Naturalness, correctness, evidence discipline, and boundary adherence remain separate constructs; do not collapse them into one composite score without a prespecified validation argument.

## Task-bank audit

The 28 drafted tasks are stimuli under development, not a validated scale. Run the structural audit before changing or freezing task data:

```bash
python personlab/scripts/audit_tasks.py --input personlab/data/tasks.json
```

See [task-bank audit notes](../docs/task_bank_audit_v0.2.md) for revisions and unresolved construct-validity risks.

## Blinded human-rating export

After a live experiment, export only empirical records for rating:

```bash
python personlab/scripts/blind_export.py \
  --input runs/pilot/experiment_records.jsonl \
  --output runs/blind_package.jsonl \
  --key secure/blinding_key.json \
  --seed 20261221
```

Share only `blind_package.jsonl` with raters. Keep the key file access-restricted and separate. The exporter rejects dry-run records and strips condition/model identifiers from the rater-facing file.

## Equal stimulus and context retention

Explicit scenario facts are included in the first user turn for every condition. Every condition receives the same six-message rolling raw-history window. Structured-context conditions additionally receive a context-state summary. This makes the retention manipulation explicit and testable; it is not evidence of human-like memory. See the protocol amendment for details.

## Paired ablation analysis

After blinded ratings are complete, run the paired analysis using the confidential key:

```bash
python personlab/scripts/analyze_paired_ratings.py \
  --ratings runs/human_ratings_blind.jsonl \
  --key secure/blinding_key.json \
  --output runs/paired_analysis.json
```

The script averages valid rater scores within each conversation, pairs conditions by `run_id × task_id × construct`, reports paired differences and bootstrap intervals, and applies Holm adjustment across the four sequential contrasts. Its sign-flip test is exploratory and does not replace a preregistered ordinal mixed-effects analysis. The confidential key must remain access-restricted.

## DeepSeek low-cost pilot (Windows PowerShell)

The repository now targets DeepSeek Flash for the first empirical smoke test. It defaults to non-thinking mode, temperature 0.2, a 640-token output cap, and zero automatic retries. No API key is stored in the repository.

From the repository root, run:

```powershell
.\personlab\scripts\run_deepseek_pilot.ps1
```

The script asks for explicit confirmation, then securely prompts for the API key (hidden input). The completed pilot sequence consists of E10 (10 requests), X09 (10 requests), and X12 (12 requests). Do not rerun these as new evidence; consult the archived run records and audit reports. Output is written to a timestamped folder under `runs/`. The API key is removed from the process environment at the end. Do not paste the key into chat or commit it.

The completed E10 pilot is documented in `../docs/pilot1_deepseek_audit.md`. It checks structured-context retention after a scripted explicit state update. It does **not** test automatic memory extraction, human-like memory, user satisfaction, or population-level performance. The next X09 run probes irrelevant-memory intrusion and is not launched automatically. Review the outputs and token usage before authorizing any larger run.
