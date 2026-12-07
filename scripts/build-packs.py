#!/usr/bin/env python3
"""Build the installable packs from library/. Standard library only. Run from anywhere:  python3 scripts/build-packs.py

Writes (all generated, never edited by hand):
  plugin/blocks/            an installable plugin in the Agent Skills format (skills/<name>/...)
  .claude-plugin/marketplace.json   lets the repo itself be added as a marketplace
  mcp/src/data.json         the skills as data, bundled into the read-only MCP server

Never copies profile.md (private answers) or learnings.md (private logs). Stops if one would be included.
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "library")
SITE = "https://blocks.thedataareclean.com"
ORDER = ["core", "roles", "documents", "edits", "meta", "notes"]
PRIVATE = {"profile.md", "learnings.md"}     # never packaged
PLUGIN = os.path.join(ROOT, "plugin", "blocks")


LEVELS = {1: "Marks only", 2: "Answers from your material", 3: "Changes files only with your yes"}


def version():
    m = re.search(r"^## \[?v?(\d+\.\d+\.\d+)", open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read(), re.M)
    return m.group(1) if m else "0.1.0"


def load():
    skills = []
    for cat in ORDER:
        d = os.path.join(LIB, cat)
        for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            sdir = os.path.join(d, name)
            p = os.path.join(sdir, "SKILL.md")
            if not os.path.isfile(p):
                continue
            text = open(p, encoding="utf-8").read()
            front = re.match(r"---\n(.*?)\n---\n", text, re.S).group(1)
            if re.search(r"^\s*status:\s*retired", front, re.M):
                continue
            def f(k):
                m = re.search(r'^\s*' + k + r':\s*"?(.*?)"?\s*$', front, re.M)
                return m.group(1).replace('\\"', '"') if m else ""
            files = {}
            for root, _, names in os.walk(sdir):
                for n in sorted(names):
                    if n in PRIVATE or not n.endswith(".md"):
                        continue
                    rel = os.path.relpath(os.path.join(root, n), sdir)
                    files[rel] = open(os.path.join(root, n), encoding="utf-8").read()
            skills.append(dict(name=name, category=cat, description=f("description"), plain=f("plain"), tryit=f("try"),
                               version=int(f("version") or 1), reviewed=f("reviewed"), status=f("status") or "active", level=int(f("level") or 0), level_label=LEVELS.get(int(f("level") or 0), ""), files=files))
    return skills


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    skills, ver = load(), version()
    shutil.rmtree(os.path.join(ROOT, "plugin"), ignore_errors=True)
    for s in skills:
        for rel, text in s["files"].items():
            write(os.path.join(PLUGIN, "skills", s["name"], rel), text)
    meta = dict(name="blocks", version=ver,
                description="Short, reusable skills for working with an AI assistant on your own work: editing, notes, documents, research and more.",
                author=dict(name="The Data Are Clean"), homepage=SITE, repository="https://github.com/TheDataAreClean/blocks", license="CC-BY-4.0",
                keywords=["skills", "writing", "notes", "documents"])
    write(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), json.dumps(meta, indent=2) + "\n")
    write(os.path.join(PLUGIN, "README.md"), f"# blocks (plugin)\n\nGenerated from `library/` by `scripts/build-packs.py`. Do not edit.\n\n{len(skills)} skills. Each is one folder under `skills/`. Start with `setup`, which asks a few questions and saves your answers as a private profile. The skills cover editing, notes, documents, research and planning, and they all start from your own material rather than writing for you.\n\nThis plugin only adds text files. It has no hooks, scripts or servers, makes no network requests, collects no data and asks for no credentials. Your `profile.md` and lessons are never part of it.\n\nInstall:\n\n```\n/plugin marketplace add TheDataAreClean/blocks\n/plugin install blocks@blocks\n```\n\nSite: {SITE}\n")
    market = dict(name="blocks", owner=dict(name="The Data Are Clean"), description="blocks: short, reusable skills.",
                  plugins=[dict(name="blocks", source="./plugin/blocks", description=meta["description"], version=ver)])
    write(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), json.dumps(market, indent=2) + "\n")
    data = dict(site=SITE, version=ver, skills=skills)
    write(os.path.join(ROOT, "mcp", "src", "data.json"), json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    # safety: nothing private anywhere in the output
    bad = [os.path.join(r, n) for r, _, ns in os.walk(os.path.join(ROOT, "plugin")) for n in ns if n in PRIVATE]
    if bad:
        sys.exit("STOP: private files in plugin output: " + ", ".join(bad))
    print(f"packed {len(skills)} skills, version {ver}")


main()
