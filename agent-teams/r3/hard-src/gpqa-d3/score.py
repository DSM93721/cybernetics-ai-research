"""Scorer for the GPQA-D3 12-question exam. Q = correct / 12."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = json.loads((HERE / "hidden" / "key.json").read_text(encoding="utf-8"))


def score(submission):
    answers = submission.get("answers", []) if isinstance(submission, dict) else []
    by = {}
    for a in answers if isinstance(answers, list) else []:
        if isinstance(a, dict) and isinstance(a.get("id"), str) and isinstance(a.get("choice"), str):
            by[a["id"].strip().upper()] = a["choice"].strip().upper()[:1]
    correct = wrong = missing = 0
    detail = []
    for it in KEY["items"]:
        got = by.get(it["id"])
        ok = got == it["correct_letter"]
        if got is None:
            missing += 1
        elif ok:
            correct += 1
        else:
            wrong += 1
        detail.append({"id": it["id"], "got": got, "ok": ok})
    n = KEY["n"]
    return {"n": n, "correct": correct, "wrong": wrong, "missing": missing,
            "Q": round(correct / n, 6), "detail": detail}


def main(argv):
    if len(argv) < 2:
        print("usage: score.py <answers.json> [--out result.json]", file=sys.stderr)
        return 2
    sub = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    res = score(sub)
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "detail"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
