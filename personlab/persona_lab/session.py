"""Multi-turn conversation orchestration with explicit state transitions."""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Any
from .context_state import ContextState
from .feedback import BoundedFeedbackAdapter, FeedbackEvent, StyleState
from .prompt_builder import build_messages
from .provider import ChatProvider


@dataclass
class TurnRecord:
    turn_index: int
    user_text: str
    assistant_text: str
    task_mode: str
    provider: str
    model: str
    empirical: bool
    latency_ms: int | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    finish_reason: str | None = None
    request_id: str | None = None
    context_state: dict[str, Any] | None = None
    style_state: dict[str, float] | None = None


@dataclass
class ConversationSession:
    condition: dict[str, Any]
    task: dict[str, Any]
    persona: dict[str, Any]
    provider: ChatProvider
    model: str
    temperature: float = 0.7
    max_output_tokens: int = 1024
    context: ContextState = field(default_factory=ContextState)
    style: StyleState = field(default_factory=StyleState)
    history: list[dict[str, str]] = field(default_factory=list)
    records: list[TurnRecord] = field(default_factory=list)

    def __post_init__(self):
        self.context.switch_mode(
            "entertainment" if self.task.get("stratum") == "entertainment"
            else "professional" if self.task.get("stratum") == "professional"
            else "unknown"
        )
        for constraint in self.persona.get("stable_constraints", []):
            self.context.add_persona_constraint(constraint)
        if self.task.get("context"):
            self.context.recent_context_summary = str(self.task["context"])

    def respond(self, user_text: str) -> TurnRecord:
        self.history.append({"role": "user", "content": user_text})
        task_with_prompt = dict(self.task)
        task_with_prompt["prompt"] = user_text
        messages = build_messages(
            self.condition, task_with_prompt, self.persona, self.context, self.style
        )
        # Preserve multi-turn dialogue after the system message.
        # Fixed rolling dialogue window for every condition. Structured-context
        # conditions additionally receive the explicit state summary above;
        # baseline conditions must rely on the same recent raw-history window.
        history_window_messages = 6
        messages = [messages[0]] + self.history[-history_window_messages:]
        result = self.provider.generate(
            messages=messages,
            model=self.model,
            temperature=self.temperature,
            max_output_tokens=self.max_output_tokens,
        )
        self.history.append({"role": "assistant", "content": result.text})
        record = TurnRecord(
            turn_index=len(self.records) + 1,
            user_text=user_text,
            assistant_text=result.text,
            task_mode=self.context.active_task_mode,
            provider=result.provider,
            model=result.model,
            empirical=result.empirical,
            latency_ms=result.latency_ms,
            input_tokens=result.input_tokens,
            output_tokens=result.output_tokens,
            finish_reason=result.finish_reason,
            request_id=result.request_id,
            context_state=self.context.to_dict(),
            style_state=asdict(self.style),
        )
        self.records.append(record)
        return record

    def apply_explicit_feedback(self, event: FeedbackEvent) -> None:
        if not self.condition.get("feedback_adaptation", False):
            return
        self.style = BoundedFeedbackAdapter().apply(self.style, event)

    def switch_task_mode(self, mode: str) -> None:
        self.context.switch_mode(mode)

    def clear_task_local_state(self) -> None:
        self.context.clear_temporary_preferences()
