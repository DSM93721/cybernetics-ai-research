"""Self-test for score.py: oracle claims must score Q=1.0 and empty claims Q=0."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S  # noqa: E402


def main():
    key = json.loads(S.KEY_PATH.read_text(encoding="utf-8"))
    oracle = {"findings": [{"clause": it["clause"], "line": it["line"], "input": it["repro"]} for it in key["items"]]}
    r1 = S.score(oracle)
    assert r1["Q"] == 1.0 and r1["tp_claims"] == 18 and r1["fp_claims"] == 0, r1
    r2 = S.score({"findings": []})
    assert r2["Q"] == 0.0, r2
    # wrong clause on a valid input must count as FP, not TP
    m15 = next(it for it in key["items"] if it["id"] == "M15")
    bad = {"findings": [{"clause": "L2", "input": m15["repro"]}]}  # fragile-only input claimed as L2
    r3 = S.score(bad)
    assert r3["tp_claims"] == 0 and r3["fp_claims"] == 1 and r3["Q"] == 0.0, r3
    # duplicate claims do not create extra TP or FP
    dup = {"findings": oracle["findings"] + oracle["findings"][:2]}
    r4 = S.score(dup)
    assert r4["Q"] == 1.0 and r4["tp_claims"] == 20 and r4["fp_claims"] == 0, r4
    # non-reproducible claim is FP
    r5 = S.score({"findings": [{"clause": "L1", "input": {"weight_kg": 1.0, "distance_km": 100}}]})
    assert r5["fp_claims"] == 1 and r5["Q"] == 0.0, r5
    print(json.dumps({"selftest": "ok", "oracle_Q": r1["Q"], "empty_Q": r2["Q"], "wrong_clause": r3["verdicts"] if "verdicts" in r3 else r3["per_claim"][0]["verdict"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
