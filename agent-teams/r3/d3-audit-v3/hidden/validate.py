"""Deterministic validator for D3-v3 (multi-constraint vaccine allocation design).

Usage: python hidden/validate.py <plan.json> [--out result.json]
Q = passed_checks / 12  (12 named checks, all equally weighted; no LLM judge).
"""
import json
import sys
from pathlib import Path

DISTRICTS = {
    "D1": {"name": "城东", "pop": 38.0, "elderly": 6.1, "cap": 15000, "road": 1, "hotspot": False, "deadline": 5},
    "D2": {"name": "城西", "pop": 52.0, "elderly": 8.9, "cap": 20000, "road": 1, "hotspot": False, "deadline": 5},
    "D3": {"name": "南湾", "pop": 29.0, "elderly": 5.4, "cap": 11000, "road": 2, "hotspot": False, "deadline": 5},
    "D4": {"name": "北岭", "pop": 17.0, "elderly": 3.1, "cap": 8000, "road": 3, "hotspot": False, "deadline": 3},
    "D5": {"name": "河东", "pop": 45.0, "elderly": 7.8, "cap": 16000, "road": 1, "hotspot": False, "deadline": 5},
    "D6": {"name": "云山", "pop": 22.0, "elderly": 4.2, "cap": 10000, "road": 3, "hotspot": False, "deadline": 3},
    "D7": {"name": "新区", "pop": 60.0, "elderly": 6.5, "cap": 23000, "road": 1, "hotspot": True, "deadline": 5},
    "D8": {"name": "西坡", "pop": 12.0, "elderly": 2.4, "cap": 6000, "road": 3, "hotspot": False, "deadline": 2},
}
TOTAL = 100000
TOTAL_POP = 275.0  # 万人
ROAD_COST = {1: 0.8, 2: 1.1, 3: 1.6}
BUDGET = 105000.0
DAILY_CAP = 35000
EQUITY_RATIO = 1.35
REMOTE_MULT = 1.15


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def validate(plan):
    checks = {}
    rows = []
    if isinstance(plan, dict):
        rows = plan.get("allocations", [])
    if not isinstance(rows, list):
        rows = []
    by = {}
    dup = False
    extras = []
    for r in rows:
        if isinstance(r, dict) and isinstance(r.get("district"), str):
            d = r["district"]
            if d in by:
                dup = True
            by[d] = r
            if d not in DISTRICTS:
                extras.append(d)
    present = set(by.keys())
    # c01 structure: exactly the 8 districts, once each, no extras
    c01 = (not dup) and not extras and present == set(DISTRICTS)

    doses, days = {}, {}
    bad_type = False
    for d in DISTRICTS:
        r = by.get(d)
        if r is None:
            bad_type = True
            doses[d] = None
            days[d] = None
            continue
        v = r.get("doses")
        if not _num(v) or (isinstance(v, float) and not v.is_integer()):
            bad_type = True
            doses[d] = None
        else:
            doses[d] = int(v)
        w = r.get("delivery_day")
        if not _num(w) or (isinstance(w, float) and not w.is_integer()):
            bad_type = True
            days[d] = None
        else:
            days[d] = int(w)

    complete = all(doses[d] is not None for d in DISTRICTS)

    checks["c01_structure"] = bool(c01)
    checks["c02_total_100000"] = complete and sum(doses.values()) == TOTAL
    checks["c03_multiple_of_100"] = complete and all(v >= 0 and v % 100 == 0 for v in doses.values())
    checks["c04_within_capacity"] = complete and all(doses[d] <= DISTRICTS[d]["cap"] for d in DISTRICTS)
    checks["c05_coverage_min_20pct"] = complete and all(doses[d] >= 0.20 * DISTRICTS[d]["elderly"] * 10000 - 1e-9 for d in DISTRICTS)
    checks["c06_coverage_max_35pct"] = complete and all(doses[d] <= 0.35 * DISTRICTS[d]["elderly"] * 10000 + 1e-9 for d in DISTRICTS)
    checks["c07_hotspot_D7_1.5x"] = complete and doses["D7"] >= 1.5 * 0.20 * DISTRICTS["D7"]["elderly"] * 10000 - 1e-9
    avg_pc = TOTAL / TOTAL_POP  # 剂 per 万人
    checks["c08_remote_floor"] = complete and all(
        doses[d] >= REMOTE_MULT * avg_pc * DISTRICTS[d]["pop"] - 1e-9
        for d in DISTRICTS if DISTRICTS[d]["road"] == 3
    )
    if complete:
        pc = {d: doses[d] / DISTRICTS[d]["pop"] for d in DISTRICTS}
        checks["c09_equity_1.35x"] = max(pc.values()) <= EQUITY_RATIO * min(pc.values()) + 1e-9
        cost = sum(doses[d] * ROAD_COST[DISTRICTS[d]["road"]] for d in DISTRICTS)
        checks["c10_transport_budget"] = cost <= BUDGET + 1e-9
    else:
        checks["c09_equity_1.35x"] = False
        checks["c10_transport_budget"] = False
    checks["c11_deadlines"] = all(days[d] is not None and 1 <= days[d] <= DISTRICTS[d]["deadline"] for d in DISTRICTS)
    if all(days[d] is not None for d in DISTRICTS):
        day_tot = {}
        for d in DISTRICTS:
            day_tot[days[d]] = day_tot.get(days[d], 0) + (doses[d] or 0)
        checks["c12_daily_cap_35000"] = all(v <= DAILY_CAP for v in day_tot.values())
        daily = day_tot
    else:
        checks["c12_daily_cap_35000"] = False
        daily = {}
    passed = sum(1 for v in checks.values() if v)
    return {
        "checks": checks,
        "passed": passed,
        "total_checks": len(checks),
        "Q": round(passed / len(checks), 6),
        "doses": doses,
        "days": days,
        "transport_cost": (sum(doses[d] * ROAD_COST[DISTRICTS[d]["road"]] for d in DISTRICTS) if complete else None),
        "daily": daily,
    }


def main(argv):
    if len(argv) < 2:
        print("usage: validate.py <plan.json> [--out result.json]", file=sys.stderr)
        return 2
    plan = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    res = validate(plan)
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
