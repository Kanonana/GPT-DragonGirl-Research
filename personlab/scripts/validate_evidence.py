#!/usr/bin/env python3
"""Validate evidence records and enforce BENCH / EXP / CASE separation."""
from __future__ import annotations
import argparse, json
from pathlib import Path

REQUIRED = {"record_id", "evidence_stream", "source_id", "construct", "created_at_utc"}
ALLOWED = {"BENCH", "EXP", "CASE"}


def validate(record: dict) -> list[str]:
    errors = []
    missing = REQUIRED - set(record)
    if missing:
        errors.append(f"missing required fields: {sorted(missing)}")
    stream = record.get("evidence_stream")
    if stream not in ALLOWED:
        errors.append(f"invalid evidence_stream: {stream}")
    if stream == "CASE" and record.get("annotator_type") != "single_user_case":
        errors.append("CASE records must use annotator_type=single_user_case")
    if stream == "EXP" and not (record.get("condition_id") and record.get("task_id")):
        errors.append("EXP records require condition_id and task_id")
    if stream == "BENCH" and not record.get("license"):
        errors.append("BENCH records require license provenance")
    return errors


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", help="JSONL file")
    args = p.parse_args()
    path = Path(args.input)
    total = 0
    failures = 0
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        total += 1
        try:
            record = json.loads(line)
            errors = validate(record)
        except Exception as exc:
            errors = [f"invalid JSON: {exc}"]
        if errors:
            failures += 1
            print(f"line {line_no}: " + "; ".join(errors))
    print(f"validated={total} failed={failures}")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
