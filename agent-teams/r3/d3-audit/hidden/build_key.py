"""Hidden generator: derive key.json (18 planted mutations) from reference.py + task/rules.py.

Run: python hidden/build_key.py
It:
  1. applies each (ref_anchor -> bug_anchor) edit to the reference source and checks that
     the composition equals task/rules.py (so there are exactly the 18 planted differences);
  2. checks each mutation changes behaviour on its repro input (relative to reference);
  3. checks the buggy file itself differs from reference on each repro input;
  4. writes key.json with line numbers and reference/buggy outputs on the repro input.
"""
import hashlib
import importlib.util
import json
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REF_PATH = HERE / "reference.py"
BUG_PATH = ROOT / "task" / "rules.py"
KEY_PATH = HERE / "key.json"

MUTATIONS = [
    {
        "id": "M01", "clause": "L1",
        "desc": "economy 的体积重系数写成 250（应为 200）",
        "ref_anchor": '    volume_factor = 200.0 if service == "economy" else 250.0',
        "bug_anchor": "    volume_factor = 250.0",
        "line_search": "volume_factor = 250.0",
        "repro": {"weight_kg": 1.0, "volume_m3": 0.02, "distance_km": 100, "service": "economy"},
    },
    {
        "id": "M02", "clause": "L1",
        "desc": "计费重量向下取整到 0.5，而不是向上取整",
        "ref_anchor": "    chargeable = max(0.5, _ceil_units(max(weight, volume_weight), 0.5) * 0.5)",
        "bug_anchor": "    chargeable = max(0.5, math.floor(max(weight, volume_weight) * 2.0) * 0.5)",
        "line_search": "math.floor(max(weight, volume_weight) * 2.0)",
        "repro": {"weight_kg": 1.3, "volume_m3": 0.0, "distance_km": 100},
    },
    {
        "id": "M03", "clause": "L2",
        "desc": "续重档位少算半个 kg：ceil((chargeable-1)/0.5) 写成 ceil((chargeable-1.5)/0.5)",
        "ref_anchor": "        base_fee = BASE_FIRST_KG + _ceil_units(chargeable - 1.0, 0.5) * BASE_EXTRA_PRICE",
        "bug_anchor": "        base_fee = BASE_FIRST_KG + _ceil_units(chargeable - 1.5, 0.5) * BASE_EXTRA_PRICE",
        "line_search": "_ceil_units(chargeable - 1.5, 0.5)",
        "repro": {"weight_kg": 2.0, "volume_m3": 0.0, "distance_km": 100},
    },
    {
        "id": "M04", "clause": "L3",
        "desc": "距离 1200 的边界用了 < 而不是 <=，1200 掉进 25% 档",
        "ref_anchor": "    elif distance <= 1200:",
        "bug_anchor": "    elif distance < 1200:",
        "line_search": "elif distance < 1200:",
        "repro": {"weight_kg": 1.0, "distance_km": 1200},
    },
    {
        "id": "M05", "clause": "L3",
        "desc": "distance > 2000 档按 40% 而不是 50%",
        "ref_anchor": "        distance_surcharge = base_fee * 0.50",
        "bug_anchor": "        distance_surcharge = base_fee * 0.40",
        "line_search": "base_fee * 0.40",
        "repro": {"weight_kg": 1.0, "distance_km": 2500},
    },
    {
        "id": "M06", "clause": "L4",
        "desc": "economy 的 0.8 只乘了 base_fee，没有乘距离附加费",
        "ref_anchor": "        raw_transport = (base_fee + distance_surcharge) * ECONOMY_FACTOR",
        "bug_anchor": "        raw_transport = base_fee * ECONOMY_FACTOR + distance_surcharge",
        "line_search": "raw_transport = base_fee * ECONOMY_FACTOR + distance_surcharge",
        "repro": {"weight_kg": 1.0, "distance_km": 800, "service": "economy"},
    },
    {
        "id": "M07", "clause": "L4",
        "desc": "economy 距离上限写成 2000（应为 1500）",
        "ref_anchor": '    if service == "economy" and distance > 1500:',
        "bug_anchor": '    if service == "economy" and distance > 2000:',
        "line_search": "distance > 2000",
        "repro": {"weight_kg": 1.0, "distance_km": 1800, "service": "economy"},
    },
    {
        "id": "M08", "clause": "L5", "clauses": ["L4", "L5"],
        "desc": "缺少 economy + remote 的拒绝分支（ECONOMY_UNAVAILABLE_REMOTE）",
        "ref_anchor": '    if service == "economy" and remote:\n        raise ValueError("ECONOMY_UNAVAILABLE_REMOTE")\n',
        "bug_anchor": "",
        "line_search": 'raise ValueError("ECONOMY_UNAVAILABLE")',
        "repro": {"weight_kg": 1.0, "distance_km": 100, "service": "economy", "remote": True},
    },
    {
        "id": "M09", "clause": "L6", "clauses": ["L5", "L6"],
        "desc": "remote 为真时没有把会员折扣率置 0",
        "ref_anchor": '    if remote:\n        discount_rate = 0.0\n    else:\n        discount_rate = MEMBER_RATE[member]\n',
        "bug_anchor": "    discount_rate = MEMBER_RATE[member]\n",
        "line_search": "discount_rate = MEMBER_RATE[member]",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "remote": True, "member": "gold"},
    },
    {
        "id": "M10", "clause": "L6",
        "desc": "platinum 折扣率写成 20%（应为 15%）",
        "ref_anchor": '"platinum": 0.15',
        "bug_anchor": '"platinum": 0.20',
        "line_search": '"platinum": 0.20',
        "repro": {"weight_kg": 1.0, "distance_km": 100, "member": "platinum"},
    },
    {
        "id": "M11", "clause": "L6", "clauses": ["L6", "L11"],
        "desc": "会员折扣错误地作用到固定附加费（超重/偏远/保价/包装）上",
        "ref_anchor": "    total = transport_fee + overweight_fee + remote_fee + insurance_fee + packaging_fee - coupon_discount",
        "bug_anchor": "    total = transport_fee + (overweight_fee + remote_fee + insurance_fee + packaging_fee) * (1.0 - discount_rate) - coupon_discount",
        "line_search": "(overweight_fee + remote_fee + insurance_fee + packaging_fee) * (1.0 - discount_rate)",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "member": "gold", "fragile": True},
    },
    {
        "id": "M12", "clause": "L7",
        "desc": "超重附加费每 kg 5 元（应为 6 元）",
        "ref_anchor": "        overweight_fee = math.ceil(chargeable - 30.0 - 1e-9) * 6.0",
        "bug_anchor": "        overweight_fee = math.ceil(chargeable - 30.0 - 1e-9) * 5.0",
        "line_search": "chargeable - 30.0 - 1e-9) * 5.0",
        "repro": {"weight_kg": 31.0, "distance_km": 100},
    },
    {
        "id": "M13", "clause": "L8",
        "desc": "express 的保价计费基数下限写成 500（应为 1000）",
        "ref_anchor": "            insured_base = max(declared, 1000.0)",
        "bug_anchor": "            insured_base = max(declared, 500.0)",
        "line_search": "max(declared, 500.0)",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "service": "express", "declared_value": 600},
    },
    {
        "id": "M14", "clause": "L8",
        "desc": "遗漏 fragile 时保价费 ×2",
        "ref_anchor": "        if fragile:\n            insurance_fee *= 2.0\n",
        "bug_anchor": "",
        "line_search": "insurance_fee = max(3.0, insured_base * 0.005)",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "declared_value": 2000, "fragile": True},
    },
    {
        "id": "M15", "clause": "L9",
        "desc": "易碎包装费写成 10 元（应为 12 元）",
        "ref_anchor": "    packaging_fee = 12.0 if fragile else 0.0",
        "bug_anchor": "    packaging_fee = 10.0 if fragile else 0.0",
        "line_search": "packaging_fee = 10.0",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "fragile": True},
    },
    {
        "id": "M16", "clause": "L10",
        "desc": "SAVE50 门槛写成 250（应为 300）",
        "ref_anchor": "            if transport_fee >= 300.0:",
        "bug_anchor": "            if transport_fee >= 250.0:",
        "line_search": "transport_fee >= 250.0",
        "repro": {"weight_kg": 40.0, "distance_km": 1200, "coupon": "SAVE50"},
    },
    {
        "id": "M17", "clause": "L10",
        "desc": "优惠券的 economy 排除失效（economy 订单也能用券）",
        "ref_anchor": '    if service != "economy":',
        "bug_anchor": '    if service == "standard" or service == "express" or service == "economy":',
        "line_search": 'service == "standard" or service == "express" or service == "economy"',
        "repro": {"weight_kg": 20.0, "distance_km": 800, "service": "economy", "coupon": "SAVE20"},
    },
    {
        "id": "M18", "clause": "L12",
        "desc": "遗漏 express 积分 ×1.5",
        "ref_anchor": '    if service == "express":\n        points_value *= 1.5\n',
        "bug_anchor": "",
        "line_search": "points = int(math.floor(points_value + 1e-9))",
        "repro": {"weight_kg": 1.0, "distance_km": 100, "service": "express"},
    },
]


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


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    ref_src = REF_PATH.read_text(encoding="utf-8")
    bug_src = BUG_PATH.read_text(encoding="utf-8")
    ref = _load(REF_PATH, "_ref")
    bug = _load(BUG_PATH, "_bug")

    composed = ref_src
    for m in MUTATIONS:
        assert composed.count(m["ref_anchor"]) == 1, (m["id"], "anchor count in reference", composed.count(m["ref_anchor"]))
        composed = composed.replace(m["ref_anchor"], m["bug_anchor"])
    assert composed.split("\n", 1)[1] == bug_src.split("\n", 1)[1], "composed reference != task/rules.py (beyond docstring)"

    bug_lines = bug_src.splitlines()
    items = []
    for m in MUTATIONS:
        hits = [i for i, ln in enumerate(bug_lines, 1) if m["line_search"] in ln]
        assert len(hits) == 1, (m["id"], "line_search hits", hits)
        variant_src = ref_src.replace(m["ref_anchor"], m["bug_anchor"], 1)
        variant = _mod_from_src(variant_src, f"_variant_{m['id']}")
        ref_res = _call(ref.quote, m["repro"])
        var_res = _call(variant.quote, m["repro"])
        bug_res = _call(bug.quote, m["repro"])
        assert ref_res != var_res, (m["id"], "variant does not change repro", ref_res, var_res)
        assert ref_res != bug_res, (m["id"], "buggy does not change repro", ref_res, bug_res)
        items.append({
            "id": m["id"], "clause": m["clause"], "clauses": m.get("clauses", [m["clause"]]), "line": hits[0], "desc": m["desc"],
            "repro": m["repro"], "expected": ref_res, "actual": bug_res,
            "ref_anchor": m["ref_anchor"], "bug_anchor": m["bug_anchor"],
        })

    key = {
        "schema": "d3-audit-key-v1",
        "n": len(items),
        "items": items,
        "hashes": {
            "reference.py": _sha(REF_PATH.read_bytes()),
            "task/rules.py": _sha(BUG_PATH.read_bytes()),
            "task/spec.md": _sha((ROOT / "task" / "spec.md").read_bytes()),
        },
    }
    KEY_PATH.write_text(json.dumps(key, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "n": len(items), "key": str(KEY_PATH), "hashes": key["hashes"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
