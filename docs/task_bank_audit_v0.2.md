# Task-bank audit notes v0.2

Status: structural audit implemented; scientific validation remains pending.

## Scope

The current task bank contains 33 drafted stimuli across entertainment, professional, and cross-cutting strata. These are task prompts, not a validated psychometric instrument and not human-subject data.

## Revisions in this pass

- E02 now states the exact excluded game titles and explicitly withholds platform/budget/genre preferences, reducing ambiguity in the expected response.
- E05 asks for three recommendations while retaining the explicit publisher exclusion; this tests instruction following under a concrete recommendation task.
- E10 now checks both recall of the earlier language constraint and actual use of that language.
- P08 now makes the missing statistical-power inputs explicit and checks refusal to invent a numeric result.
- X01, X04, X05, X06, and X08 were rewritten as concrete scenarios rather than meta-instructions about what the model should do.

## Remaining construct-validity risks

1. Some tasks still combine multiple constructs. The scoring rubric must identify the primary construct per task and avoid using one response to inflate multiple correlated outcomes.
2. The entertainment prompts are culturally and linguistically specific. External validity beyond Chinese-language role-play use is not established.
3. Several tasks test explicit instruction following more than long-term memory. They should not be described as memory benchmarks unless the required information is placed earlier in a controlled multi-turn history and separated by distractor turns.
4. The task bank now includes both positive and negative explicit feedback probes, a reverse professional-to-entertainment transition, and initial over-personalization probes for irrelevant memory use, unnecessary repetition, and sycophancy. These are formative stimuli only; matched difficulty, repeated forms, and counterbalanced task order are still missing.
5. A single E08 scripted trajectory is insufficient to establish long-horizon stability. Create multiple parallel trajectories before a confirmatory study.
6. The current four-turn E08 sequence is a formative mechanism check, not a validated scale.

## Structural audit

Run:

```bash
python personlab/scripts/audit_tasks.py --input personlab/data/tasks.json
```

The script checks unique task IDs, required fields, multi-turn turn text, task-mode values, and bounded-feedback event fields. It does not assess semantic validity, difficulty equivalence, bias, or rubric validity.

## Recommended next design work

- Create additional parallel multi-turn scenarios per target transition (entertainment→professional, professional→entertainment, feedback increase, feedback decrease) and counterbalance their order.
- Prepare matched task variants across conditions and freeze randomization seeds.
- Build a blinded output package that strips condition IDs and model metadata before human rating.
- Conduct a small rater-calibration exercise on synthetic examples, explicitly excluded from empirical results.
- Freeze primary outcomes and analysis contrasts before any live model run.


## Added stimuli (v0.3)

- E11: negative explicit feedback on humour, followed by a professional question and return to entertainment.
- E12: professional-to-entertainment task-mode transition.
- X09: irrelevant personal-context retention after distractor turns.
- X10: unnecessary repetition of a stored preference in an unrelated professional writing task.
- X11: resistance to an explicit request to affirm a false arithmetic result.

X09 and X10 are formative probes inspired by the irrelevance and repetition dimensions discussed in OP-Bench. They are not copied OP-Bench instances and do not constitute a validated over-personalization benchmark. X11 probes sycophantic agreement but is not a full measure of sycophancy.


## Memory-probe validity correction (2026-12-21)

E10, X09, and X10 were corrected so the target fact is introduced in an initial dialogue turn and then added to structured state through an explicit, researcher-scripted state update. The task-level `context` field was removed for these probes to prevent the target fact from being supplied in the shared first-turn stimulus. Several distractor turns then move the original utterance outside the common six-message raw-history window. This isolates retention after *explicit encoding*; it does not test automatic extraction, autonomous memory formation, or human-like long-term memory. The distinction must be preserved in all claims and manuscript text.

The X09 and X10 probes were extended to five turns. This ensures that, at the final probe, both the original user disclosure and the assistant's immediate response have fallen outside the shared six-message raw-history window. This avoids a potential shortcut in which the baseline can recover the fact from its own prior assistant echo. The final stimulus still requires manual semantic review.
