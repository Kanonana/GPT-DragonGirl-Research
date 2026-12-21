# PersonaLab Development Status

## Implemented in repository
- Four experiment condition definitions.
- Initial 28-task bank.
- Persona specification and structured context schema.
- Context state object with validation and explicit state updates.
- Bounded feedback adapter restricted to presentation dimensions.
- Prompt assembly by experimental condition.
- Provider protocol and mock provider marked non-empirical.
- Multi-turn session orchestration.
- Unit tests for context state, feedback bounds, mock provider and session history.

## Not yet implemented
- Real model provider adapters.
- Retry/rate-limit/cost tracking for live APIs.
- Persistent experiment database and run resume.
- Automated task scoring and human annotation UI.
- Statistical analysis and plotting pipeline.
- Full benchmark expansion and paraphrase generation.

## Critical distinction
Mock and dry-run outputs validate software plumbing only. They are not model responses, not experimental observations, and must never be used to support research conclusions.

## Next engineering milestones
1. Run unit tests in a clean environment.
2. Add provider adapter for an approved, available model and secure credential handling.
3. Add experiment runner that creates isolated sessions per task/condition.
4. Add JSONL response capture with exact configuration and provenance.
5. Add evaluation export and analysis scripts.
6. Conduct a small pilot before freezing the confirmatory protocol.
