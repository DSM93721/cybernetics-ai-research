"""Self-test for v2 scorer."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("score", Path(__file__).resolve().parent / "score.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)


def main():
    sc = S.Scorer()
    key = sc.key
    oracle = {"findings": [{"region": it["region"], "clause": it["clause"], "line": it["line"], "input": it["repro"]} for it in key["items"]]}
    r1 = sc.score(oracle)
    assert r1["Q"] == 1.0 and r1["fp_claims"] == 0 and len(r1["covered"]) == key["n"], {k: v for k, v in r1.items() if k != "per_claim"}
    r2 = sc.score({"findings": []})
    assert r2["Q"] == 0.0
    bad = {"findings": [{"region": "north", "clause": "L2", "input": {"weight_kg": 1.0, "distance_km": 100, "fragile": True}}]}
    r3 = sc.score(bad)
    assert r3["tp_claims"] == 0 and r3["fp_claims"] == 1 and r3["Q"] == 0.0, r3
    dup = {"findings": oracle["findings"] + oracle["findings"][:2]}
    r4 = sc.score(dup)
    assert r4["Q"] == 1.0 and r4["fp_claims"] == 0, r4
    print(json.dumps({"selftest": "ok", "oracle_Q": r1["Q"], "n": key["n"], "empty_Q": r2["Q"], "wrong_clause": r3["per_claim"][0]["verdict"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
