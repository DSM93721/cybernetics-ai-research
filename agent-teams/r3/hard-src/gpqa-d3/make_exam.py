import csv, json, random, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV = ROOT.parent / "gpqa" / "dataset" / "gpqa_diamond.csv"
HARD = "Post-graduate level or harder (only individuals with years of highly specialized expertise could reliably answer correctly)"
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
sel = [r for r in rows if r["Writer's Difficulty Estimate"].strip() == HARD]
print("hard items:", len(sel))

(ROOT / "task").mkdir(exist_ok=True)
(ROOT / "hidden").mkdir(exist_ok=True)

# choose an option-shuffle seed whose correct-letter distribution is balanced (3 each)
ordered = sorted(sel, key=lambda x: x["Record ID"])
chosen_seed = None
for cand in range(1, 5000):
    letters = []
    for i, r in enumerate(ordered, 1):
        opts = [r["Correct Answer"], r["Incorrect Answer 1"], r["Incorrect Answer 2"], r["Incorrect Answer 3"]]
        order = list(range(4))
        random.Random(cand * 100 + i).shuffle(order)
        shuffled = [opts[j] for j in order]
        letters.append("ABCD"[shuffled.index(r["Correct Answer"])])
    if all(letters.count(c) == 3 for c in "ABCD"):
        chosen_seed = cand
        break
assert chosen_seed is not None
print("shuffle seed:", chosen_seed)

exam_lines = [
    "# 专家级科学研判考试（12 题，单选题）",
    "",
    "每题有 4 个选项，只有 1 个正确。请独立作答；不要联网、不要读本题以外的任何文件。",
    "把答案写入 `__OUT_PATH__`，JSON：`{\"answers\": [{\"id\": \"Q01\", \"choice\": \"A\"}, ...]}`（12 条，choice 为 A/B/C/D）。",
    "允许写草稿推理；最终每题只给一个字母。",
    "",
]
key = {"items": []}
for i, r in enumerate(ordered, 1):
    qid = f"Q{i:02d}"
    opts = [r["Correct Answer"], r["Incorrect Answer 1"], r["Incorrect Answer 2"], r["Incorrect Answer 3"]]
    rnd = random.Random(chosen_seed * 100 + i)
    order = list(range(4))
    rnd.shuffle(order)
    shuffled = [opts[j] for j in order]
    correct_letter = "ABCD"[shuffled.index(r["Correct Answer"])]
    exam_lines.append(f"## {qid}")
    exam_lines.append(r["Question"].strip())
    exam_lines.append("")
    for L, opt in zip("ABCD", shuffled):
        exam_lines.append(f"{L}. {opt}")
    exam_lines.append("")
    key["items"].append({
        "id": qid, "source_record_id": r["Record ID"], "subdomain": r["Subdomain"],
        "domain": r["High-level domain"], "difficulty": r["Writer's Difficulty Estimate"],
        "correct_letter": correct_letter, "correct_text": r["Correct Answer"],
        "option_texts": dict(zip("ABCD", shuffled)),
    })

(ROOT / "task" / "EXAM.md").write_text("\n".join(exam_lines), encoding="utf-8")
key["n"] = len(key["items"])
key["source_sha256"] = hashlib.sha256(CSV.read_bytes()).hexdigest()
key["selection_rule"] = f"gpqa_diamond rows whose Writer's Difficulty Estimate is the Post-graduate-or-harder category; ordered by Record ID; options shuffled with random.Random({chosen_seed}*100+i); seed chosen as first giving 3 each of A/B/C/D"
key["shuffle_seed"] = chosen_seed
(ROOT / "hidden" / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
print("exam chars:", len("\n".join(exam_lines)), "n:", key["n"])
for it in key["items"]:
    print(it["id"], it["subdomain"][:25], it["correct_letter"], len(it["correct_text"]))
