#!/usr/bin/env python3
"""A private digest for the person who maintains the library: which skills have the most open lessons,
which are overdue for review, and which are still drafts. It reads SKILL.md and learnings.md and prints text only.
Nothing is written and nothing is published (learnings stay out of the site, the plugin and the connector).

Run:  python3 scripts/skill-health.py [--library PATH] [--today YYYY-MM-DD] [--days 90] [--open 3]
"""
import argparse, datetime, glob, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def front(text, key):
    m = re.search(rf"^\s*{key}:\s*(.*)$", text.split("---")[1] if text.startswith("---") else text, re.M)
    return m.group(1).strip().strip('"\'') if m else ""


def open_lessons(path):
    if not os.path.isfile(path):
        return 0
    n = 0
    for line in open(path, encoding="utf-8").read().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"\d{4}-\d\d-\d\d", cells[0]) and cells[1].lower() == "open":
            n += 1
    return n


def collect(library, today, days):
    rows = []
    for f in sorted(glob.glob(os.path.join(library, "*", "*", "SKILL.md"))):
        t = open(f, encoding="utf-8").read()
        status = front(t, "status") or "active"
        if status == "retired":
            continue
        name = os.path.basename(os.path.dirname(f))
        try:
            age = (today - datetime.date.fromisoformat(front(t, "reviewed"))).days
        except ValueError:
            age = None
        rows.append(dict(name=name, version=front(t, "version"), status=status, age=age,
                         open=open_lessons(os.path.join(os.path.dirname(f), "learnings.md"))))
    return rows


def report(rows, days, open_at):
    out = []
    many = sorted([r for r in rows if r["open"] >= open_at], key=lambda r: (-r["open"], r["name"]))
    late = sorted([r for r in rows if r["age"] is None or r["age"] > days], key=lambda r: (-(r["age"] or 10**6), r["name"]))
    drafts = [r for r in rows if r["status"] == "draft"]
    out.append(f"Skills with {open_at} or more open lessons: {len(many)}")
    out += [f"  {r['name']} (version {r['version']}): {r['open']} open" for r in many]
    out.append(f"Skills not reviewed in over {days} days: {len(late)}")
    out += [f"  {r['name']} (version {r['version']}): " + ("no review date" if r["age"] is None else f"{r['age']} days") for r in late]
    out.append(f"Drafts: {len(drafts)}")
    out += [f"  {r['name']} (version {r['version']})" for r in drafts]
    out.append(f"Open lessons in total: {sum(r['open'] for r in rows)} across {len(rows)} skills")
    return "\n".join(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--library", default=os.path.join(ROOT, "library"))
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--open", type=int, default=3, dest="open_at")
    a = ap.parse_args()
    print(report(collect(a.library, datetime.date.fromisoformat(a.today), a.days), a.days, a.open_at))
