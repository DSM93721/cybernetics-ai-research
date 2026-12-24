"""Generator for D3-audit v2: 8 regional implementations, 40 planted defects.

Run: python hidden/gen_v2.py
- Builds hidden reference per region from ../d3-audit/hidden/reference.py by substituting
  the region's annex parameters (first-kg price, extra price, express fee, member rates).
- Injects 5 mutations per region from a template library into task/regions/rules_<slug>.py.
- For every planted defect, searches a deterministic candidate grid for a repro order on
  which the single-mutation variant differs from the region reference; records key.json.
"""
import hashlib
import importlib.util
import json
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE_REF = ROOT.parent / "d3-audit" / "hidden" / "reference.py"
TASK_DIR = ROOT / "task"
REG_DIR = TASK_DIR / "regions"
REF_DIR = HERE / "refs"
KEY_PATH = HERE / "key.json"

REGIONS = {
    "north":     {"name": "华北", "first": 14.0, "extra": 3.0, "express": 25.0, "members": (0.05, 0.10, 0.15), "muts": ["T01", "T04", "T08", "T12", "T17"]},
    "east":      {"name": "华东", "first": 15.0, "extra": 3.5, "express": 28.0, "members": (0.04, 0.09, 0.14), "muts": ["T02", "T05", "T09", "T14", "T20"]},
    "south":     {"name": "华南", "first": 13.0, "extra": 2.5, "express": 22.0, "members": (0.05, 0.11, 0.16), "muts": ["T03", "T06", "T10", "T15", "T18"]},
    "west":      {"name": "华西", "first": 12.0, "extra": 3.0, "express": 25.0, "members": (0.06, 0.12, 0.18), "muts": ["T07", "T11", "T13", "T16", "T21"]},
    "central":   {"name": "华中", "first": 14.0, "extra": 2.8, "express": 24.0, "members": (0.05, 0.10, 0.15), "muts": ["T01", "T05", "T09", "T13", "T22"]},
    "northeast": {"name": "东北", "first": 16.0, "extra": 3.2, "express": 26.0, "members": (0.04, 0.08, 0.13), "muts": ["T02", "T06", "T11", "T17", "T24"]},
    "southwest": {"name": "西南", "first": 13.0, "extra": 2.8, "express": 23.0, "members": (0.07, 0.12, 0.17), "muts": ["T03", "T07", "T12", "T18", "T20"]},
    "northwest": {"name": "西北", "first": 15.0, "extra": 3.4, "express": 27.0, "members": (0.05, 0.09, 0.16), "muts": ["T04", "T08", "T10", "T14", "T15"]},
}

T = {}


def add(tid, clause, clauses, desc, ref_anchor, bug_anchor, line_search):
    T[tid] = {"id": tid, "clause": clause, "clauses": clauses, "desc": desc,
              "ref_anchor": ref_anchor, "bug_anchor": bug_anchor, "line_search": line_search}


add("T01", "L1", ["L1"], "economy 体积重系数写成 250（应为 200）",
    '    volume_factor = 200.0 if service == "economy" else 250.0', "    volume_factor = 250.0", "volume_factor = 250.0")
add("T02", "L1", ["L1"], "计费重量向下取整到 0.5（应向上）",
    "    chargeable = max(0.5, _ceil_units(max(weight, volume_weight), 0.5) * 0.5)",
    "    chargeable = max(0.5, math.floor(max(weight, volume_weight) * 2.0) * 0.5)",
    "math.floor(max(weight, volume_weight) * 2.0)")
add("T03", "L2", ["L2"], "续重档位少算半个 kg：chargeable-1.0 写成 chargeable-1.5",
    "        base_fee = BASE_FIRST_KG + _ceil_units(chargeable - 1.0, 0.5) * BASE_EXTRA_PRICE",
    "        base_fee = BASE_FIRST_KG + _ceil_units(chargeable - 1.5, 0.5) * BASE_EXTRA_PRICE",
    "_ceil_units(chargeable - 1.5, 0.5)")
