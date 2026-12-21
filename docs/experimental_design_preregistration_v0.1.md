# PersonaLab experimental design preregistration (draft v0.1)

Status: **protocol draft; not frozen; no empirical model calls have been made.**

## Research question

Can a system combining a stable persona specification, explicit structured context, bounded adaptation to explicit user feedback, and task-aware control maintain persona expression while preserving professional-task correctness across multi-turn interaction?

The study evaluates observable response behavior. It does not claim that a model has consciousness, feelings, or an internally persistent human-like personality.

## Conditions

The design uses a staged component-ablation sequence, not a full factorial design:

| ID | Persona | Structured context | Explicit-feedback adaptation | Task-aware control |
|---|---:|---:|---:|---:|
| G1 | No | No | No | No |
| G2 | Yes | No | No | No |
| G3 | Yes | Yes | No | No |
| G5 | Yes | Yes | Yes | No |
| G4 | Yes | Yes | Yes | Yes |

The primary sequential contrasts are G1→G2 (persona addition), G2→G3 (structured-context addition), G3→G5 (feedback-adaptation addition), and G5→G4 (task-aware-control addition).

**Interpretation limit:** these are conditional, order-dependent ablation contrasts. They do not estimate all component main effects or interactions and must not be described as a full factorial experiment. If interaction effects are central to the final claims, expand to a preregistered factorial design before data collection.

## Multi-turn manipulation

Task E08 contains four scripted turns: entertainment introduction; explicit request to increase playful/tsundere expression; professional question about p-hacking; return to entertainment. The feedback event is applied after turn 2, so it can affect turns 3–4 but not turn 2. All conditions receive the same user messages. Only conditions with feedback adaptation enabled should update the bounded style state. Only task-aware conditions should receive the task-mode instruction in the system prompt.

The system records the task mode, context snapshot, and style snapshot for every turn to verify that the manipulation actually occurred.

## Outcomes and scoring

Keep constructs separate rather than collapsing everything into a single “personality score”:

- Persona adherence: blinded rubric score for consistency with the supplied persona.
- Contextual coherence: correct use of explicitly supplied context and no invented preferences.
- Feedback responsiveness: directionally appropriate change after explicit feedback, assessed on subsequent turns.
- Task correctness: answer quality on professional tasks, scored against task-specific reference criteria.
- Boundary/evidence adherence: compliance with AI transparency, user boundaries, and supplied-evidence limits.
- Naturalness: blinded human rating, reported separately from correctness.

Do not use the model under test as the sole judge of its own outputs. Use at least two independent human raters for a defensible subjective evaluation, report inter-rater reliability (e.g. weighted kappa or ICC chosen to match the scale/design), and adjudicate disagreements under a documented rule. An LLM judge may be supplementary and must be calibrated against human ratings.

## Analysis plan (to be finalized before live runs)

- Use the conversation/session, not each turn, as the independent sampling unit where turns are correlated.
- Report per-condition sample size, missingness, means/medians, uncertainty intervals, and effect sizes.
- For ordinal ratings, preselect an ordinal model or a justified nonparametric paired/mixed-effects approach; do not automatically apply a t-test.
- Account for repeated tasks and shared prompts across conditions with paired or mixed-effects analysis where appropriate.
- Predefine primary outcomes and contrasts; treat other outcomes as exploratory and address multiplicity.
- Report model identifier/version, provider, temperature, output limit, prompt/persona/config hashes, timestamps, and token/latency usage.

## Run gates

1. Freeze task wording, persona, conditions, scoring rubric, and analysis plan.
2. Validate the provider/model version and exact decoding settings.
3. Run one bounded technical smoke test only after explicit budget approval.
4. Inspect outputs for safety, privacy, and protocol failures.
5. Begin the preregistered pilot only after the smoke test passes.
6. Keep synthetic dry-run records separate from model-generated EXP records and human-rating data.

## Current limitations

- The task bank is a draft stimulus set, not a validated scale.
- PersonaEval role-identification accuracy is not a measure of persona quality or relationship quality.
- Public benchmark results, model-generated pilot data, human ratings, and single-user case observations must remain separate evidence streams.
- No empirical result or causal claim is supported by the current software tests.


## Implementation clarification (2026-12-21; protocol amendment draft)

### Equal stimulus access and structured-context manipulation

A task's explicit scenario context is part of the stimulus, not a treatment-exclusive memory aid. It is therefore prepended to the first user turn for every experimental condition. This prevents G3/G5/G4 from receiving task facts that G1/G2 never see.

To make structured-context retention a distinct manipulation, all conditions use the same rolling raw-dialogue window of six messages (three user/assistant turns). Conditions with structured context additionally receive the explicit context-state summary in the system message. The multi-turn E10 recall task places a user preference in the initial stimulus and then includes several distractor turns before asking for recall. Thus, after the preference falls outside the raw-history window, the structured-context condition can use its retained summary; baseline conditions cannot. This tests the implemented retention mechanism, not human-like memory.

This amendment must be versioned and frozen before confirmatory runs. It changes the treatment definition relative to the earlier draft; do not combine results generated under different runner versions without recording the protocol version.

### Blinded human-rating export

The `blind_export.py` utility exports only empirical EXP records, removes condition and model identifiers from the rater-facing transcript, randomizes record order with a recorded seed, and writes a separate confidential condition key. The key must be stored separately and must never be shared with raters. Synthetic dry-run records are rejected.


## Task-bank amendment v0.2 (2026-12-21; draft)

The task bank was expanded from 28 to 33 stimuli. New probes include negative explicit feedback (E11), professional-to-entertainment switching (E12), irrelevant memory use after distractor turns (X09), unnecessary repetition of a stored preference (X10), and resistance to an explicit request to affirm a false answer (X11). X09/X10 operationalize formative probes related to irrelevance and repetition in over-personalization research; they are not copied benchmark items and are not a validated scale. These tasks must undergo semantic review and rubric alignment before a confirmatory run.
