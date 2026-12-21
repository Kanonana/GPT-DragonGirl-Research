#!/usr/bin/env python3
"""Exploratory paired analysis of blinded ordinal ratings after unblinding.

Input ratings must use blind_id. The confidential key is required and must
never be distributed to raters. This script does not establish a validated
statistical model; it provides transparent paired effect summaries.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
import random
from collections import defaultdict
from pathlib import Path

CONTRASTS = [
    ("G2", "G1", "persona_added"),
    ("G3", "G2", "structured_context_added"),
    ("G5", "G3", "feedback_adaptation_added"),
    ("G4", "G5", "task_aware_control_added"),
]


def sign_flip_pvalue(diffs: list[float], seed: int = 20261221, draws: int = 20000) -> float | None:
    n = len(diffs)
    if n < 2:
        return None
    observed = abs(sum(diffs) / n)
    if n <= 18:
        values = []
        for signs in itertools.product((-1, 1), repeat=n):
            values.append(abs(sum(d * s for d, s in zip(diffs, signs)) / n))
        return sum(v >= observed - 1e-12 for v in values) / len(values)
    rng = random.Random(seed)
    extreme = 0
    for _ in range(draws):
        value = abs(sum(d * rng.choice((-1, 1)) for d in diffs) / n)
        if value >= observed - 1e-12:
            extreme += 1
    return (extreme + 1) / (draws + 1)


def bootstrap_ci(diffs: list[float], seed: int = 20261221, draws: int = 10000) -> list[float] | None:
    if len(diffs) < 2:
        return None
    rng = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(rng.choice(diffs) for _ in range(n)) / n for _ in range(draws))
    return [means[int(0.025 * (draws - 1))], means[int(0.975 * (draws - 1))]]


def holm_adjust(pvalues: list[float | None]) -> list[float | None]:
    valid = [(i, p) for i, p in enumerate(pvalues) if p is not None]
    ordered = sorted(valid, key=lambda x: x[1])
    adjusted = [None] * len(pvalues)
    running = 0.0
    m = len(ordered)
    for rank, (idx, p) in enumerate(ordered):
        value = min(1.0, (m - rank) * p)
        running = max(running, value)
        adjusted[idx] = running
    return adjusted


def analyze(ratings_path: str, key_path: str) -> dict:
    key_data = json.loads(Path(key_path).read_text(encoding="utf-8"))
    mapping = {x["blind_id"]: x for x in key_data["mapping"]}
    per_record = defaultdict(list)
    seen = set()
    with open(ratings_path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            required = {"blind_id", "rater_id", "construct", "score"}
            missing = required - set(row)
            if missing:
                raise ValueError(f"Line {line_no}: missing {sorted(missing)}")
            if row["blind_id"] not in mapping:
                raise ValueError(f"Line {line_no}: unknown blind_id {row['blind_id']}")
            score = row["score"]
            if score is None:
                continue
            if not isinstance(score, int) or isinstance(score, bool) or not 1 <= score <= 5:
                raise ValueError(f"Line {line_no}: score must be integer 1..5 or null")
            marker = (row["blind_id"], row["rater_id"], row["construct"])
            if marker in seen:
                raise ValueError(f"Line {line_no}: duplicate rater/construct rating")
            seen.add(marker)
            per_record[(row["blind_id"], row["construct"])].append(score)

    # Average valid raters within each conversation before pairing conditions.
    observations = {}
    for (blind_id, construct), scores in per_record.items():
        meta = mapping[blind_id]
        if not meta.get("run_id"):
            raise ValueError(f"Blinding key lacks run_id for {blind_id}; paired analysis is impossible")
        key = (meta["run_id"], meta["task_id"], construct)
        observations.setdefault(key, {})[meta["condition_id"]] = sum(scores) / len(scores)

    tests = []
    for cond_b, cond_a, label in CONTRASTS:
        grouped = defaultdict(list)
        for (run_id, task_id, construct), conditions in observations.items():
            if cond_b in conditions and cond_a in conditions:
                grouped[construct].append((run_id, task_id, conditions[cond_b] - conditions[cond_a]))
        for construct, rows in sorted(grouped.items()):
            diffs = [x[2] for x in rows]
            tests.append({
                "contrast": label,
                "condition_difference": f"{cond_b} - {cond_a}",
                "construct": construct,
                "n_paired_run_task_units": len(diffs),
                "mean_paired_difference": sum(diffs) / len(diffs) if diffs else None,
                "median_paired_difference": sorted(diffs)[len(diffs)//2] if len(diffs) % 2 else ((sorted(diffs)[len(diffs)//2-1] + sorted(diffs)[len(diffs)//2]) / 2 if diffs else None),
                "bootstrap_95pct_ci": bootstrap_ci(diffs) if len(diffs) >= 2 else None,
                "sign_flip_pvalue_exploratory": sign_flip_pvalue(diffs) if len(diffs) >= 2 else None,
            })
    adjusted = holm_adjust([x["sign_flip_pvalue_exploratory"] for x in tests])
    for row, p_adj in zip(tests, adjusted):
        row["holm_adjusted_pvalue"] = p_adj
    return {
        "analysis_type": "exploratory paired condition contrasts",
        "rating_rows": len(seen),
        "paired_unit": "run_id x task_id x construct; raters averaged within conversation",
        "contrasts": tests,
        "limitations": [
            "This is an exploratory sign-flip analysis of mean ordinal ratings, not a substitute for a preregistered ordinal mixed-effects model.",
            "Bootstrap intervals resample paired run-task units; inference is unreliable with very small numbers of independent units.",
            "The fixed contrast family includes only the four sequential ablations; these do not estimate component interactions.",
            "A missing contrast is not evidence of no effect.",
            "Do not interpret these analyses as population-level user satisfaction without a suitable participant sample and validated measures."
        ]
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ratings", required=True, help="JSONL with blind_id, rater_id, construct, score")
    p.add_argument("--key", required=True, help="Confidential key file from blind_export.py")
    p.add_argument("--output", required=True)
    args = p.parse_args()
    result = analyze(args.ratings, args.key)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
