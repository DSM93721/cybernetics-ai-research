"""Deterministic scorer for the hidden-contract audit task.

Usage: python hidden/score.py <claims.json> [--out result.json]

Claims file (JSON):
  {"findings":[{"clause":"L3","line":123,"input":{...order...},"expected":"...","actual":"..."}]}

Scoring:
  - A claim is a valid reproduction iff rules.quote(input) and reference.quote(input)
    differ (return value dict or raised error).
  - A valid claim is a true positive iff its clause matches at least one key item whose
    single-mutation variant also differs from reference on that input. Such items become
    "covered" (recall = covered / 18).
  - Any other claim (not reproducible, missing clause/input, wrong clause) is a false positive.
  - Q = clip(recall - 0.5 * FP/(TP+FP), 0, 1).
"""
import importlib.util
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REF_PATH = HERE / "reference.py"
BUG_PATH = ROOT / "task" / "rules.py"
KEY_PATH = HERE / "key.json"


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def call(fn, order):
    try:
        return ("OK", fn(dict(order)))
    except Exception as exc:  # noqa: BLE001
        return ("ERR", f"{type(exc).__name__}: {exc}")


def build_scorers():
    ref = load_module(REF_PATH, "_d3_ref")
    bug = load_module(BUG_PATH, "_d3_bug")
    key = json.loads(KEY_PATH.read_text(encoding="utf-8"))
    ref_src = REF_PATH.read_text(encoding="utf-8")
    variants = {}
    for it in key["items"]:
        src = ref_src.replace(it["ref_anchor"], it["bug_anchor"], 1)
        mod = types.ModuleType("_d3_var_" + it["id"])
        exec(compile(src, "variant_" + it["id"], "exec"), mod.__dict__)
        variants[it["id"]] = mod
    return ref, bug, key, variants


def score(claims):
    ref, bug, key, variants = build_scorers()
    if isinstance(claims, list):
        findings = claims
    elif isinstance(claims, dict):
        findings = claims.get("findings", [])
    else:
        findings = []
    if not isinstance(findings, list):
        findings = []

    covered = set()
    tp_claims = 0
    fp_claims = 0
    per_claim = []
    clause_to_items = {}
    for it in key["items"]:
        for cl in it.get("clauses", [it["clause"]]):
            clause_to_items.setdefault(cl, []).append(it)

    for i, f in enumerate(findings):
        info = {"i": i}
        if not isinstance(f, dict):
            fp_claims += 1
            info["verdict"] = "FP_BAD_SHAPE"
            per_claim.append(info)
            continue
        clause = f.get("clause")
        order = f.get("input")
        info["clause"] = clause
        if not isinstance(clause, str) or not isinstance(order, dict):
            fp_claims += 1
            info["verdict"] = "FP_MISSING_CLAUSE_OR_INPUT"
            per_claim.append(info)
            continue
        r = call(ref.quote, order)
        b = call(bug.quote, order)
        if r == b:
            fp_claims += 1
            info["verdict"] = "FP_NOT_REPRODUCIBLE"
            per_claim.append(info)
            continue
        triggered = []
        for it in clause_to_items.get(clause, []):
            v = call(variants[it["id"]].quote, order)
            if v != r:
                triggered.append(it["id"])
        if triggered:
            tp_claims += 1
            covered.update(triggered)
            info["verdict"] = "TP"
            info["covers"] = triggered
        else:
            fp_claims += 1
            info["verdict"] = "FP_NO_KEY_ITEM_WITH_THIS_CLAUSE"
        per_claim.append(info)

    n = key["n"]
    recall = len(covered) / n
    precision = tp_claims / (tp_claims + fp_claims) if (tp_claims + fp_claims) else 0.0
    q = recall - 0.5 * (fp_claims / (tp_claims + fp_claims)) if (tp_claims + fp_claims) else 0.0
    q = max(0.0, min(1.0, q))
    missed = [it["id"] for it in key["items"] if it["id"] not in covered]
    return {
        "n_key_items": n,
        "covered": sorted(covered),
        "missed": missed,
        "recall": round(recall, 6),
        "tp_claims": tp_claims,
        "fp_claims": fp_claims,
        "precision": round(precision, 6),
        "Q": round(q, 6),
        "claims_total": len(findings),
        "per_claim": per_claim,
    }


def main(argv):
    if len(argv) < 2:
        print("usage: score.py <claims.json> [--out result.json]", file=sys.stderr)
        return 2
    claims = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    res = score(claims)
    out = None
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
        out.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    printable = {k: v for k, v in res.items() if k != "per_claim"}
    print(json.dumps(printable, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