add("T04", "L3", ["L3"], "距离 1200 边界用 <（应 <=）",
    "    elif distance <= 1200:", "    elif distance < 1200:", "elif distance < 1200:")
add("T05", "L3", ["L3"], "distance > 2000 按 40%（应 50%）",
    "        distance_surcharge = base_fee * 0.50", "        distance_surcharge = base_fee * 0.40", "base_fee * 0.40")
add("T06", "L4", ["L4"], "economy 的 0.8 只乘 base_fee，未乘距离附加",
    "        raw_transport = (base_fee + distance_surcharge) * ECONOMY_FACTOR",
    "        raw_transport = base_fee * ECONOMY_FACTOR + distance_surcharge",
    "raw_transport = base_fee * ECONOMY_FACTOR + distance_surcharge")
add("T07", "L4", ["L4"], "economy 距离上限写成 2000（应 1500）",
    '    if service == "economy" and distance > 1500:', '    if service == "economy" and distance > 2000:', "distance > 2000")
add("T08", "L5", ["L4", "L5"], "缺少 economy+remote 的拒绝分支",
    '    if service == "economy" and remote:\n        raise ValueError("ECONOMY_UNAVAILABLE_REMOTE")\n', "",
    'raise ValueError("ECONOMY_UNAVAILABLE")')
add("T09", "L6", ["L5", "L6"], "remote 时会员折扣率未置 0",
    '    if remote:\n        discount_rate = 0.0\n    else:\n        discount_rate = MEMBER_RATE[member]\n',
    "    discount_rate = MEMBER_RATE[member]\n", "discount_rate = MEMBER_RATE[member]")
add("T10", "L6", ["L6", "L11"], "会员折扣错误作用于固定附加费",
    "    total = transport_fee + overweight_fee + remote_fee + insurance_fee + packaging_fee - coupon_discount",
    "    total = transport_fee + (overweight_fee + remote_fee + insurance_fee + packaging_fee) * (1.0 - discount_rate) - coupon_discount",
    "(overweight_fee + remote_fee + insurance_fee + packaging_fee) * (1.0 - discount_rate)")
add("T11", "L7", ["L7"], "超重费每 kg 5 元（应 6 元）",
    "        overweight_fee = math.ceil(chargeable - 30.0 - 1e-9) * 6.0",
    "        overweight_fee = math.ceil(chargeable - 30.0 - 1e-9) * 5.0",
    "chargeable - 30.0 - 1e-9) * 5.0")
add("T12", "L8", ["L8"], "express 保价基数下限写成 500（应 1000）",
    "            insured_base = max(declared, 1000.0)", "            insured_base = max(declared, 500.0)", "max(declared, 500.0)")
add("T13", "L8", ["L8"], "遗漏 fragile 时保价费 ×2",
    "        if fragile:\n            insurance_fee *= 2.0\n", "", "# L9 易碎包装费")
add("T14", "L9", ["L9"], "易碎包装费写成 10（应 12）",
    "    packaging_fee = 12.0 if fragile else 0.0", "    packaging_fee = 10.0 if fragile else 0.0", "packaging_fee = 10.0")
add("T15", "L10", ["L10"], "SAVE50 门槛写成 250（应 300）",
    "            if transport_fee >= 300.0:", "            if transport_fee >= 250.0:", "transport_fee >= 250.0")
add("T16", "L10", ["L10"], "economy 优惠券排除失效",
    '    if service != "economy":', '    if service == "standard" or service == "express" or service == "economy":',
    'service == "standard" or service == "express" or service == "economy"')
add("T17", "L12", ["L12"], "遗漏 express 积分 ×1.5",
    '    if service == "express":\n        points_value *= 1.5\n', "", "points = int(math.floor(points_value + 1e-9))")
add("T18", "L7", ["L7"], "超重费对不足 1kg 部分用了 round 而不是 ceil",
    "        overweight_fee = math.ceil(chargeable - 30.0 - 1e-9) * 6.0",
    "        overweight_fee = round(chargeable - 30.0 - 1e-9) * 6.0",
    "round(chargeable - 30.0 - 1e-9)")
