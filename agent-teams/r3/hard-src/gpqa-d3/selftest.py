import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import score as S

key = S.KEY
oracle = {"answers": [{"id": it["id"], "choice": it["correct_letter"]} for it in key["items"]]}
r = S.score(oracle)
assert r["Q"] == 1.0, r
r2 = S.score({"answers": []})
assert r2["Q"] == 0.0, r2
# all wrong -> 0
wrong_letters = {"A": "B", "B": "C", "C": "D", "D": "A"}
r3 = S.score({"answers": [{"id": it["id"], "choice": wrong_letters[it["correct_letter"]]} for it in key["items"]]})
assert r3["Q"] == 0.0, r3
print(json.dumps({"selftest": "ok", "n": key["n"], "letters": "".join(it["correct_letter"] for it in key["items"])}, ensure_ascii=False))
