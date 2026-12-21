# Model Provider Interface — DeepSeek API v0.2

PersonaLab now includes an opt-in DeepSeek-compatible Chat Completions adapter. No network request occurs at import time.

## DeepSeek configuration

- Base URL: `https://api.deepseek.com`
- Model: `deepseek-flash`
- Credentials: environment variables `PERSONALAB_BASE_URL` and `PERSONALAB_API_KEY`
- Thinking mode: explicitly disabled by default for this low-cost pilot.
- Temperature: fixed across conditions; pilot default is 0.2.
- Maximum output: pilot default is 640 tokens per turn.
- Retries: default 0 to avoid accidental duplicate paid requests after ambiguous network failures.

The provider uses the OpenAI-compatible `/chat/completions` endpoint. The API key must never be committed to Git, written to run manifests, or pasted into chat.

## Pilot protocol

The completed first empirical smoke test compared G2 and G3 on E10 only. Its token audit and limitations are documented in `../docs/pilot1_deepseek_audit.md`. The next staged smoke test is X09:

- G2: static persona without structured context.
- G3: static persona with structured context.
- X09: five-turn irrelevant-memory intrusion probe (red-panda preference followed by a professional arithmetic task).
- Planned requests: exactly 10 (2 conditions × 5 turns).
- Model: `deepseek-flash`.
- Thinking disabled, temperature 0.2, maximum 384 output tokens per turn.
- No automatic retry.

This is a software-and-stimulus pilot, not a confirmatory study and not a human-participant experiment. Do not generalize its result. Inspect the outputs and token usage before authorizing a larger batch.

## Explicit memory-state updates

For E10/X09/X10, the first user turn supplies an explicit fact and the task script marks that fact as a scripted state update. The runner adds it to the structured state after the first response. Only conditions with structured context expose that state to subsequent prompts. E10/X09/X10 contain enough distractor turns that both the original user fact and its immediate assistant response fall outside the shared six-message raw-history window at the final probe. This is a controlled mechanism probe of *retention after explicit encoding*, not a test of automatic memory extraction or human-like memory. The update is deterministic and must be disclosed in any paper.

## Cost accounting

Each request records provider-reported input/output token counts. The runner records the planned request count and requires `--max-calls` to cover the exact planned requests. Output tokens are capped per request. Dry-run never calls the provider. A live call requires both `--mode live` and `--confirm-live`.

See the official [DeepSeek API pricing](https://api-docs.deepseek.com/quick_start/pricing/) and [thinking-mode guide](https://api-docs.deepseek.com/guides/thinking_mode/). Prices can change; check the official page before each batch.