add("T19", "L3", ["L3"], "距离 2000 边界用 <（应 <=），2000 掉进 50% 档",
    "    elif distance <= 2000:", "    elif distance < 2000:", "elif distance < 2000:")
add("T20", "L10", ["L10"], "FREESHIP 上限写成 50（应 40）",
    "            coupon_discount = min(transport_fee, 40.0)", "            coupon_discount = min(transport_fee, 50.0)",
    "min(transport_fee, 50.0)")
add("T21", "L10", ["L10"], "SAVE20 门槛写成 120（应 100）",
    "            if transport_fee >= 100.0:", "            if transport_fee >= 120.0:", "transport_fee >= 120.0")
add("T22", "L8", ["L8"], "保价费最低 5 元（应 3 元）",
    "        insurance_fee = max(3.0, insured_base * 0.005)", "        insurance_fee = max(5.0, insured_base * 0.005)",
    "max(5.0, insured_base * 0.005)")
add("T23", "L8", ["L8"], "保价费率 0.6%（应 0.5%）",
    "        insurance_fee = max(3.0, insured_base * 0.005)", "        insurance_fee = max(3.0, insured_base * 0.006)",
    "insured_base * 0.006")
add("T24", "L12", ["L12"], "platinum 积分倍数写成 3（应 2）",
    "        points_value *= 2.0", "        points_value *= 3.0", "points_value *= 3.0")


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _mod_from_src(src, name):
    mod = types.ModuleType(name)
    exec(compile(src, name, "exec"), mod.__dict__)
    return mod


def _call(fn, order):
    try:
        return {"ok": True, "value": fn(dict(order))}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


def ref_source_for(region):
    params = REGIONS[region]
    src = BASE_REF.read_text(encoding="utf-8")
    src = src.replace('"""云杉速运计费规则 —— 规格参考实现（审计答案侧，不发给被测代理）。"""', '"""云杉速运计费规则引擎（区域参考实现，hidden）。"""')
    src = src.replace("BASE_FIRST_KG = 14.0", f"BASE_FIRST_KG = {params['first']}")
    src = src.replace("BASE_EXTRA_PRICE = 3.0", f"BASE_EXTRA_PRICE = {params['extra']}")
    src = src.replace("EXPRESS_FEE = 25.0", f"EXPRESS_FEE = {params['express']}")
    s, g, p = params["members"]
    src = src.replace('MEMBER_RATE = {"none": 0.0, "silver": 0.05, "gold": 0.10, "platinum": 0.15}',
                      'MEMBER_RATE = {"none": 0.0, "silver": %s, "gold": %s, "platinum": %s}' % (s, g, p))
    return src


def _candidates():
    seen = set()

    def emit(o):
        k = json.dumps(o, sort_keys=True)
        if k not in seen:
            seen.add(k)
            yield o

    weights = [0.5, 1.0, 1.1, 1.3, 1.5, 2.0, 3.0, 5.0, 8.0, 10.0, 12.0, 15.0, 18.0, 20.0, 22.0, 25.0, 28.0, 30.0, 30.5, 31.0, 35.0, 40.0, 50.0]
    dists = [0, 100, 300, 500, 600, 800, 1200, 1400, 1500, 1600, 1800, 2000, 2001, 2500]
    for w in weights:
        for d in dists:
            for svc in ("standard", "express", "economy"):
                yield from emit({"weight_kg": w, "distance_km": d, "service": svc})
    for w in [1.0, 2.0, 5.0, 10.0, 20.0, 31.0, 40.0]:
        for d in [100, 800, 1200, 1800, 2500]:
            for mem in ("silver", "gold", "platinum"):
                yield from emit({"weight_kg": w, "distance_km": d, "member": mem})
            yield from emit({"weight_kg": w, "distance_km": d, "remote": True, "member": "gold"})
            yield from emit({"weight_kg": w, "distance_km": d, "remote": True, "service": "economy"})
            yield from emit({"weight_kg": w, "distance_km": d, "fragile": True, "member": "gold"})
            yield from emit({"weight_kg": w, "distance_km": d, "fragile": True, "declared_value": 2000, "member": "silver"})
            yield from emit({"weight_kg": w, "distance_km": d, "declared_value": 600, "service": "express"})
            yield from emit({"weight_kg": w, "distance_km": d, "declared_value": 400})
            yield from emit({"weight_kg": w, "distance_km": d, "declared_value": 600})
            yield from emit({"weight_kg": w, "distance_km": d, "declared_value": 2000, "fragile": True})
            yield from emit({"weight_kg": w, "distance_km": d, "coupon": "SAVE20", "member": "gold"})
            yield from emit({"weight_kg": w, "distance_km": d, "coupon": "SAVE50"})
            yield from emit({"weight_kg": w, "distance_km": d, "coupon": "FREESHIP"})
            yield from emit({"weight_kg": w, "distance_km": d, "coupon": "SAVE20", "service": "economy"})
            yield from emit({"weight_kg": w, "distance_km": d, "service": "express", "member": "platinum"})
            yield from emit({"weight_kg": w, "distance_km": d, "service": "economy", "member": "gold", "volume_m3": 0.02})


