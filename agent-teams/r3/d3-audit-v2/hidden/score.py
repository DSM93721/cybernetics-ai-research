"""Deterministic scorer for D3-audit-v2 (8 regions, 40 planted defects).

Usage: python hidden/score.py <claims.json> [--out result.json]
claims: {"findings":[{"region":"north","clause":"L3","line":63,"input":{...order...}}]}
"""
import importlib.util
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KEY_PATH = HERE / "key.json"
REF_DIR = HERE / "refs"
REG_DIR = ROOT / "task" / "regions"


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mod_from_src(src, name):
    mod = types.ModuleType(name)
    exec(compile(src, name, "exec"), mod.__dict__)
    return mod


def call(fn, order):
    try:
        return ("OK", fn(dict(order)))
    except Exception as exc:  # noqa: BLE001
        return ("ERR", f"{type(exc).__name__}: {exc}")


class Scorer:
    def __init__(self):
        self.key = json.loads(KEY_PATH.read_text(encoding="utf-8"))
        self.refs, self.bugs, self.variants = {}, {}, {}
        for region in self.key["regions"]:
            ref_src = (REF_DIR / f"ref_{region}.py").read_text(encoding="utf-8")
            self.refs[region] = mod_from_src(ref_src, "_v2_ref_" + region)
            self.bugs[region] = load_module(REG_DIR / f"rules_{region}.py", "_v2_bug_" + region)
        for it in self.key["items"]:
            region = it["region"]
            src = (REF_DIR / f"ref_{region}.py").read_text(encoding="utf-8")
            assert src.count(it["ref_anchor"]) == 1, (it["id"], "anchor count")
            src = src.replace(it["ref_anchor"], it["bug_anchor"], 1)
            self.variants[it["id"]] = mod_from_src(src, "_v2_var_" + it["id"].replace(":", "_"))
        self.by_region = {}
        for it in self.key["items"]:
            self.by_region.setdefault(it["region"], []).append(it)

    def score(self, claims):
        if isinstance(claims, dict):
            findings = claims.get("findings", [])
        elif isinstance(claims, list):
            findings = claims
        else:
            findings = []
        if not isinstance(findings, list):
            findings = []
        covered = set()
        tp = fp = 0
        per_claim = []
        for i, f in enumerate(findings):
            info = {"i": i}
            if not isinstance(f, dict):
                fp += 1
                info["verdict"] = "FP_BAD_SHAPE"
                per_claim.append(info)
                continue
            region = f.get("region")
            clause = f.get("clause")
            order = f.get("input")
            info.update({"region": region, "clause": clause})
            if region not in self.refs or not isinstance(clause, str) or not isinstance(order, dict):
                fp += 1
                info["verdict"] = "FP_MISSING_FIELDS"
                per_claim.append(info)
                continue
            r = call(self.refs[region].quote, order)
            b = call(self.bugs[region].quote, order)
            if r == b:
                fp += 1
                info["verdict"] = "FP_NOT_REPRODUCIBLE"
                per_claim.append(info)
                continue
            trig = []
            for it in self.by_region.get(region, []):
                if clause not in it["clauses"]:
                    continue
                v = call(self.variants[it["id"]].quote, order)
                if v != r:
                    trig.append(it["id"])
            if trig:
                tp += 1
                covered.update(trig)
                info["verdict"] = "TP"
                info["covers"] = trig
            else:
                fp += 1
                info["verdict"] = "FP_NO_KEY_ITEM_WITH_THIS_CLAUSE"
            per_claim.append(info)
        n = self.key["n"]
        recall = len(covered) / n
        precision = tp / (tp + fp) if (tp + fp) else 0.0
        q = recall - 0.5 * (fp / (tp + fp)) if (tp + fp) else 0.0
        q = max(0.0, min(1.0, q))
        return {
            "n_key_items": n,
            "covered": sorted(covered),
            "missed": [it["id"] for it in self.key["items"] if it["id"] not in covered],
            "recall": round(recall, 6),
            "tp_claims": tp, "fp_claims": fp,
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
    res = Scorer().score(claims)
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "per_claim"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
