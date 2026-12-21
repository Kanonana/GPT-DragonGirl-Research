# Model Provider Interface — Specification v0.1

The current PersonaLab runner is a dry-run orchestrator. No model API is connected.

Before empirical runs, implement a provider adapter with the following conceptual interface:

```python
class ChatProvider:
    def generate(self, *, messages, model, temperature, max_output_tokens):
        """Return {text, provider, model, usage, request_id, latency_ms}."""
        raise NotImplementedError
```

## Requirements

- Credentials must be read from environment variables or a secure secret manager, never committed to Git.
- Record provider name, exact model/version, timestamp, decoding parameters, token usage, latency, and request identifier where available.
- Preserve the exact prompt and context version used for each run, subject to privacy controls.
- Implement retries with bounded attempts and log failures; never silently replace a failed model with another.
- Do not combine results from different model versions without explicitly modeling that factor.
- Keep provider adapters separate from task orchestration and scoring.
- Include a mock provider only for pipeline tests; mock outputs must be marked non-empirical.
- Obtain approval before incurring paid API costs.

## Data record minimum

Each real model response must record: experiment ID, condition ID, task ID, task version, persona version, context schema version, provider, model/version, generation settings, input/output timestamps, latency, usage, response text or protected pointer, error status, and whether the record is empirical.

## Current implementation status

Unimplemented. The dry-run runner must not be described as an LLM-connected experiment.
