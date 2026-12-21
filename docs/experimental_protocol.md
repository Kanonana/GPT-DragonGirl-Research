# Experimental Protocol — Draft v0.1

## Objective

Compare four configurations to estimate the contribution of persona conditioning, structured context management, bounded feedback adaptation, and task-aware control.

## Conditions

| Group | Configuration |
|---|---|
| G1 | Base assistant without explicit persona |
| G2 | Static persona prompt |
| G3 | Static persona plus structured context state |
| G4 | Persona plus context state, bounded feedback adaptation, and task-aware response control |

Use the same base model and decoding configuration where possible. Record model/provider/version, date, prompts, temperature, token limits, tools, and provider-side settings.

## Task strata

- Entertainment/social: role consistency, humor fit, indirect intent, preference-sensitive response.
- Professional/instrumental: factual QA, summarization, structured writing, constraint following.

Tasks need reference criteria. Professional tasks require objectively checkable answers or blinded expert rubrics. Do not use one private historical conversation as the sole test set.

## Experimental unit and sample planning

Define the experimental unit before collection (e.g. task-dialogue trajectory, with participant clustering for human ratings). Determine sample size using pilot variance and a pre-registered smallest effect of interest. Do not choose sample size after observing desired results.

For human evaluation, obtain informed consent and avoid unnecessary personal/sensitive data. If human recruitment is infeasible, label automated evaluation clearly and do not claim human-preference findings.

## Outcomes

Primary: persona consistency/drift; task success/correctness; contextual coherence.

Secondary: naturalness; humor appropriateness; warmth; persona appeal/perceived cuteness (exploratory); satisfaction; safety and boundary adherence.

Persona appeal is a subjective user-reported construct, not an objective model property and not a substitute for task correctness.

## Evaluation procedure

- Freeze persona specification and task set before testing.
- Randomize condition order for within-participant evaluations.
- Blind raters to system condition where feasible.
- Use at least two independent human raters for subjective/constraint annotations; report agreement (e.g. Cohen's kappa or Krippendorff's alpha as appropriate).
- Use automated judges only as supplementary evaluators and validate a subset against human ratings.
- Report each task stratum separately.

## Statistical analysis

Predefine outcomes and comparisons. Depending on design/distribution, consider mixed-effects models with condition as fixed effect and participant/task as random effects. Report effect sizes and confidence intervals, not p-values alone. Correct for multiple comparisons where appropriate. Final sample size and statistical test require pilot data and a fixed design.

## Data integrity and privacy

Do not fabricate participants, ratings, dialogue logs, or results. De-identify and protect raw dialogue data. Obtain consent before using private conversations as research data or publishing excerpts. Keep the historical 91.4% informal score separate from controlled experiments; it is not a validated scale.

## Reporting checklist

Report model/provider/version, prompts, decoding settings, context/memory policy, task construction, inclusion/exclusion criteria, participant characteristics where ethically collected, annotation guide, inter-rater reliability, missing data, statistical methods, and limitations.

## Status

Draft only. No controlled experiment has been run and no efficacy claim is made.
