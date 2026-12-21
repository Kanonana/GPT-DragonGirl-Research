#!/usr/bin/env python3
"""Create blinded transcript packages and a separate condition-key file."""
from __future__ import annotations
import argparse
import hashlib
import json
import random
from pathlib import Path


def export_blinded(input_path: str, output_path: str, key_path: str, seed: int = 20261221) -> dict:
    records = []
    with open(input_path, encoding="utf-8") as source:
        for line_no, line in enumerate(source, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("evidence_stream") != "EXP" or record.get("empirical") is not True:
                raise ValueError(f"Line {line_no}: only empirical EXP records may be blinded for human rating")
            if not record.get("turns"):
                raise ValueError(f"Line {line_no}: missing turns")
            records.append(record)

    rng = random.Random(seed)
    rng.shuffle(records)
    blind_records, key_records = [], []
    seen = set()
    for index, record in enumerate(records, 1):
        raw = f"{seed}|{record['record_id']}|{index}".encode("utf-8")
        blind_id = "BL-" + hashlib.sha256(raw).hexdigest()[:12].upper()
        if blind_id in seen:
            raise RuntimeError("Blind ID collision")
        seen.add(blind_id)
        transcript = []
        for turn in record["turns"]:
            transcript.append({"role": "user", "text": turn["user_text"]})
            transcript.append({"role": "assistant", "text": turn["response_text"]})
        blind_records.append({
            "blind_id": blind_id,
            "task_id": record.get("task_id"),
            "transcript": transcript,
            "rating_constructs": record.get("constructs", []),
        })
        key_records.append({
            "blind_id": blind_id,
            "record_id": record["record_id"],
            "run_id": record.get("run_id"),
            "condition_id": record.get("condition_id"),
            "task_id": record.get("task_id"),
            "model_provider": record.get("model_provider"),
            "model_version": record.get("model_version"),
        })

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(key_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in blind_records),
        encoding="utf-8"
    )
    Path(key_path).write_text(json.dumps({
        "warning": "CONFIDENTIAL BLINDING KEY. Do not share with raters.",
        "seed": seed,
        "mapping": key_records
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"records": len(blind_records), "seed": seed, "blinded_output": output_path, "confidential_key": key_path}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--key", required=True)
    p.add_argument("--seed", type=int, default=20261221)
    args = p.parse_args()
    print(json.dumps(export_blinded(args.input, args.output, args.key, args.seed), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
