#!/usr/bin/env python3
"""Cut a release: do the mechanical steps, then list what a person still has to write.

Usage:  python3 scripts/release.py X.Y.Z [--date YYYY-MM-DD] [--dry-run]

It does:
  1. CHANGELOG.md: renames `## Unreleased` to `## vX.Y.Z (date)`.
  2. Bumps the version in plugin.json, marketplace.json and mcp/package.json.
  3. Minor or major releases only: removes the shipped `X.Y.Z: ...` section from docs/roadmap.md and FUTURE.md,
     and points the `Next (A.B.x)` heading in FUTURE.md at the new minor.
  4. Prints the `[public]` lines for the public changelog.
It does not write the public entry in docs/changelog.md. That is for a person, in a visitor's words, and
`scripts/check-docs.py` fails until it exists. Then run `sh scripts/preflight.sh`.
"""
import datetime, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
dry = "--dry-run" in args
date = args[args.index("--date") + 1] if "--date" in args else datetime.date.today().isoformat()
vers = [a for a in args if re.fullmatch(r"\d+\.\d+\.\d+", a)]
if len(vers) != 1:
    sys.exit(__doc__)
new = vers[0]
key = lambda v: tuple(int(x) for x in v.split("."))
major_minor = key(new)[2] == 0


def path(*p):
    return os.path.join(ROOT, *p)


def read(*p):
    with open(path(*p), encoding="utf-8") as f:
        return f.read()


def write(text, *p):
    if dry:
        return
    with open(path(*p), "w", encoding="utf-8") as f:
        f.write(text)


log = []
cl = read("CHANGELOG.md")
heads = re.findall(r"^## v(\d+\.\d+\.\d+) ", cl, re.M)
if heads and key(new) <= key(heads[0]):
    sys.exit(f"{new} is not newer than the latest release, {heads[0]}")
m = re.search(r"^## Unreleased\s*\n(.*?)(?=^## )", cl, re.M | re.S)
if not m or not m.group(1).strip():
    sys.exit("CHANGELOG.md has no `## Unreleased` section with lines in it. Write the changes there first.")
unreleased = m.group(1)
cl = cl[: m.start()] + f"## v{new} ({date})\n" + cl[m.start():].split("\n", 1)[1]
write(cl, "CHANGELOG.md")
log.append(f"CHANGELOG.md: Unreleased is now v{new} ({date})")

for f in ("plugin/blocks/.claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "mcp/package.json"):
    t = read(f)
    t2 = re.sub(r'("version":\s*")\d+\.\d+\.\d+(")', rf"\g<1>{new}\2", t, count=1)
    write(t2, f)
    log.append(f"{f}: version {new}" + ("" if t2 != t else " (already)"))

if major_minor:
    rm = read("docs/roadmap.md")
    rm2 = re.sub(rf"^## {re.escape(new)}:.*?(?=^## |\Z)", "", rm, count=1, flags=re.M | re.S)
    log.append("docs/roadmap.md: " + (f"removed the {new} section" if rm2 != rm else f"no {new} section to remove"))
    write(rm2, "docs/roadmap.md")
    fu = read("FUTURE.md")
    fu2 = re.sub(rf"^\*\*{re.escape(new)}\s*:.*?(?=^\*\*|\Z)", "", fu, count=1, flags=re.M | re.S)
    log.append("FUTURE.md: " + (f"removed the {new} block" if fu2 != fu else f"no {new} block to remove"))
    nxt = ".".join(new.split(".")[:2])
    fu3 = re.sub(r"^\*\*Next \(\d+\.\d+\.x\)\*\*", f"**Next ({nxt}.x)**", fu2, count=1, flags=re.M)
    log.append(f"FUTURE.md: heading is Next ({nxt}.x)")
    write(fu3, "FUTURE.md")

print(("DRY RUN, nothing written.\n" if dry else "") + "\n".join(log))
tagged = [l for l in unreleased.splitlines() if l.startswith("- [public] ")]
print()
if major_minor:
    print(f"Next: add a `## {new} · {date}` entry to docs/changelog.md, one short bullet in a visitor's words for each of these:")
    for l in tagged or ["(none tagged: tag the lines readers should hear about with `- [public] `, or write the entry from scratch)"]:
        print("  " + l[:160])
else:
    print(f"{new} is a patch: it stays out of docs/changelog.md. Anything readers should know goes in the next minor's public entry.")
print("Then: sh scripts/preflight.sh")