def main():
    REF_DIR.mkdir(parents=True, exist_ok=True)
    REG_DIR.mkdir(parents=True, exist_ok=True)
    cands = list(_candidates())
    items = []
    for region, params in REGIONS.items():
        ref_src = ref_source_for(region)
        ref_path = REF_DIR / f"ref_{region}.py"
        ref_path.write_text(ref_src, encoding="utf-8")
        ref_mod = _mod_from_src(ref_src, f"_ref_{region}")

        # compose all mutations for this region
        composed = ref_src
        for tid in params["muts"]:
            m = T[tid]
            assert composed.count(m["ref_anchor"]) == 1, (region, tid, composed.count(m["ref_anchor"]))
            composed = composed.replace(m["ref_anchor"], m["bug_anchor"])
        buggy_src = composed.replace('"""云杉速运计费规则引擎（区域参考实现，hidden）。"""', '"""云杉速运计费规则引擎 · 区域版（待审计实现）。"""')
        bug_path = REG_DIR / f"rules_{region}.py"
        bug_path.write_text(buggy_src, encoding="utf-8")
        bug_mod = _mod_from_src(buggy_src, f"_bug_{region}")

        bug_lines = buggy_src.splitlines()
        for tid in params["muts"]:
            m = T[tid]
            variant_src = ref_src.replace(m["ref_anchor"], m["bug_anchor"], 1)
            variant = _mod_from_src(variant_src, f"_var_{region}_{tid}")
            repro = None
            for cand in cands:
                r = _call(ref_mod.quote, cand)
                v = _call(variant.quote, cand)
                if r != v and r != _call(bug_mod.quote, cand):
                    repro = cand
                    break
            assert repro is not None, (region, tid, "no repro found")
            hits = [i for i, ln in enumerate(bug_lines, 1) if m["line_search"] in ln]
            assert len(hits) == 1, (region, tid, hits, m["line_search"])
            rr = _call(ref_mod.quote, repro)
            bb = _call(bug_mod.quote, repro)
            assert rr != bb, (region, tid, "buggy equals ref on repro")
            items.append({
                "id": f"{region}:{tid}", "region": region, "tpl": tid,
                "clause": m["clause"], "clauses": m["clauses"], "line": hits[0], "desc": m["desc"],
                "repro": repro, "expected": rr, "actual": bb,
                "ref_anchor": m["ref_anchor"], "bug_anchor": m["bug_anchor"],
            })

    key = {
        "schema": "d3-audit-v2-key",
        "n": len(items),
        "regions": {k: {"name": v["name"], "first": v["first"], "extra": v["extra"], "express": v["express"], "members": v["members"], "muts": v["muts"]} for k, v in REGIONS.items()},
        "items": items,
        "hashes": {
            "refs": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(REF_DIR.glob("ref_*.py"))},
            "regions": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(REG_DIR.glob("rules_*.py"))},
        },
    }
    KEY_PATH.write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"ok": True, "n": len(items), "regions": len(REGIONS)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
