"""Bounded adaptation policy: adapt presentation, never core safety/evidence constraints."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Literal

Dimension = Literal["humor", "warmth", "verbosity", "persona_expression"]


@dataclass
class StyleState:
    humor: float = 0.5
    warmth: float = 0.6
    verbosity: float = 0.5
    persona_expression: float = 0.6

    def clamp(self) -> None:
        for key, value in asdict(self).items():
            setattr(self, key, min(1.0, max(0.0, float(value))))


@dataclass(frozen=True)
class FeedbackEvent:
    dimension: Dimension
    direction: Literal["increase", "decrease"]
    strength: float = 1.0
    explicit: bool = True


class BoundedFeedbackAdapter:
    """Small, auditable adjustments with fixed per-event and absolute bounds."""

    def __init__(self, step: float = 0.05, max_step: float = 0.10):
        if step <= 0 or max_step <= 0 or step > max_step:
            raise ValueError("Require 0 < step <= max_step")
        self.step = step
        self.max_step = max_step

    def apply(self, state: StyleState, event: FeedbackEvent) -> StyleState:
        if not event.explicit:
            return state
        if event.dimension not in {"humor", "warmth", "verbosity", "persona_expression"}:
            raise ValueError("Feedback dimension is not adaptable")
        strength = min(1.0, max(0.0, float(event.strength)))
        delta = min(self.max_step, self.step * strength)
        if event.direction == "decrease":
            delta = -delta
        setattr(state, event.dimension, getattr(state, event.dimension) + delta)
        state.clamp()
        return state


NON_ADAPTIVE_CONSTRAINTS = (
    "AI identity transparency",
    "factual accuracy and evidence discipline",
    "user's explicit boundaries",
    "safety requirements",
    "professional task correctness",
)
