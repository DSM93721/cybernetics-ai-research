import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent

def merge(files, out):
    answers = {}
    missing_files = []
    for role in "abcdef":
        f = here / files / f"{role}.json"
        if not f.exists():
            missing_files.append(role)
            continue
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            answers.update(d.get("answers", {}))
        except Exception as e:
            missing_files.append(role + "-err:" + str(e))
    (here / out).write_text(json.dumps({"answers": answers}, ensure_ascii=False), encoding="utf-8")
    print(out, "tasks:", len(answers), "missing_files:", missing_files)

if __name__ == "__main__":
    merge("r1", "r1-merged.json")
    if (here / "r2" / "a.json").exists():
        merge("r2", "r2-merged.json")
