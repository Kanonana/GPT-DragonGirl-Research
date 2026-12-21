# User Evaluation and Sample-Size Plan v0.1

## 1. Existing single-user ratings

The historical 91.4% satisfaction score and subsequent ratings from the project owner are classified as a **single-user longitudinal case observation**.

Permitted uses:
- document one user's subjective experience over time;
- generate hypotheses and identify interaction dimensions;
- support formative debugging and design iteration;
- provide qualitative examples only when the participant explicitly consents to research use and publication.

Not permitted:
- estimate population satisfaction or prevalence;
- claim scale validity or reliability;
- claim comparative superiority over other systems;
- use repeated ratings from the same person as independent participants;
- merge this case score into a multi-participant sample as if it were an independent group.

Because the user helped design the persona and knows the system condition, expectancy, familiarity, and allegiance effects are plausible. These are limitations, not reasons to discard the case data.

## 2. Separate evaluation streams

### A. Formative single-user case
Keep the owner's historical ratings in a separate file and label them `case_observation`, with date, item wording, scale, and context if recoverable. Mark unrecoverable fields as missing; do not reconstruct them from memory.

### B. Software verification
Use unit tests, deterministic task checks, factual answer keys, and schema validation. These can be performed by the development team and do not require population-level user claims.

### C. Multi-participant evaluation
Recruit independent participants who did not design the persona or system. Collect informed consent, use randomized/blinded response presentation where feasible, and gather ratings for each condition. Report participant-level and task-level structure.

## 3. Recommended staged design

**Pilot / instrument refinement:** approximately 12–20 participants may be used as a practical formative pilot if recruitment resources allow. This is not a universal sufficient sample size and should not be presented as confirmatory evidence. Use it to identify confusing items, estimate variance, check task duration, and test annotation procedures.

**Confirmatory study:** determine sample size from a pre-specified primary outcome, smallest effect of interest, alpha, desired power, design (within- or between-subject), expected attrition, and clustering/repeated measures. Use pilot estimates or defensible prior literature. Do not choose N merely because it is convenient.

For a within-subject comparison, account for participant-level repeated measures and counterbalance condition order. For between-subject designs, account for group allocation and expected variance. If tasks are nested within participants, consider mixed-effects models.

## 4. Persona Appeal / perceived cuteness scale

Treat this as an exploratory subjective construct until validated. Separate dimensions such as perceived warmth, humor fit, character distinctiveness, naturalness, and perceived appeal/cuteness.

Do not assume these items form one scale. First examine content validity, item comprehension, dimensionality, internal consistency (e.g. omega; alpha may be reported with caveats), and convergent/discriminant validity. Report item-level distributions as well as any defensible composite.

Include a neutral option and “not my preferred style” response. A participant can recognize a persona as well-designed without personally liking it.

## 5. Bias controls

- Recruit beyond the project owner's immediate circle where possible.
- Do not tell participants which condition is expected to win.
- Randomize or counterbalance condition order.
- Blind annotators to condition/model identity when feasible.
- Use multiple independent raters for rubric-based response annotation.
- Report demographic data only when justified and consented; avoid collecting sensitive attributes unnecessarily.
- Keep the owner case study separate from confirmatory participant data.

## 6. Analysis and reporting

Report N recruited, N analyzed, exclusions and reasons, missingness, participant-level distributions, task strata, effect sizes, confidence intervals, and inter-rater reliability. Pre-register primary outcome and planned contrasts where feasible. Distinguish exploratory from confirmatory analyses.

## 7. Current status

No independent participant study has been conducted. The 12–20 figure is a suggested pilot range for instrument refinement, not a calculated confirmatory sample size. A formal power analysis remains pending the final design and primary outcome.
