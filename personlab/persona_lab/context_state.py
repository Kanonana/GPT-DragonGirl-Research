"""Structured, explicit context state for PersonaLab.

Only study-provided facts are stored. This module deliberately avoids inferring
personal attributes or fabricating long-term memory.
"""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Any
import json


@dataclass
class ContextState:
    active_task_mode: str = "unknown"
    explicit_user_constraints: list[str] = field(default_factory=list)
    persona_stable_constraints: list[str] = field(default_factory=list)
    temporary_preferences: list[str] = field(default_factory=list)
    recent_context_summary: str = ""
    uncertainty_flags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.active_task_mode not in {"entertainment", "professional", "unknown"}:
            raise ValueError("active_task_mode must be entertainment, professional, or unknown")

    @staticmethod
    def _append_unique(items: list[str], value: str) -> None:
        value = value.strip()
        if value and value not in items:
            items.append(value)

    def add_constraint(self, value: str) -> None:
        self._append_unique(self.explicit_user_constraints, value)

    def add_persona_constraint(self, value: str) -> None:
        self._append_unique(self.persona_stable_constraints, value)

    def add_temporary_preference(self, value: str) -> None:
        self._append_unique(self.temporary_preferences, value)

    def add_uncertainty(self, value: str) -> None:
        self._append_unique(self.uncertainty_flags, value)

    def switch_mode(self, mode: str) -> None:
        if mode not in {"entertainment", "professional", "unknown"}:
            raise ValueError("Unsupported task mode")
        self.active_task_mode = mode

    def clear_temporary_preferences(self) -> None:
        self.temporary_preferences.clear()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ContextState":
        allowed = set(cls.__dataclass_fields__)
        unknown = set(data) - allowed
        if unknown:
            raise ValueError(f"Unknown context fields: {sorted(unknown)}")
        return cls(**data)
