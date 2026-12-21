#!/usr/bin/env python3
"""Score predictions against PersonaEval gold labels; no subjective-quality claims."""
from __future__ import annotations
import argparse, json
from pathlib import Path


def score(gold_path: str, pred_path: str) -> dict:
    gold = {}
    with open(gold_path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                gold[row["record_id"]] = row["gold_label"]
    predictions = {}
    with open(pred_path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                rid = row["record_id"]
                if rid in predictions:
                    raise ValueError(f"Duplicate prediction record_id: {rid}")
                predictions[rid] = row.get("prediction")
    matched = sorted(set(gold) & set(predictions))
    correct = sum(str(predictions[k]).strip() == str(gold[k]).strip() for k in matched)
    missing = sorted(set(gold) - set(predictions))
    extra = sorted(set(predictions) - set(gold))
    return {
        "metric": "exact_match_accuracy",
        "construct": "role_identification",
        "evidence_stream": "BENCH",
        "gold_records": len(gold),
        "prediction_records": len(predictions),
        "matched_records": len(matched),
        "correct": correct,
        "accuracy_on_matched": (correct / len(matched)) if matched else None,
        "coverage": (len(matched) / len(gold)) if gold else None,
        "missing_predictions": len(missing),
        "unknown_prediction_ids": len(extra),
        "warning": "This score measures role identification only, not persona quality, user satisfaction, or perceived cuteness."
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gold", required=True)
    p.add_argument("--predictions", required=True)
    p.add_argument("--output", required=True)
    a = p.parse_args()
    result = score(a.gold, a.predictions)
    Path(a.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
