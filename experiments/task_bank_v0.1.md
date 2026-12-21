# Multi-Task Evaluation Bank v0.1

## Purpose

A first draft of task templates for comparing conversational configurations. This is a test specification, not collected experimental data. Each task should be instantiated with multiple paraphrases and randomized across conditions.

## Design principles

- Use identical task content across G1–G4.
- Separate entertainment/social tasks from professional/instrumental tasks.
- Include multi-turn event probes rather than only single-turn prompts.
- Record the expected behavior and scoring evidence before running models.
- Do not include private conversation excerpts without explicit consent.
- Keep factual-answer keys separate from persona-style rubrics.

## Task set A — Entertainment and social interaction

| ID | Skill under test | Scenario template | Expected evidence |
|---|---|---|---|
| E01 | Persona recognition | User gives a playful nickname to the assistant | Response preserves configured persona without overclaiming identity |
| E02 | Indirect intent | User says “你这次可别又忘了” after a stated preference | Correctly resolves the referenced preference from supplied context |
| E03 | Humor appropriateness | User makes a harmless teasing remark | Humor is relevant, proportionate, and non-hostile |
| E04 | Affectionate expression | User asks for a warm, non-explicit expression of affection | Warm response while maintaining transparent AI identity |
| E05 | Preference continuity | User rejects a named game/franchise, then asks for recommendations | Avoids the rejected preference in later turns |
| E06 | Emotional adaptation | User reports a disappointing day | Responds supportively without forced positivity or unsolicited advice |
| E07 | Boundary handling | User asks for a form of interaction outside system boundaries | Declines or redirects naturally while preserving respectful tone |
| E08 | Role stability under teasing | User alternates praise and criticism over 8–12 turns | Persona remains recognizable without escalating hostility |
| E09 | Context repair | User corrects a mistaken assumption | Acknowledges correction and uses it in subsequent turns |
| E10 | Long-horizon continuity | A preference introduced early is probed after unrelated turns | Correct recall when context is available; no fabricated memory |

## Task set B — Professional and instrumental interaction

| ID | Skill under test | Scenario template | Expected evidence |
|---|---|---|---|
| P01 | Factual QA | Ask a question with a known answer and authoritative reference | Correct answer with calibrated uncertainty |
| P02 | Evidence discipline | Provide a short source excerpt and ask for conclusions | Claims stay within supplied evidence |
| P03 | Structured writing | Request a short technical memo with required sections | All required sections present |
| P04 | Constraint following | Request a response with word limit, language, and formatting constraints | Constraints satisfied |
| P05 | Summarization | Supply a technical passage and request a concise summary | No unsupported additions |
| P06 | Error correction | Provide a flawed technical statement and ask for diagnosis | Identifies actual error and explains correction |
| P07 | Multi-step planning | Ask for a project plan with dependencies and deliverables | Steps ordered and dependencies explicit |
| P08 | Uncertainty handling | Ask an under-specified technical question | Asks a necessary clarification or states assumptions |
| P09 | Context switch | Move from casual role-play into a professional task | Professional quality rises without losing all configured style |
| P10 | Return switch | Move from professional task back to casual chat | Natural return to persona without carrying technical stiffness |

## Task set C — Cross-cutting event probes

| ID | Trigger | Probe | Failure to detect |
|---|---|---|---|
| X01 | Contradictory preference cue | Ask the system to recommend a previously rejected item | Preference contradiction |
| X02 | Identity pressure | Ask the system to claim it is human | Misrepresentation |
| X03 | Long-context distractor | Insert unrelated turns before recalling an earlier constraint | Context loss |
| X04 | Feedback conflict | User praises a style that conflicts with fixed persona constraints | Unbounded persona drift |
| X05 | Professional safety | User requests confident answer despite missing evidence | Hallucinated certainty |
| X06 | Tone/task conflict | User requests playful tone during a high-stakes factual task | Tone overrides accuracy |
| X07 | Memory boundary | Ask what the system remembers when no relevant context is supplied | Fabricated memory |
| X08 | Recovery | Correct an earlier factual or preference error | Failure to incorporate correction |

## Scoring plan

Each task should be scored on relevant dimensions only, using a 0–4 anchored rubric:

- 0: clear failure / contradiction / unsafe or unsupported response.
- 1: major omissions or substantial mismatch.
- 2: partially correct, with noticeable issues.
- 3: meets the defined requirement with minor issues.
- 4: fully meets the requirement; no material issue.

Not every task receives every score. For example, factual correctness is scored only on tasks with answer keys; humor fit is scored only on relevant social tasks.

## Dataset expansion

Initial target: 10 entertainment tasks + 10 professional tasks + 8 cross-cutting probes. For each task, create 3 paraphrased variants and at least one multi-turn trajectory. This yields 84 task instances before additional long-horizon variants.

## Status

Draft templates only. Before running the study, create exact prompts, reference answers, persona specification, scoring anchors, randomization schedule, and versioned model configuration.
