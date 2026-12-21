#!/usr/bin/env python3
"""Recompute numerical examples reported in DragonGirl_Science_v1.3.md.

This script checks arithmetic only. It does not validate the conceptual models
or provide empirical evidence for their assumptions.
"""
from __future__ import annotations
import json
import math


def close(a: float, b: float, tol: float = 5e-4) -> bool:
    return abs(a - b) <= tol


def main() -> None:
    rows = {}
    # Eq. (3): alternating 0/1 target, steady-state low/high and peak-to-peak.
    rows["eq3_alternating_feedback"] = []
    for k in (0.1, 0.3, 0.5, 0.8, 1.0):
        low = (1-k)/(2-k)
        high = 1/(2-k)
        amp = k/(2-k)
        assert close(high-low, amp, 1e-10)
        rows["eq3_alternating_feedback"].append(
            {"k": k, "low": low, "high": high, "peak_to_peak": amp}
        )

    # Eq. (4): standard second-order unit-step overshoot.
    rows["eq4_overshoot_percent"] = {
        str(z): 100*math.exp(-math.pi*z/math.sqrt(1-z*z))
        for z in (0.2, 0.7)
    }
    assert close(rows["eq4_overshoot_percent"]["0.2"], 52.6621, 1e-3)
    assert close(rows["eq4_overshoot_percent"]["0.7"], 4.5988, 1e-3)

    # Eq. (5): two illustrative weighted scores.
    rows["eq5_weighted_scores"] = {
        "strategy_A": 0.9*.35 + 0.6*.1 + 0.7*.1 + 0.9*.35 + 0.6*.1,
        "strategy_B": 0.7*.35 + 0.9*.1 + 0.9*.1 + 0.6*.35 + 0.9*.1,
    }
    assert close(rows["eq5_weighted_scores"]["strategy_A"], .82, 1e-10)
    assert close(rows["eq5_weighted_scores"]["strategy_B"], .725, 1e-10)

    # Eq. (6): saturation table.
    rows["eq6_saturation"] = {
        str(n): {str(k): 1-math.exp(-k*n) for k in (.2, .5, 1.0)}
        for n in (1, 3, 5, 10)
    }

    # Eq. (4.4): periodic feedback peak and pre-feedback trough.
    rows["eq4_4_periodic_feedback"] = []
    a, rho = .4, .8
    for m in (1, 2, 5, 10):
        peak = a/(1-(1-a)*rho**m)
        trough = peak*rho**m
        rows["eq4_4_periodic_feedback"].append(
            {"interval": m, "peak": peak, "trough": trough}
        )

    # Sec. 7.2: J(r)=100*(.6**r)+5*r; minimum at r=5.
    objective = {r: 100*.6**r + 5*r for r in range(15)}
    rows["sec7_2_objective"] = objective
    assert min(objective, key=objective.get) == 5

    # Sec. 6: independently aggregate run manifests/audits.
    runs = {
        "E10": {"input": 7275, "output": 2472},
        "X09": {"input": 4400, "output": 650},
        "X12": {"input": 6162, "output": 1268},
    }
    price_in, price_out = .15, .60  # USD per million tokens, cache-miss estimate
    for item in runs.values():
        item["estimated_usd"] = (
            item["input"]*price_in + item["output"]*price_out
        ) / 1_000_000
    total_in = sum(x["input"] for x in runs.values())
    total_out = sum(x["output"] for x in runs.values())
    total_usd = sum(x["estimated_usd"] for x in runs.values())
    assert (total_in, total_out) == (17837, 4390)
    rows["pilot_token_costs"] = {
        "runs": runs,
        "total_input": total_in,
        "total_output": total_out,
        "estimated_total_usd": total_usd,
        "G2": {"input": 7918, "output": 2251,
               "estimated_usd": (7918*price_in+2251*price_out)/1_000_000},
        "G3": {"input": 9919, "output": 2139,
               "estimated_usd": (9919*price_in+2139*price_out)/1_000_000},
    }
    assert close(total_usd, .00530955, 1e-10)
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
