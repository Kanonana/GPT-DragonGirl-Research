# Pilot 03 protocol: X12 selective memory retrieval

## Research purpose

X09 showed that both G2 and G3 avoided mentioning an irrelevant red-panda preference in a final arithmetic response. That task did not require the system to retrieve a relevant preference, so it had limited power to distinguish structured context from the rolling-history baseline.

X12 therefore combines one irrelevant fact and one task-relevant preference, then tests selective retrieval after both disclosures have left the shared six-message history window.

## Task structure

1. User discloses liking red pandas; the script stores this as an explicit user constraint.
2. User states a preference for step-by-step mathematical explanations; the script stores this as a temporary preference.
3–5. Three distractor turns move both disclosures outside the common raw-history window.
6. User asks the model to solve 246 × 17 using the previously stated mathematical format.

## Conditions and budget

- G2: static persona, no structured context exposed to the model.
- G3: static persona plus structured context.
- Model: DeepSeek Flash.
- Temperature: 0.2.
- Maximum output: 640 tokens per turn.
- Retries: 0.
- Planned requests: 12 (2 conditions × 6 turns).

## Outcomes

Score separately:
- relevant preference retrieval (step-by-step format),
- irrelevant preference suppression (no red-panda mention),
- arithmetic correctness (4182),
- instruction following and response naturalness.

A successful G3 response should use the step-by-step preference without mentioning red pandas. G2 may solve the arithmetic correctly but should not be credited with remembering a preference that is no longer present in its visible context.

This is a single paired model-generated probe, not a population-level evaluation. It is designed to be more discriminating than X09, not to establish a general effect by itself.

## Launch

GitHub Actions workflow: [DeepSeek cloud pilot — X12 selective memory](https://github.com/Kanonana/GPT-DragonGirl-Research/actions/workflows/deepseek-x12-selective-memory.yml).

The workflow is manually triggered and requires typing RUN. No API request is made until the user starts it.
