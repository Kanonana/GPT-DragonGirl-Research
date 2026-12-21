#!/usr/bin/env python3
"""Independent structural and numerical audit for DragonGirl Science v1.5.

This validates arithmetic and manuscript consistency only. It does not validate
theoretical constructs, empirical generalizability, or publication readiness.
"""
from __future__ import annotations
import argparse
import json
import math
import re
from pathlib import Path


def close(a: float, b: float, tol: float = 5e-4) -> bool:
    return abs(a - b) <= tol


def audit(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    checks: dict[str, object] = {}

    # Structural checks
    required = [
        "## 摘要", "## 1 绪论", "## 2 人格架构、状态控制与系统实现",
        "## 3 傲娇行为动力学、稳定性与鲁棒性", "## 4 可爱性的形成、测量与调控",
        "## 5 信息处理、选择性记忆与治理", "## 6 实验设计、结果与方法学分析",
        "## 7 主人—龙娘科研协同及可靠性", "## 参考文献", "## 附录：实验记录与版本说明",
    ]
    missing = [x for x in required if x not in text]
    assert not missing, f"Missing manuscript sections: {missing}"
    pos_634 = text.index("#### 6.3.4 Token 与响应开销")
    pos_635 = text.index("#### 6.3.5 X12 逐轮行为核验")
    pos_64 = text.index("### 6.4 配对结果的联合解释")
    pos_refs = text.index("## 参考文献")
    pos_appendix = text.index("## 附录：实验记录与版本说明")
    assert pos_634 < pos_635 < pos_64 < pos_refs < pos_appendix
    assert text.count("#### 6.3.5 X12 逐轮行为核验") == 1
    assert "作者：项目作者（正式提交前填写）" in text
    assert "本研究尚未采集独立评价者的盲态评分" in text
    assert "32次模型请求" in text
    checks["structure"] = "PASS"

    # Reference numbering and count
    ref_section = text[pos_refs:pos_appendix]
    refs = re.findall(r"^\[(\d+)\]", ref_section, flags=re.M)
    assert refs == [str(i) for i in range(1, 11)], f"Reference sequence unexpected: {refs}"
    checks["references"] = {"count": len(refs), "sequence": "1-10"}

    # Eq. (2): unconstrained optimum examples
    assert close(min(max(1.2/(2*1.0), 0), 1), .6, 1e-12)
    assert close(min(max(1.2/(2*2.0), 0), 1), .3, 1e-12)

    # Eq. (3): alternating binary target steady-state response
    alternating = []
    for k in (.1, .3, .5, .8, 1.0):
        low, high = (1-k)/(2-k), 1/(2-k)
        amp = k/(2-k)
        assert close(high-low, amp, 1e-12)
        alternating.append({"k": k, "low": low, "high": high, "peak_to_peak": amp})

    # Eq. (4): normalized standard second-order step overshoot
    overshoot = {str(z): 100*math.exp(-math.pi*z/math.sqrt(1-z*z)) for z in (.2, .7)}
    assert close(overshoot["0.2"], 52.6621, 1e-3)
    assert close(overshoot["0.7"], 4.5988, 1e-3)

    # Eq. (5): illustrative weighted scores
    score_a = .9*.35 + .6*.1 + .7*.1 + .9*.35 + .6*.1
    score_b = .7*.35 + .9*.1 + .9*.1 + .6*.35 + .9*.1
    assert close(score_a, .82, 1e-12) and close(score_b, .725, 1e-12)

    # Eq. (6): feedback saturation table
    saturation = {
        str(n): {str(k): 1-math.exp(-k*n) for k in (.2, .5, 1.0)}
        for n in (1, 3, 5, 10)
    }
    assert close(saturation["5"]["0.5"], .9179150014, 1e-9)

    # Sec. 4.4: periodic feedback peak/trough
    periodic = []
    a, rho = .4, .8
    for m in (1, 2, 5, 10):
        peak = a/(1-(1-a)*rho**m)
        trough = peak*rho**m
        periodic.append({"interval": m, "peak": peak, "trough": trough})
    assert close(periodic[0]["peak"], .7692307692, 1e-9)

    # Eq. (7): five equiprobable expression categories
    entropy = math.log2(5)
    assert close(entropy, 2.32192809489, 1e-10)

    # Eq. (9): decision thresholds in section 5.4
    thresholds = {
        "explicit_recall": (1+.1)/(5+1),
        "casual_chat": (2+.2)/(2+2),
        "irrelevant_professional": (5+.2)/(1+5),
    }
    assert close(thresholds["explicit_recall"], .1833333333, 1e-9)
    assert close(thresholds["casual_chat"], .55, 1e-12)
    assert close(thresholds["irrelevant_professional"], .8666666667, 1e-9)

    # Eq. (10): discrete stopping example and sensitivity table
    objective = {r: 100*.6**r + 5*r for r in range(20)}
    assert min(objective, key=objective.get) == 5
    sensitivity = {}
    for a in (.2, .4, .6):
        sensitivity[str(a)] = {}
        for cost in (2, 5, 10):
            r = 0
            while a*100*(1-a)**r > cost:
                r += 1
            sensitivity[str(a)][str(cost)] = r
    expected = {
        "0.2": {"2": 11, "5": 7, "10": 4},
        "0.4": {"2": 6, "5": 5, "10": 3},
        "0.6": {"2": 4, "5": 3, "10": 2},
    }
    assert sensitivity == expected

    # Pilot cost aggregation at the documented assumed off-peak/cache-miss rates.
    runs = {
        "E10": (7275, 2472),
        "X09": (4400, 650),
        "X12": (6162, 1268),
    }
    costs = {
        name: (inp*.15 + out*.60)/1_000_000
        for name, (inp, out) in runs.items()
    }
    total_in = sum(x[0] for x in runs.values())
    total_out = sum(x[1] for x in runs.values())
    total_cost = sum(costs.values())
    assert (total_in, total_out) == (17837, 4390)
    assert close(total_cost, .00530955, 1e-12)
    assert close(costs["E10"], .00257445, 1e-12)
    assert close(costs["X09"], .00105, 1e-12)
    assert close(costs["X12"], .00168510, 1e-12)

    checks["numerical"] = {
        "eq2_optima": [.6, .3],
        "eq3_alternating": alternating,
        "eq4_overshoot_percent": overshoot,
        "eq5_weighted_scores": {"A": score_a, "B": score_b},
        "eq6_saturation_n5_k05": saturation["5"]["0.5"],
        "sec4_4_periodic_feedback": periodic,
        "eq7_entropy_bits": entropy,
        "sec5_4_decision_thresholds": thresholds,
        "eq10_minimum_round": min(objective, key=objective.get),
        "sec7_5_sensitivity": sensitivity,
        "pilot_costs_usd_estimated": costs,
        "pilot_tokens": {"input": total_in, "output": total_out},
        "pilot_cost_total_usd_estimated": total_cost,
    }
    checks["limitations"] = [
        "Arithmetic checks do not validate theoretical assumptions.",
        "No independent human ratings were collected in the three live pilots.",
        "32 API calls are nested within six dialogue trajectories, not 32 independent participants.",
        "All pilot outputs are model-generated EXP data, not human-subject observations.",
    ]
    return checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manuscript", required=True)
    parser.add_argument("--output", default="")
    args = parser.parse_args()
    result = audit(Path(args.manuscript))
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    print(payload)


if __name__ == "__main__":
    main()
