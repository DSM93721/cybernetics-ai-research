import json, os, datetime
from pathlib import Path

base = Path(os.environ["USERPROFILE"]) / ".dsh" / "sessions" / "--C-Users-benin-Documents-deepseek-harness-default-workspace--"
d = json.loads((Path(__file__).parent / "children-cost.json").read_text(encoding="utf-8"))

def fmt(ms):
    return datetime.datetime.fromtimestamp(ms / 1000).strftime("%H:%M:%S")

def tok(c):
    return c.get("totalTokens", c.get("usage", {}).get("totalTokens", 0))

singles = [c for c in d["children"] if c["label"].startswith("Single-agent")]
team = [c for c in d["children"] if not c["label"].startswith("Single-agent")]
arc = [c for c in singles if "ARC-AGI-2 screening" in c["label"]][0]

def mtime(c):
    p = base / c["id"] / "session.v4.jsonl.zstd"
    return p.stat().st_mtime if p.exists() else None

for groupname, group in (("ARC-SINGLE", [arc]), ("TEAM", team)):
    print("==", groupname, "n", len(group), "tokens", sum(tok(c) for c in group))
    for c in group:
        mt = mtime(c)
        dur = (mt - c["createdAt"] / 1000) if mt else None
        print(f'{fmt(c["createdAt"])} - {fmt(mt*1000) if mt else "?"} ({dur/60 if dur else 0:.1f} min) {tok(c):>10} {c["label"]}')
print("ratio team/single tokens:", round(sum(tok(c) for c in team) / tok(arc), 3))
print("team wall:", fmt(min(c["createdAt"] for c in team)), "->", fmt(max(mtime(c) for c in team) * 1000))
print("single wall:", fmt(arc["createdAt"]), "->", fmt(mtime(arc)))
