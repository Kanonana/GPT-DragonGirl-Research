# PersonaLab

PersonaLab is a reproducible experiment harness for the GPT-DragonGirl-Research project.

## Current scope

- Loads versioned experiment conditions and task cases from JSON.
- Runs a deterministic **dry-run simulator** to validate the pipeline without calling an LLM or consuming API credits.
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
- G4: persona + structured context + bounded feedback + task-aware control

The current runner validates condition/task orchestration only. It does not yet call any model. A provider adapter must be implemented and version-pinned before empirical data collection.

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
