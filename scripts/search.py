#!/usr/bin/env python3
"""Search the atlas index (and optionally the full Markdown pages). No network access.

Examples:
  python3 scripts/search.py fuzzing
  python3 scripts/search.py "formal verification" --topic cyber-project
  python3 scripts/search.py gpu --topic software-engineering --level advanced
  python3 scripts/search.py rust --full          # also search the text of every entry
  python3 scripts/search.py --type project --fit arm-ok --json

Words are matched case-insensitively. Every word must appear somewhere in the
entry (title, summary, topic, id, type). Results are ranked so title and topic
matches come first.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "index" / "entries.csv"


def load():
    with CSV.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def entry_text(row, cache):
    """The Markdown block for one entry, found by its id (projects and software engineering pages)."""
    path = ROOT / row["path"]
    if path not in cache:
        cache[path] = path.read_text(encoding="utf-8") if path.exists() else ""
    text = cache[path]
    marker = f"`{row['id']}`"
    i = text.find(marker)
    if i < 0:
        return ""
    start = text.rfind("\n### ", 0, i)
    end = text.find("\n### ", i)
    return text[start if start >= 0 else 0: end if end >= 0 else len(text)]


def score(row, words, full_text):
    fields = {
        "title": row["title"].lower(),
        "topic": row["topic"].lower(),
        "id": row["id"].lower(),
        "summary": row["summary"].lower(),
        "type": row["type"].lower(),
        "full": full_text.lower(),
    }
    weights = {"title": 5, "topic": 4, "id": 3, "summary": 2, "type": 1, "full": 1}
    total = 0
    for w in words:
        hit = 0
        for k, v in fields.items():
            if w in v:
                hit += weights[k] * (1 + v.count(w) // 3 if k == "full" else 1)
        if hit == 0:
            return 0
        total += hit
    return total


def main():
    ap = argparse.ArgumentParser(description="Search the atlas index.")
    ap.add_argument("words", nargs="*", help="words to look for")
    ap.add_argument("--type", help="technique, defense, incident, report, tool, platform, research, lab, real-world, guide, project")
    ap.add_argument("--topic", help="topic word, e.g. software-engineering, cyber-project, fuzzing")
    ap.add_argument("--level", choices=["beginner", "intermediate", "advanced"])
    ap.add_argument("--fit", help="platform_fit, e.g. arm-ok")
    ap.add_argument("--cost", choices=["free", "freemium", "paid"])
    ap.add_argument("--full", action="store_true", help="also search the full text of each entry")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--json", action="store_true", help="print JSON for agents")
    a = ap.parse_args()

    words = [w.lower() for w in re.findall(r"[\w+#.-]+", " ".join(a.words))]
    cache, hits = {}, []
    for r in load():
        if a.type and r["type"] != a.type:
            continue
        if a.topic and a.topic.lower() not in r["topic"].lower().split(";"):
            continue
        if a.level and r["level"] != a.level:
            continue
        if a.fit and r["platform_fit"] != a.fit:
            continue
        if a.cost and r["cost"] != a.cost:
            continue
        s = score(r, words, entry_text(r, cache) if a.full else "") if words else 1
        if s:
            hits.append((s, r))
    hits.sort(key=lambda x: (-x[0], x[1]["title"].lower()))
    hits = hits[: a.limit]
    if a.json:
        print(json.dumps([r for _, r in hits], indent=2, ensure_ascii=False))
        return
    if not hits:
        print("no matches")
        sys.exit(1)
    for _, r in hits:
        print(f"{r['id']}  [{r['type']}, {r['level']}, {r['cost']}]  {r['title']}")
        print(f"    {r['summary']}")
        print(f"    page: {r['path']}   source: {r['url']}")


if __name__ == "__main__":
    main()
