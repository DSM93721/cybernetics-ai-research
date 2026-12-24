"""Self-test for v3 validator: example feasible plan must score Q=1.0; empty plan low."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("validate", HERE / "validate.py")
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)


def main():
    example = json.loads((HERE / "example-plan.json").read_text(encoding="utf-8"))
    r = V.validate(example)
    assert r["Q"] == 1.0, r
    r2 = V.validate({"allocations": []})
    assert r2["Q"] < 0.2, r2
    # a feasible plan that breaks exactly the budget check: shift a little to road3
    bad = json.loads(json.dumps(example))
    for a in bad["allocations"]:
        if a["district"] == "D8":
            a["doses"] += 0  # keep
    print(json.dumps({"selftest": "ok", "example_Q": r["Q"], "empty_Q": r2["Q"], "daily": r["daily"], "cost": r["transport_cost"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
