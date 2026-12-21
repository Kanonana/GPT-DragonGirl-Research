#!/usr/bin/env python3
"""Aggregate blinded ordinal ratings and compute two-rater quadratic weighted kappa."""
from __future__ import annotations
import argparse
import json
from collections import defaultdict
from pathlib import Path


def quadratic_weighted_kappa(a: list[int], b: list[int], categories: int = 5) -> float | None:
    if len(a) != len(b) or not a:
        return None
    observed = [[0 for _ in range(categories)] for _ in range(categories)]
    hist_a = [0] * categories
    hist_b = [0] * categories
    for x, y in zip(a, b):
        if not (1 <= x <= categories and 1 <= y <= categories):
            raise ValueError("Scores must be integers from 1 to 5")
        observed[x - 1][y - 1] += 1
        hist_a[x - 1] += 1
        hist_b[y - 1] += 1
    n = len(a)
    denominator = float((categories - 1) ** 2)
    observed_disagreement = 0.0
    expected_disagreement = 0.0
    for i in range(categories):
        for j in range(categories):
            weight = ((i - j) ** 2) / denominator
            observed_disagreement += weight * observed[i][j] / n
            expected_disagreement += weight * hist_a[i] * hist_b[j] / (n * n)
    if expected_disagreement == 0:
        return 1.0 if observed_disagreement == 0 else None
    return 1.0 - observed_disagreement / expected_disagreement


def aggregate(path: str) -> dict:
    ratings = defaultdict(dict)
    metadata = {}
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            required = {"record_id", "rater_id", "condition_id", "task_id", "construct", "score"}
            missing = required - set(row)
            if missing:
                raise ValueError(f"Line {line_no}: missing {sorted(missing)}")
            key = (row["record_id"], row["construct"])
            rater = row["rater_id"]
            if rater in ratings[key]:
                raise ValueError(f"Line {line_no}: duplicate rating for {key} by {rater}")
            score = row["score"]
            if score is not None and (not isinstance(score, int) or isinstance(score, bool) or not 1 <= score <= 5):
                raise ValueError(f"Line {line_no}: score must be integer 1..5 or null")
            ratings[key][rater] = score
            metadata[key] = {k: row[k] for k in ("condition_id", "task_id", "construct")}
    groups = defaultdict(list)
    agreement = defaultdict(lambda: {"a": [], "b": [], "complete_pairs": 0})
    agreement_skipped = 0
    for key, raters in ratings.items():
        meta = metadata[key]
        valid = [score for score in raters.values() if score is not None]
        if valid:
            groups[(meta["condition_id"], meta["task_id"], meta["construct"])].extend(valid)
        valid_raters = sorted((r, s) for r, s in raters.items() if s is not None)
        if len(valid_raters) == 2:
            pair = (meta["condition_id"], meta["task_id"], meta["construct"], valid_raters[0][0], valid_raters[1][0])
            agreement[pair]["a"].append(valid_raters[0][1])
            agreement[pair]["b"].append(valid_raters[1][1])
            agreement[pair]["complete_pairs"] += 1
        elif len(valid_raters) > 2:
            agreement_skipped += 1
    summary = []
    for (condition, task, construct), scores in sorted(groups.items()):
        pair_counts = [v["complete_pairs"] for k, v in agreement.items() if k[:3] == (condition, task, construct)]
        summary.append({
            "condition_id": condition,
            "task_id": task,
            "construct": construct,
            "n_ratings": len(scores),
            "mean_score": sum(scores) / len(scores),
            "median_score": sorted(scores)[len(scores) // 2] if len(scores) % 2 else (sorted(scores)[len(scores)//2 - 1] + sorted(scores)[len(scores)//2]) / 2,
            "two_rater_complete_pairs": sum(pair_counts),
            "rater_pair_count": sum(1 for k in agreement if k[:3] == (condition, task, construct))
        })
    pair_summaries = []
    for (condition, task, construct, rater_a, rater_b), pair in sorted(agreement.items()):
        pair_summaries.append({
            "condition_id": condition, "task_id": task, "construct": construct,
            "rater_a": rater_a, "rater_b": rater_b,
            "complete_pairs": pair["complete_pairs"],
            "quadratic_weighted_kappa": quadratic_weighted_kappa(pair["a"], pair["b"]) if pair["complete_pairs"] >= 2 else None
        })
    return {
        "rating_file": str(path),
        "rating_rows": sum(len(v) for v in ratings.values()),
        "unit": "record_id x construct",
        "summary": summary,
        "inter_rater_agreement_by_rater_pair": pair_summaries,
        "records_with_more_than_two_valid_raters_kappa_skipped": agreement_skipped,
        "limitations": [
            "Kappa is reported separately for each fixed rater pair and only with at least two complete record pairs.",
            "With exactly two raters per record, quadratic weighted Cohen kappa is used; records with more than two valid raters are excluded from this pairwise kappa calculation rather than arbitrarily selecting raters.",
            "Do not treat turns from the same conversation as independent observations.",
            "This script aggregates scores; it does not establish validity of the rubric."
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="JSONL human ratings")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    result = aggregate(args.input)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
