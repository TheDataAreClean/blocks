#!/usr/bin/env python3
"""Tests for the generated packs and the site additions. Standard library only.  Run:  python3 scripts/test-packs.py
Rebuilds the packs and the site (into site/), so run it from a clean checkout or expect site/index.html to change."""
import json, os, re, subprocess, sys, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugin", "blocks")
SITE = os.path.join(ROOT, "site")
PRIVATE = {"profile.md", "learnings.md"}


def run(*args, env=None):
    e = dict(os.environ)
    e.update(env or {})
    subprocess.run([sys.executable, *args], cwd=ROOT, env=e, check=True, capture_output=True)


def library_skills():
    out = {}
    for cat in os.listdir(os.path.join(ROOT, "library")):
        d = os.path.join(ROOT, "library", cat)
        if os.path.isdir(d):
            for name in os.listdir(d):
                p = os.path.join(d, name, "SKILL.md")
                if os.path.isfile(p) and not re.search(r"^\s*status:\s*retired", open(p, encoding="utf-8").read(), re.M):
                    out[name] = os.path.join(d, name)
    return out


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def load_json(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return json.load(f)


def without_hover_media(css):
    """The stylesheet with every @media(hover:hover){...} block (balanced braces) cut out."""
    out, i, marker = "", 0, "@media(hover:hover){"
    while True:
        j = css.find(marker, i)
        if j < 0:
            return out + css[i:]
        out += css[i:j]
        depth, k = 1, j + len(marker)
        while depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        i = k


class Packs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run("scripts/build-packs.py")
        cls.data = load_json(ROOT, "mcp", "src", "data.json")

    def test_every_active_skill_is_packed_once(self):
        lib = library_skills()
        self.assertEqual(sorted(lib), sorted(os.listdir(os.path.join(PLUGIN, "skills"))))
        self.assertEqual(sorted(lib), sorted(s["name"] for s in self.data["skills"]))

    def test_no_private_file_anywhere_in_the_packs(self):
        found = [os.path.join(r, n) for base in ("plugin", ".claude-plugin", "mcp/src") for r, _, ns in os.walk(os.path.join(ROOT, base)) for n in ns if n in PRIVATE]
        self.assertEqual(found, [])
        for s in self.data["skills"]:
            self.assertFalse(PRIVATE & {os.path.basename(f) for f in s["files"]}, s["name"])

    def test_packed_files_match_the_library(self):
        for name, d in library_skills().items():
            for f in ("SKILL.md", "examples.md", "profile.example.md"):
                src, dst = os.path.join(d, f), os.path.join(PLUGIN, "skills", name, f)
                self.assertEqual(os.path.isfile(src), os.path.isfile(dst), f"{name}/{f}")
                if os.path.isfile(src):
                    self.assertEqual(read(src), read(dst), f"{name}/{f}")

    def test_skill_frontmatter_names_match_folders(self):
        for name in os.listdir(os.path.join(PLUGIN, "skills")):
            front = re.match(r"---\n(.*?)\n---\n", read(PLUGIN, "skills", name, "SKILL.md"), re.S).group(1)
            self.assertEqual(re.search(r"^name:\s*(\S+)", front, re.M).group(1), name)
            self.assertRegex(front, r"(?m)^description:\s*\".+\"")

    def test_versions_agree(self):
        plugin = load_json(PLUGIN, ".claude-plugin", "plugin.json")
        market = load_json(ROOT, ".claude-plugin", "marketplace.json")
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual(plugin["version"], market["plugins"][0]["version"])
        self.assertEqual(plugin["version"], self.data["version"])
        self.assertEqual(market["plugins"][0]["source"], "./plugin/blocks")
        self.assertTrue(os.path.isdir(os.path.join(ROOT, "plugin", "blocks")))

    def test_the_build_is_repeatable(self):
        before = read(ROOT, "mcp", "src", "data.json")
        run("scripts/build-packs.py")
        self.assertEqual(before, read(ROOT, "mcp", "src", "data.json"))


class Site(unittest.TestCase):
    def test_packs_are_published_and_hold_nothing_private(self):
        run("web/build.py")
        with zipfile.ZipFile(os.path.join(SITE, "blocks-skills.zip")) as z:
            names = z.namelist()
        self.assertTrue(all(n.split("/")[-1] not in PRIVATE for n in names))
        self.assertIn("edit-text/SKILL.md", names)
        self.assertEqual(len([n for n in names if n.endswith("/SKILL.md")]), len(library_skills()))
        listing = load_json(SITE, "skills.json")
        self.assertEqual(len(listing["skills"]), len(library_skills()))
        self.assertTrue(all(s["url"].startswith("https://") and s["reviewed"] for s in listing["skills"]))

    def test_docs_navigation(self):
        run("web/build.py")
        skill = read(SITE, "docs", "skills", "edit-text", "index.html")
        self.assertIn('aria-label="Breadcrumb"', skill)
        self.assertRegex(skill, r'<a href="/docs/">Docs</a> / <a href="/docs/skills/">Skills</a> / <span>Tasks</span> / <span aria-current="page">Edit text</span>')
        rel = re.search(r"<ul class=related>(.*?)</ul>", skill, re.S).group(1)
        links = re.findall(r'<a href="/docs/skills/([a-z-]+)/">', rel)
        self.assertTrue(2 <= len(links) <= 6, links)
        self.assertNotIn("edit-text", links)
        self.assertNotIn("working-style", links)
        self.assertEqual(len(links), len(set(links)))
        for name in links:
            self.assertTrue(os.path.isfile(os.path.join(SITE, "docs", "skills", name, "index.html")), name)
        overview = read(SITE, "docs", "index.html")
        self.assertNotIn('aria-label="Breadcrumb"', overview)
        self.assertIn("Skills by job", overview)
        for name in library_skills():
            self.assertIn(f'href="/docs/skills/{name}/"', overview, name)

    def test_sidebar_groups_and_open_state(self):
        run("web/build.py")
        page = read(SITE, "docs", "skills", "edit-text", "index.html")
        for label in ("Start", "How it works", "Help", "For contributors", "Project"):
            self.assertIn(f"<h2>{label}</h2>", page)
        groups = re.findall(r"<details class=grp( open)?><summary>([^<]+)<small>(\d+)</small>", page)
        self.assertEqual([g[1] for g in groups], ["Roles", "Tasks", "Templates", "Notes", "Behind the scenes"])
        self.assertEqual([g[1] for g in groups if g[0]], ["Tasks"], "only the group holding this page is open")
        self.assertEqual(sum(int(g[2]) for g in groups) + 1, len(library_skills()), "every skill is in a group, plus working-style")

    def test_every_docs_page_is_in_the_sidebar_once(self):
        run("web/build.py")
        page = read(SITE, "docs", "principles", "index.html")
        side = re.search(r"<nav class=side.*?</nav>", page, re.S).group(0)
        for f in os.listdir(os.path.join(ROOT, "docs")):
            if f.endswith(".md") and not f.startswith("_") and f != "index.md":
                self.assertEqual(side.count(f'href="/docs/{f[:-3]}/"'), 1, f)

    def test_previous_and_next_follow_the_sidebar_order(self):
        run("web/build.py")
        page = read(SITE, "docs", "principles", "index.html")
        pager = re.search(r"<div class=pager>(.*?)</div>", page, re.S).group(1)
        self.assertIn("Connect your tools", pager.split("Next")[0])
        self.assertIn("Examples", pager.split("Next")[1])

    def test_back_to_top_is_on_docs_pages_only(self):
        run("web/build.py")
        self.assertIn("totop", read(SITE, "docs", "principles", "index.html"))
        self.assertNotIn('class="iconbtn totop"', read(SITE, "index.html"))

    def test_hover_movement_is_limited_to_devices_that_can_hover(self):
        for css in ("skin.css", "web.css"):
            bare = without_hover_media(read(ROOT, "web", "assets", css))
            moving = re.findall(r"[^{}]*:hover[^{}]*\{[^}]*transform:(?!none)[^}]*\}", bare)
            self.assertEqual(moving, [], f"{css}: a hover rule moves things on touch screens")
        self.assertIn("@media(hover:hover){", read(ROOT, "web", "assets", "skin.css"))

    def test_connect_page_names_the_live_endpoint_and_downloads(self):
        t = read(SITE, "docs", "connect", "index.html")
        for needle in ("https://mcp.blocks.thedataareclean.com/mcp", "/plugin marketplace add TheDataAreClean/blocks", "blocks-skills.zip", "skills.json"):
            self.assertIn(needle, t)
        self.assertTrue(os.path.exists(os.path.join(SITE, "docs", "connect.md")))

    def test_public_changelog_has_an_entry_matching_the_pack_version(self):
        v = load_json(PLUGIN, ".claude-plugin", "plugin.json")["version"]
        public = read(ROOT, "docs", "changelog.md")
        major_minor = v.rsplit(".", 1)[0] + ".0"  # patches (0.2.1) never appear publicly; their minor (0.2.0) does
        self.assertRegex(public, r"(?m)^## " + re.escape(major_minor) + " · ")
        self.assertNotRegex(public, r"(?m)^## \d+\.\d+\.[1-9]\d* · ")
        self.assertRegex(read(ROOT, "CHANGELOG.md"), r"(?m)^## v" + re.escape(v) + r" \(")
        self.assertEqual(load_json(ROOT, ".claude-plugin", "marketplace.json")["plugins"][0]["version"], v)


if __name__ == "__main__":
    unittest.main(verbosity=1)
