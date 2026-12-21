# GPT-DragonGirl-Research

Applied AI / human-computer interaction research on context-aware, feedback-adaptive persona-based interaction in multi-task scenarios.

**Working title:** 面向多任务场景的上下文感知与反馈自适应拟人格人机交互研究  
**English:** Context-Aware and Feedback-Adaptive Persona-Based Human–AI Interaction in Multi-Task Scenarios

## Research status

The repository currently contains a preliminary research plan, literature screening matrix, and draft experimental protocol. No controlled experiment has been run and no efficacy claim is made.

## Core research question

How can a persona-conditioned conversational system balance multi-turn persona consistency, task reliability across entertainment and professional scenarios, and user-perceived interaction quality?

## Documents

- `docs/research_plan.md`
- `docs/literature_matrix.md`
- `docs/experimental_protocol.md`

## Data integrity

The previously reported 91.4% satisfaction score is an informal, single-user historical observation. It is not a validated scale, population estimate, or controlled experimental result. It must remain separate from future experiments.

Do not fabricate participants, ratings, dialogue logs, statistical significance, or experimental outcomes.

## Contributions

Any claimed contribution must be supported by an implemented method and comparative evidence. The dragon-girl persona is the case study and interaction design, not by itself a scientific contribution.

## Experiment prototype

PersonaLab prototype files are in [`personlab/`](personlab/README.md). The implementation includes an opt-in OpenAI-compatible live provider and a bounded experiment runner, but no live model experiment has been executed. Dry-run is synthetic software validation only. Live calls require explicit flags, credentials, a fixed model ID, and a call budget.

## Evaluation data strategy

See [Public Data and Human-Evaluation Strategy v0.2](docs/public_data_and_human_evaluation_strategy_v0.2.md) for benchmark selection, license screening, and the separation of BENCH / EXP / CASE evidence.

## Manuscript development

- [Related-work screening memo](docs/related_work_screening_2026-12-21.md)
- [Protocol manuscript draft v0.1](manuscript/manuscript_protocol_draft_v0.1.md)
- [Experimental design protocol](docs/experimental_design_preregistration_v0.1.md)
- [Task-bank audit](docs/task_bank_audit_v0.2.md)

The manuscript is currently a system-design and evaluation-protocol draft, not a submission-ready empirical paper. Real model experiments and independent ratings are still required before results, efficacy claims, and final conclusions can be written.


## Latest empirical update

- [Pilot 02 X09 audit](docs/pilot2_x09_audit.md)
- [Revised manuscript draft](manuscript/manuscript_protocol_draft_v0.1.md)

The manuscript is organized around the research problem, system architecture, both observed pilot results, and their interpretation. Methodological boundaries are stated where they affect interpretation rather than repeated as defensive disclaimers.
