"""Provider contract. MockProvider is for software tests only, never empirical evaluation."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol


@dataclass
class ModelResult:
    text: str
    provider: str
    model: str
    latency_ms: int | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    finish_reason: str | None = None
    request_id: str | None = None
    empirical: bool = True


class ChatProvider(Protocol):
    def generate(self, *, messages: list[dict[str, str]], model: str,
                 temperature: float, max_output_tokens: int) -> ModelResult:
        ...


class MockProvider:
    """Deterministic placeholder; records must be marked empirical=False."""
    def generate(self, *, messages: list[dict[str, str]], model: str = "mock",
                 temperature: float = 0.0, max_output_tokens: int = 128) -> ModelResult:
        user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")
        return ModelResult(
            text=f"[MOCK ONLY] Received {len(user)} characters.",
            provider="PersonaLab-Mock",
            model=model,
            latency_ms=0,
            empirical=False,
        )
