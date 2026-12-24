import json
from pathlib import Path

p = Path(__file__).parent / "children-cost.json"
d = json.loads(p.read_text(encoding="utf-8"))
def tok(c):
    return c.get("totalTokens", c.get("usage", {}).get("totalTokens", 0))
for c in d["children"]:
    print(c["label"], tok(c), c["steps"], c["createdAt"])
singles = [c for c in d["children"] if c["label"].startswith("Single-agent")]
team = [c for c in d["children"] if not c["label"].startswith("Single-agent")]
arc = [c for c in singles if "ARC-AGI-2 screening" in c["label"]]
print("ARC-SINGLE:", sum(tok(c) for c in arc), "n", len(arc))
print("TEAM:", sum(tok(c) for c in team), "n", len(team))
for c in team:
    print("  ", c["label"], tok(c))
