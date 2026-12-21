#!/usr/bin/env python3
"""Structural audit for PersonaLab task-bank stimuli."""
from __future__ import annotations
import argparse, json
from collections import Counter
from pathlib import Path

ALLOWED_MODES = {"entertainment", "professional", "unknown"}
ALLOWED_FEEDBACK = {"humor", "warmth", "verbosity", "persona_expression"}


def audit(bank: dict) -> dict:
    errors, warnings = [], []
    tasks = bank.get("tasks", [])
    ids = [t.get("id") for t in tasks]
    for task_id, n in Counter(ids).items():
        if not task_id:
            errors.append("task without id")
        elif n > 1:
            errors.append(f"duplicate task id: {task_id}")
    for i, task in enumerate(tasks):
        tid = task.get("id", f"index-{i}")
        for field in ("stratum", "skill", "prompt", "expected", "scores"):
            if field not in task or task[field] in ("", [], None):
                errors.append(f"{tid}: missing or empty {field}")
        if not isinstance(task.get("expected"), list) or not isinstance(task.get("scores"), list):
            errors.append(f"{tid}: expected and scores must be lists")
        if "turns" in task:
            if not task["turns"]:
                errors.append(f"{tid}: turns cannot be empty")
            for j, turn in enumerate(task["turns"]):
                if not turn.get("user", "").strip():
                    errors.append(f"{tid} turn {j+1}: missing user text")
                if turn.get("task_mode") not in ALLOWED_MODES:
                    errors.append(f"{tid} turn {j+1}: invalid or missing task_mode")
                fb = turn.get("feedback")
                if fb:
                    if fb.get("dimension") not in ALLOWED_FEEDBACK:
                        errors.append(f"{tid} turn {j+1}: invalid feedback dimension")
                    if fb.get("direction") not in {"increase", "decrease"}:
                        errors.append(f"{tid} turn {j+1}: invalid feedback direction")
                    if not 0 <= float(fb.get("strength", 1)) <= 1:
                        errors.append(f"{tid} turn {j+1}: feedback strength outside 0..1")
    strata = Counter(t.get("stratum") for t in tasks)
    if not any("turns" in t for t in tasks):
        warnings.append("No scripted multi-turn task exists")
    return {
        "task_count": len(tasks),
        "strata": dict(strata),
        "unique_ids": len(set(ids)),
        "multi_turn_tasks": sum("turns" in t for t in tasks),
        "errors": errors,
        "warnings": warnings,
        "valid": not errors,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output")
    a = p.parse_args()
    result = audit(json.loads(Path(a.input).read_text(encoding="utf-8")))
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    print(rendered)
    if a.output:
        Path(a.output).write_text(rendered + "\n", encoding="utf-8")
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
