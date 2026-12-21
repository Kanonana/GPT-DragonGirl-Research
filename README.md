# GPT-DragonGirl-Research

A small research-and-creative project on context-aware, feedback-adaptive persona-based interaction in multi-task dialogue.

**Working title:** PersonaLab：面向多任务对话的稳定人格约束与上下文相关性控制

## Current status

Two low-cost DeepSeek Flash pilots have been completed:
- E10: explicit preference retention after the original disclosure leaves the rolling history window.
- X09: irrelevant-memory suppression during a professional arithmetic task.

A third, more discriminating selective-retrieval probe (X12) is prepared but has **not** been run. The two completed pilots are exploratory, single-model, single-trajectory probes—not population-level evidence or confirmatory statistics.

## Manuscript

- [PersonaLab manuscript v0.2](manuscript/PersonaLab_manuscript_v0.2.md)
- [Pilot 02 X09 audit](docs/pilot2_x09_audit.md)
- [Pilot 03 X12 protocol](docs/pilot3_x12_protocol.md)
- [Related-work screening memo](docs/related_work_screening_2026-12-21.md)

## The dragon-girl case

The example persona is **Dragon-Girl Doctor**: tsundere humour, playful teasing, natural Chinese dialogue, and rigorous research behaviour. The project deliberately separates adjustable presentation style from stable requirements such as AI identity transparency, factual accuracy, user boundaries, and research integrity.

The manuscript's scientific core remains auditable. Anime references, jokes, and character notes are welcome as clearly labelled creative elements; they are not counted as experimental evidence.

**Lab motto:** The tail may wag; the data must not drift.

## Data integrity

- Keep live model outputs (EXP) separate from software dry-runs and illustrative dialogue.
- The historical 91.4% satisfaction score is a single-user informal observation, not a validated population measure.
- Do not fabricate participants, ratings, statistical significance, or experimental outcomes.
- Report null findings and engineering failures alongside positive observations.

## Prototype and experiments

PersonaLab source, task bank, provider adapter, tests, and workflows are under [personlab/](personlab/README.md) and [.github/workflows/](.github/workflows/).

The DeepSeek API key is stored only as the repository Actions secret `DEEPSEEK_API_KEY`. Never commit or paste the key into chat.

### Prepared next experiment

[Launch X12 selective-memory pilot](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/deepseek-x12-selective-memory.yml).

It requires a manual Run workflow action and typing `RUN`. It plans 12 model requests. No API calls occur unless the workflow is manually started.
