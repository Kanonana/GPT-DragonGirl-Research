#!/usr/bin/env python3
"""PersonaLab orchestration skeleton.

Dry-run mode validates experiment orchestration only. It does not call an LLM
and produces synthetic pipeline records that must never be treated as research data.
"""
from __future__ import annotations
import argparse, csv, json, hashlib
from datetime import datetime, timezone
from pathlib import Path


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def stable_id(*parts: str) -> str:
    raw = "::".join(parts).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def dry_run_response(condition: dict, task: dict) -> str:
    return (
        "[DRY-RUN ONLY — NOT A MODEL RESPONSE] "
        f"condition={condition['id']} task={task['id']} "
        f"stratum={task['stratum']} "
        "Pipeline validation record. No language model was invoked."
    )


def main():
    parser = argparse.ArgumentParser(description="PersonaLab experiment runner")
    parser.add_argument("--mode", choices=["dry-run"], default="dry-run",
                        help="Only dry-run is implemented; model providers are not connected yet.")
    parser.add_argument("--config", required=True, help="Conditions JSON")
    parser.add_argument("--tasks", required=True, help="Task bank JSON")
    parser.add_argument("--out", required=True, help="Output directory")
    args = parser.parse_args()

    config = load_json(args.config)
    task_bank = load_json(args.tasks)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    conditions = config["conditions"]
    tasks = task_bank["tasks"]
    timestamp = datetime.now(timezone.utc).isoformat()

    manifest = {
        "project": "GPT-DragonGirl-Research",
        "framework": "PersonaLab",
        "framework_version": "0.1",
        "mode": args.mode,
        "synthetic_pipeline_validation": True,
        "model_invoked": False,
        "timestamp_utc": timestamp,
        "base_model": config.get("base_model", "UNCONFIGURED"),
        "condition_count": len(conditions),
        "task_count": len(tasks),
        "record_count": len(conditions) * len(tasks),
        "warning": "Dry-run outputs are not model responses and are not empirical evidence."
    }

    jsonl_path = out / "responses.jsonl"
    csv_path = out / "summary.csv"
    with jsonl_path.open("w", encoding="utf-8") as jf:
        for condition in conditions:
            for task in tasks:
                record = {
                    "record_id": stable_id(condition["id"], task["id"], timestamp),
                    "timestamp_utc": timestamp,
                    "mode": args.mode,
                    "condition_id": condition["id"],
                    "condition": condition["name"],
                    "task_id": task["id"],
                    "stratum": task["stratum"],
                    "skill": task["skill"],
                    "prompt": task["prompt"],
                    "response": dry_run_response(condition, task),
                    "model_invoked": False,
                    "is_empirical_data": False
                }
                jf.write(json.dumps(record, ensure_ascii=False) + "\n")

    with csv_path.open("w", newline="", encoding="utf-8-sig") as cf:
        writer = csv.DictWriter(cf, fieldnames=[
            "condition_id", "condition", "task_id", "stratum", "skill",
            "mode", "model_invoked", "is_empirical_data"
        ])
        writer.writeheader()
        for condition in conditions:
            for task in tasks:
                writer.writerow({
                    "condition_id": condition["id"],
                    "condition": condition["name"],
                    "task_id": task["id"],
                    "stratum": task["stratum"],
                    "skill": task["skill"],
                    "mode": args.mode,
                    "model_invoked": False,
                    "is_empirical_data": False
                })

    (out / "run_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
