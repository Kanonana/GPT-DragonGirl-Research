#!/usr/bin/env python3
"""Explicitly gated live experiment runner.

No API calls occur unless --mode live AND --confirm-live are both supplied.
A bounded --max-calls value is mandatory. Secrets are never written to outputs.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys
import uuid

# Allow direct execution as `python personlab/scripts/run_experiment.py`.
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from personlab.persona_lab.openai_compatible import OpenAICompatibleProvider
from personlab.persona_lab.session import ConversationSession
from personlab.persona_lab.feedback import FeedbackEvent


def read_json(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def digest_file(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compose_task_input(task: dict, turn_spec: dict, turn_index: int) -> str:
    """Expose task-provided stimulus context equally to every experimental condition.

    Persistent structured memory is a separate manipulation. A task's supplied
    scenario facts must not be available only to conditions with context enabled.
    """
    user_text = turn_spec["user"]
    stimulus_context = task.get("context")
    if turn_index == 0 and stimulus_context:
        return (
            "[本任务提供的背景信息；所有实验条件均可见]\n"
            + str(stimulus_context)
            + "\n\n[用户当前请求]\n"
            + user_text
        )
    return user_text



def apply_explicit_state_updates(session: ConversationSession, turn_spec: dict) -> None:
    """Apply researcher-scripted facts; no automatic inference is claimed."""
    for update in turn_spec.get("state_updates", []):
        kind = update.get("kind")
        value = str(update.get("value", "")).strip()
        if not value:
            raise ValueError("State update value must be non-empty")
        if kind == "explicit_constraint":
            session.context.add_constraint(value)
        elif kind == "temporary_preference":
            session.context.add_temporary_preference(value)
        else:
            raise ValueError(f"Unsupported state update kind: {kind}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--conditions", required=True)
    p.add_argument("--tasks", required=True)
    p.add_argument("--persona", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--mode", choices=["dry-run", "live"], default="dry-run")
    p.add_argument("--confirm-live", action="store_true")
    p.add_argument("--max-calls", type=int, default=0)
    p.add_argument("--condition-ids", default="", help="Comma-separated IDs; empty means all")
    p.add_argument("--task-ids", default="", help="Comma-separated IDs; empty means all")
    p.add_argument("--model", default="")
    p.add_argument("--temperature", type=float, default=None, help="Override config decoding.temperature")
    p.add_argument("--max-output-tokens", type=int, default=None, help="Override config decoding.max_output_tokens")
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--max-retries", type=int, default=0, help="Default 0 to avoid accidental duplicate paid requests")
    args = p.parse_args()

    config = read_json(args.conditions)
    decoding = config.get("decoding", {})
    args.temperature = decoding.get("temperature", 0.2) if args.temperature is None else args.temperature
    args.max_output_tokens = decoding.get("max_output_tokens", 512) if args.max_output_tokens is None else args.max_output_tokens
    if not 0 <= args.temperature <= 2:
        p.error("--temperature must be between 0 and 2")
    if args.max_output_tokens < 1:
        p.error("--max-output-tokens must be positive")
    task_bank = read_json(args.tasks)
    persona = read_json(args.persona)
    conditions = config["conditions"]
    tasks = task_bank["tasks"]
    if args.condition_ids:
        wanted = set(args.condition_ids.split(","))
        conditions = [c for c in conditions if c["id"] in wanted]
    if args.task_ids:
        wanted = set(args.task_ids.split(","))
        tasks = [t for t in tasks if t["id"] in wanted]
    if not conditions or not tasks:
        p.error("No conditions or tasks selected")
    pairs = [(c, t) for c in conditions for t in tasks]
    planned_requests = sum(len(t.get("turns") or [{"user": t["prompt"]}]) for _, t in pairs)

    if args.mode == "live":
        if not args.confirm_live:
            p.error("Live mode requires explicit --confirm-live")
        if args.max_calls < 1:
            p.error("Live mode requires --max-calls >= 1")
        if args.max_calls < planned_requests:
            p.error(f"Selected design requires {planned_requests} model requests (including multi-turn tasks) but --max-calls is {args.max_calls}; narrow condition/task IDs explicitly")
        if not args.model:
            p.error("Live mode requires --model with the exact model ID")
        provider = OpenAICompatibleProvider(timeout_seconds=args.timeout, max_retries=args.max_retries)
    else:
        if args.confirm_live:
            p.error("Do not combine --confirm-live with dry-run")
        if args.max_calls:
            p.error("--max-calls is only valid in live mode")
        provider = None

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat()
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    manifest = {
        "run_id": run_id,
        "project": "GPT-DragonGirl-Research",
        "runner_version": "0.2",
        "mode": args.mode,
        "evidence_stream": "EXP" if args.mode == "live" else "SOFTWARE_DRY_RUN",
        "timestamp_utc": stamp,
        "model": args.model if args.mode == "live" else None,
        "provider": "openai-compatible" if args.mode == "live" else None,
        "temperature": args.temperature if args.mode == "live" else None,
        "max_output_tokens": args.max_output_tokens if args.mode == "live" else None,
        "condition_ids": [c["id"] for c in conditions],
        "task_ids": [t["id"] for t in tasks],
        "planned_condition_task_pairs": len(pairs),
        "planned_model_requests": planned_requests,
        "model_invoked": args.mode == "live",
        "config_sha256": digest_file(args.conditions),
        "tasks_sha256": digest_file(args.tasks),
        "persona_sha256": digest_file(args.persona),
        "warning": "Dry-run output is synthetic and non-empirical." if args.mode == "dry-run" else "Live output is model-generated EXP data, not human participant data."
    }
    records_path = out / "experiment_records.jsonl"
    with records_path.open("w", encoding="utf-8") as f:
        for index, (condition, task) in enumerate(pairs, 1):
            if args.mode == "dry-run":
                record = {
                    "record_id": f"dryrun-{index:05d}",
                    "evidence_stream": "SOFTWARE_DRY_RUN",
                    "condition_id": condition["id"],
                    "task_id": task["id"],
                    "model_invoked": False,
                    "empirical": False,
                    "response": "[DRY-RUN ONLY — NO MODEL INVOKED]"
                }
            else:
                session = ConversationSession(
                    condition=condition,
                    task=task,
                    persona=persona,
                    provider=provider,
                    model=args.model,
                    temperature=args.temperature,
                    max_output_tokens=args.max_output_tokens,
                )
                scripted_turns = task.get("turns") or [{"user": task["prompt"]}]
                turn_records = []
                for turn_index, turn_spec in enumerate(scripted_turns):
                    if turn_spec.get("task_mode"):
                        session.switch_task_mode(turn_spec["task_mode"])
                    turn = session.respond(compose_task_input(task, turn_spec, turn_index))
                    turn_records.append({
                        "turn_index": turn.turn_index,
                        "task_mode": turn.task_mode,
                        "user_text": turn.user_text,
                        "response_text": turn.assistant_text,
                        "latency_ms": turn.latency_ms,
                        "input_tokens": turn.input_tokens,
                        "output_tokens": turn.output_tokens,
                        "finish_reason": turn.finish_reason,
                        "request_id": turn.request_id,
                        "context_state": turn.context_state,
                        "structured_context_visible_to_model": bool(condition.get("structured_context", False)),
                        "style_state": turn.style_state,
                    })
                    feedback = turn_spec.get("feedback")
                    if feedback:
                        session.apply_explicit_feedback(FeedbackEvent(
                            dimension=feedback["dimension"],
                            direction=feedback["direction"],
                            strength=feedback.get("strength", 1.0),
                            explicit=True,
                        ))
                    apply_explicit_state_updates(session, turn_spec)
                record = {
                    "record_id": f"{run_id}:{condition['id']}:{task['id']}",
                    "run_id": run_id,
                    "evidence_stream": "EXP",
                    "source_id": "PersonaLab",
                    "condition_id": condition["id"],
                    "task_id": task["id"],
                    "task_stratum": task.get("stratum"),
                    "constructs": task.get("scores", []),
                    "model_provider": turn.provider,
                    "model_version": turn.model,
                    "persona_version": persona.get("version"),
                    "context_schema_version": "0.1",
                    "temperature": args.temperature,
                    "max_output_tokens": args.max_output_tokens,
                    "empirical": all(x.empirical for x in session.records),
                    "annotator_type": "not_applicable",
                    "turn_count": len(turn_records),
                    "turns": turn_records,
                    "created_at_utc": stamp
                }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(f"[{index}/{len(pairs)}] {condition['id']} / {task['id']} saved")

    (out / "run_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
