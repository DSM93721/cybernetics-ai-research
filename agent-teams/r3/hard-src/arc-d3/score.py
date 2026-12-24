"""Scorer for ARC-D3 exam: exact grid match per task; Q = solved / 12."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = json.loads((HERE / "hidden" / "key.json").read_text(encoding="utf-8"))


def _norm_grid(g):
    if not isinstance(g, list) or not g or not all(isinstance(r, list) for r in g):
        return None
    if not all(r and all(isinstance(v, int) and not isinstance(v, bool) for v in r) for r in g):
        return None
    return g


def score(submission):
    answers = submission.get("answers", {}) if isinstance(submission, dict) else {}
    if not isinstance(answers, dict):
        answers = {}
    correct = 0
    detail = []
    for it in KEY["items"]:
        pred = answers.get(it["task_id"], answers.get(it["id"]))
        pred = _norm_grid(pred)
        ok = pred == it["answer"]
        correct += int(ok)
        detail.append({"id": it["id"], "task_id": it["task_id"], "ok": ok,
                       "got_shape": ([len(pred), len(pred[0])] if pred else None)})
    n = KEY["n"]
    return {"n": n, "correct": correct, "Q": round(correct / n, 6), "detail": detail}


def main(argv):
    if len(argv) < 2:
        print("usage: score.py <answers.json> [--out result.json]", file=sys.stderr)
        return 2
    sub = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    res = score(sub)
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "detail"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
