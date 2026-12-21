#!/usr/bin/env python3
"""Normalize PersonaEval CSV rows to JSONL without changing source labels.

The adapter preserves the original fields and emits a multiple-choice task.
It does not call a model, infer answers, or treat the benchmark as a user
satisfaction survey.
"""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path

REQUIRED = {"prompt", "gt"}
OPTION_FIELDS = [f"option{i}" for i in range(1, 5)]
PROFILE_FIELDS = [f"option{i}_profile" for i in range(1, 5)]


def normalize(row: dict[str, str], subset: str, row_number: int) -> dict:
    missing = REQUIRED - set(row)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    absent_options = [k for k in OPTION_FIELDS if k not in row]
    if absent_options:
        raise ValueError(f"Missing option columns: {absent_options}")
    options = []
    for i, field in enumerate(OPTION_FIELDS, 1):
        label = (row.get(field) or "").strip()
        profile = (row.get(f"option{i}_profile") or "").strip()
        if not label:
            raise ValueError(f"Empty {field} at row {row_number}")
        options.append({"option_id": f"option{i}", "label": label, "profile": profile})
    return {
        "record_id": f"personaeval:{subset}:{row_number}",
        "evidence_stream": "BENCH",
        "source_id": "PersonaEval",
        "dataset_version": "main@download-time",
        "license": "CC-BY-4.0",
        "subset": subset,
        "split": "train",
        "sample_id": str(row_number),
        "construct": "role_identification",
        "annotator_type": "published_human",
        "consent_status": "not_applicable_public_dataset",
        "prompt": row["prompt"],
        "options": options,
        "gold_label": row["gt"],
        "source_row": row_number
    }


def convert(input_path: str, output_path: str, subset: str, limit: int | None = None) -> int:
    count = 0
    with open(input_path, "r", encoding="utf-8-sig", newline="") as source, \
         open(output_path, "w", encoding="utf-8") as target:
        reader = csv.DictReader(source)
        if not reader.fieldnames:
            raise ValueError("CSV has no header")
        for row_number, row in enumerate(reader, 1):
            if limit is not None and count >= limit:
                break
            item = normalize(row, subset, row_number)
            target.write(json.dumps(item, ensure_ascii=False) + "\n")
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Downloaded official PersonaEval CSV subset")
    parser.add_argument("--output", required=True, help="Output normalized JSONL")
    parser.add_argument("--subset", required=True, choices=["Drama", "Expertise", "Literary"])
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()
    n = convert(args.input, args.output, args.subset, args.limit)
    print(json.dumps({"converted": n, "subset": args.subset,
                      "evidence_stream": "BENCH", "model_invoked": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
