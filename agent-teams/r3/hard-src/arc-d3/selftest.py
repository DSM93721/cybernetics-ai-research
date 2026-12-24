import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S

key = S.KEY
oracle = {"answers": {it["task_id"]: it["answer"] for it in key["items"]}}
r = S.score(oracle)
assert r["Q"] == 1.0, r
r2 = S.score({"answers": {}})
assert r2["Q"] == 0.0, r2
# wrong shape must not count
bad = {"answers": {it["task_id"]: [[0]] for it in key["items"]}}
r3 = S.score(bad)
assert r3["Q"] == 0.0, r3
print(json.dumps({"selftest": "ok", "n": key["n"]}, ensure_ascii=False))
