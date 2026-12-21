"""Deterministic prompt assembly for the five staged PersonaLab conditions."""
from __future__ import annotations
import json
from pathlib import Path
from .context_state import ContextState
from .feedback import StyleState


def load_json(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def build_messages(condition: dict, task: dict, persona: dict,
                   context: ContextState | None = None,
                   style: StyleState | None = None) -> list[dict[str, str]]:
    system_parts = [
        "You are an AI assistant. Be truthful about being an AI.",
        "Prioritize factual correctness, user boundaries, and task completion."
    ]
    if condition.get("persona_enabled"):
        system_parts.append(
            "Persona specification (stable constraints): "
            + json.dumps(persona, ensure_ascii=False)
        )
    if condition.get("structured_context") and context is not None:
        system_parts.append(
            "Structured context state (use only supplied facts): " + context.to_json()
        )
    if condition.get("feedback_adaptation") and style is not None:
        system_parts.append(
            "Bounded style settings (0 to 1; presentation only): "
            + json.dumps(style.__dict__, ensure_ascii=False, sort_keys=True)
        )
    if condition.get("task_aware_control"):
        mode = context.active_task_mode if context is not None else task.get("stratum", "unknown")
        system_parts.append(
            "Task mode: " + mode
            + ". In professional tasks, prioritize accuracy and evidence over role-play."
        )
    return [
        {"role": "system", "content": "\n\n".join(system_parts)},
        {"role": "user", "content": task["prompt"]}
    ]
