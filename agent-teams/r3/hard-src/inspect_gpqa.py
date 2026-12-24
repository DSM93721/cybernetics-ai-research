import csv, collections

rows = list(csv.DictReader(open(r"research-agent-cybernetics/r3/hard-src/gpqa/dataset/gpqa_diamond.csv", encoding="utf-8")))
print(len(rows))
for k in ["Writer's Difficulty Estimate", "Expert Validator Accuracy", "High-level domain", "Subdomain", "Self-reported question-writing time (minutes)"]:
    c = collections.Counter(r[k] for r in rows)
    print(k, c.most_common(8))
for i, r in enumerate(rows[:3]):
    print("---", i, r["Subdomain"], r["High-level domain"], r["Writer's Difficulty Estimate"])
    print(r["Question"][:400].replace("\n", " / "))
