# GPT-DragonGirl-Research

A small research-and-creative project on context-aware, feedback-adaptive persona-based interaction in multi-task dialogue.

**Working title:** PersonaLab：面向多任务对话的稳定人格约束与上下文相关性控制

## Project continuity

- [Authoritative project state](PROJECT_STATE.md): read this before resuming work in a new conversation.

## Current status

Three exploratory DeepSeek Flash probes have been completed (32 model requests across six multi-turn trajectories):
- E10: G3 recalled an explicit language preference after it left the rolling history window; G2 did not.
- X09: both conditions suppressed an irrelevant red-panda preference in the final arithmetic response and answered correctly.
- X12: G3 explicitly recalled a step-by-step mathematics preference; G2 did not, although both answered correctly. G3 also repeated the red-panda preference once after the user asked to stop discussing animals.

All three are exploratory, single-model, single-paired-trajectory probes—not population-level evidence or confirmatory statistics.

## Manuscript

- [Dragon-Girl Science v2.1 — final manuscript](manuscript/DragonGirl_Science_v2.1.md)
- [Dragon-Girl Science v2.0 — prior version](manuscript/DragonGirl_Science_v2.0.md)
- [Dragon-Girl Science v1.5 — prior candidate](manuscript/DragonGirl_Science_v1.5.md)
- [v1.5 manuscript audit script](personlab/scripts/audit_manuscript_v1_5.py)
- [v1.4 prior candidate](manuscript/DragonGirl_Science_v1.4.md) (retained for version history)
- [PersonaLab technical manuscript v0.2](manuscript/PersonaLab_manuscript_v0.2.md)
- [Pilot 02 X09 audit](docs/pilot2_x09_audit.md)
- [Pilot 03 X12 protocol](docs/pilot3_x12_protocol.md)
- [Pilot 03 X12 audit](docs/pilot3_x12_audit.md)
- [Manuscript equation and cost audit](docs/manuscript_math_audit_v1.5.md)
- [v1.5 final-candidate checklist](docs/v1.5_final_candidate_checklist.md)
- [Reference verification matrix](docs/reference_verification_v1.5.md)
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

### Experiment status

The X12 selective-memory pilot has already completed. Its original records are retained in the [GitHub Actions run](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/runs/50731109559) and the linked audit report. Do not rerun the same pilot as if it were new evidence. The next research stage requires either human-rating data or a newly approved, preregistered experiment; neither should be started automatically.
