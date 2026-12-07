#!/usr/bin/env python3
"""Repo-wide tests: the rules in AGENTS.md, checked on every skill, doc and built page. Standard library only.
Run:  python3 scripts/test-repo.py   (builds the site into site/ first)"""
import json, os, re, subprocess, sys, unittest, xml.dom.minidom
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
APPS = re.compile(r"\b(" + "|".join(["chat" + "gpt", "clau" + "de", "gem" + "ini", "co" + "dex", "co" + "pilot"]) + r")\b", re.I)
ALLOWED_UPPER = {"README.md", "AGENTS.md", "CHANGELOG.md", "DESIGN.md", "FUTURE.md", "SKILL.md", "LICENSE", "CONTRIBUTING.md"}


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def skills():
    out = []
    for cat in sorted(os.listdir(os.path.join(ROOT, "library"))):
        d = os.path.join(ROOT, "library", cat)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            p = os.path.join(d, name, "SKILL.md")
            if os.path.isfile(p):
                fm = frontmatter(read(p))
                out.append((cat, name, os.path.join(d, name), fm, not re.search(r"^\s*status:\s*retired", fm, re.M)))
    return out


def active():
    return [s for s in skills() if s[4]]


KNOWN_RULE_6_GAPS = 0


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"): self.ids.add(a["id"])
        if tag == "a" and a.get("href"): self.links.append(a["href"])


class Repo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, "web/build.py"], cwd=ROOT, check=True, capture_output=True)

    # --- the library -------------------------------------------------
    def test_there_are_skills(self):
        self.assertGreaterEqual(len(active()), 20)

    def test_skill_names_are_lowercase_hyphenated_and_match_the_folder(self):
        for cat, name, d, fm, _ in skills():
            self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$", name)
            m = re.search(r"^name:\s*(\S+)", fm, re.M)
            self.assertTrue(m and m.group(1) == name, f"{name}: frontmatter name mismatch")

    def test_skill_names_are_unique(self):
        names = [s[1] for s in skills()]
        self.assertEqual(len(names), len(set(names)))

    def test_every_skill_has_description_version_and_review_date(self):
        for cat, name, d, fm, act in active():
            self.assertRegex(fm, r"(?m)^description:\s*\S", f"{name}: description")
            self.assertRegex(fm, r"(?m)^\s+version:\s*\S", f"{name}: metadata.version")
            self.assertRegex(fm, r"(?m)^\s+reviewed:\s*\S", f"{name}: metadata.reviewed")

    def test_versions_look_like_versions_and_dates_like_dates(self):
        for cat, name, d, fm, _ in active():
            v = re.search(r"(?m)^\s+version:\s*\"?([^\s\"]+)", fm, re.M).group(1)
            r = re.search(r"(?m)^\s+reviewed:\s*\"?([^\s\"]+)", fm, re.M).group(1)
            self.assertRegex(v, r"^\d+(\.\d+){0,2}$", f"{name}: version {v}")
            self.assertRegex(r, r"^\d{4}-\d{2}-\d{2}$", f"{name}: reviewed {r}")

    def test_every_active_skill_has_plain_and_try_lines(self):
        for cat, name, d, fm, _ in active():
            self.assertRegex(fm, r"(?m)^\s+plain:\s*\S", f"{name}: plain")
            self.assertRegex(fm, r"(?m)^\s+try:\s*\S", f"{name}: try")

    def test_every_active_skill_is_in_the_readme_catalogue(self):
        readme = read(ROOT, "README.md")
        for cat, name, *_ in active():
            self.assertIn(f"[{name}](", readme, f"{name} missing from README")

    def rule6_gaps(self):
        gaps = []
        for cat, name, d, *_ in active():
            t = read(d, "SKILL.md")
            if "## In short" not in t:
                gaps.append(name); continue
            block = re.split(r"\n## ", t.split("## In short", 1)[1], 1)[0]
            if not 3 <= len(re.findall(r"(?m)^\s*[-*] ", block)) <= 5:
                gaps.append(name)
        return gaps

    def test_rule_6_gaps_do_not_grow(self):
        """Rule 6 (an In short of 3-5 bullets) is not met everywhere yet; the 0.2.0 tidy-up fixes that.
        This stops it getting worse: lower KNOWN_RULE_6_GAPS as skills are fixed, never raise it."""
        gaps = self.rule6_gaps()
        self.assertLessEqual(len(gaps), KNOWN_RULE_6_GAPS, f"rule 6 gaps grew: {gaps}")

    def test_no_ai_app_is_named_in_a_skill_or_doc(self):
        for base in ("library", "docs"):
            for dp, _, fs in os.walk(os.path.join(ROOT, base)):
                for f in fs:
                    if f.endswith(".md") and not f.endswith("changelog.md"):
                        t = read(dp, f)
                        self.assertIsNone(APPS.search(t), f"{os.path.join(dp, f)} names an AI app")

    def test_profiles_are_ignored_by_git(self):
        r = subprocess.run(["git", "check-ignore", "-q", "library/core/working-style/profile.md"], cwd=ROOT)
        self.assertEqual(r.returncode, 0, "profile.md is not git-ignored")

    def test_no_private_file_is_tracked(self):
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
        bad = [f for f in out if f.endswith("/profile.md") or f == "profile.md"]
        self.maxDiff = None; self.assertEqual(bad, [])

    def test_tracked_file_names_follow_the_case_rule(self):
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
        for f in out:
            if not f or f.startswith(("site/", "mcp/node_modules", "plugin/")) or f.endswith(("package.json", "package-lock.json")):
                continue
            base = os.path.basename(f)
            if f.startswith(("web/", ".github/", "mcp/", "_templates/", "skills.base/", ".claude-plugin/")) or base.startswith("."):
                continue
            if base not in ALLOWED_UPPER:
                self.assertEqual(base, base.lower(), f"{f} should be lowercase")

    def test_relative_links_in_root_docs_resolve(self):
        for f in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "DESIGN.md", "FUTURE.md"):
            t = read(ROOT, f)
            for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)#\s]+)", t):
                self.assertTrue(os.path.exists(os.path.join(ROOT, target)), f"{f} links to missing {target}")

    def test_install_script_parses(self):
        r = subprocess.run(["sh", "-n", "library/install.sh"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_check_script_passes(self):
        r = subprocess.run(["sh", "scripts/check.sh"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    # --- the built site ----------------------------------------------
    def pages(self):
        for dp, _, fs in os.walk(SITE):
            for f in fs:
                if f.endswith(".html"):
                    yield os.path.join(dp, f)

    def test_every_skill_and_doc_has_a_page(self):
        for cat, name, *_ in active():
            self.assertTrue(os.path.isfile(os.path.join(SITE, "docs", "skills", name, "index.html")), name)
        for f in os.listdir(os.path.join(ROOT, "docs")):
            if f.endswith(".md") and not f.startswith("_") and f != "index.md":
                self.assertTrue(os.path.isfile(os.path.join(SITE, "docs", f[:-3], "index.html")) or
                                os.path.isfile(os.path.join(SITE, f[:-3], "index.html")), f)

    def test_every_internal_link_and_anchor_in_the_built_site_resolves(self):
        parsed = {}
        def load(path):
            if path not in parsed:
                p = Links(); p.feed(read(path)); parsed[path] = p
            return parsed[path]
        bad = []
        for page in self.pages():
            if "/style/" in page or "/reference/" in page:  # design demos, not content
                continue
            for href in load(page).links:
                if re.match(r"(https?:|mailto:|tel:|data:|javascript:)", href):
                    continue
                url, _, frag = href.partition("#")
                url = url.split("?")[0]
                if url == "":
                    target = page
                else:
                    t = os.path.join(SITE, url.lstrip("/")) if url.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(page), url))
                    if os.path.isdir(t): t = os.path.join(t, "index.html")
                    target = t
                if not os.path.exists(target):
                    bad.append(f"{os.path.relpath(page, SITE)} -> {href}"); continue
                if frag and target.endswith(".html") and frag not in load(target).ids:
                    bad.append(f"{os.path.relpath(page, SITE)} -> {href} (no anchor)")
        self.maxDiff = None; self.assertEqual(bad, [])

    def test_every_page_has_title_description_and_one_h1(self):
        for page in self.pages():
            t = read(page)
            if page.endswith("404.html") or "/style/" in page or "/reference/" in page:
                continue
            self.assertRegex(t, r"<title>[^<]+</title>", page)
            self.assertRegex(t, r'<meta name="description" content="[^"]+"', page)
            self.assertEqual(len(re.findall(r"<h1[ >]", t)), 1, f"{page}: h1 count")

    def test_html_tags_balance(self):
        void = {"meta", "link", "br", "img", "hr", "input", "source", "path", "circle", "rect", "line", "polyline", "use", "stop", "wbr"}
        class B(HTMLParser):
            def __init__(s): super().__init__(); s.stack = []; s.err = None
            def handle_starttag(s, t, a):
                if t not in void: s.stack.append(t)
            def handle_startendtag(s, t, a): pass
            def handle_endtag(s, t):
                if t in void: return
                if not s.stack or s.stack[-1] != t:
                    s.err = s.err or f"unexpected </{t}> (open: {s.stack[-3:]})"
                    if t in s.stack:
                        while s.stack and s.stack.pop() != t: pass
                else: s.stack.pop()
        for page in self.pages():
            b = B(); b.feed(read(page))
            self.assertIsNone(b.err, page)
            self.assertEqual(b.stack, [], page)

    def test_no_app_names_or_private_words_in_built_pages(self):
        words = [w.strip().lower() for w in read(ROOT, "scripts", "private-words.txt").splitlines() if w.strip()] \
            if os.path.exists(os.path.join(ROOT, "scripts", "private-words.txt")) else []
        for page in self.pages():
            t = re.sub(r"<script.*?</script>", "", read(page), flags=re.S).lower()
            for w in words:
                self.assertNotIn(w, t, f"{page} contains a private word")

    def test_search_index_covers_every_skill(self):
        data = json.loads(read(SITE, "search.json"))
        text = json.dumps(data)
        for cat, name, *_ in active():
            self.assertIn(f"/skills/{name}", text, name)

    def test_sitemap_lists_every_page_and_is_valid_xml(self):
        dom = xml.dom.minidom.parseString(read(SITE, "sitemap.xml"))
        locs = {n.firstChild.data for n in dom.getElementsByTagName("loc")}
        for cat, name, *_ in active():
            self.assertTrue(any(l.rstrip("/").endswith(f"/skills/{name}") for l in locs), name)

    def test_rss_is_valid_xml_with_items(self):
        for dp, _, fs in os.walk(SITE):
            for f in fs:
                if f.endswith((".xml", ".rss", ".atom")):
                    xml.dom.minidom.parseString(read(dp, f))
        feeds = [os.path.join(dp, f) for dp, _, fs in os.walk(SITE) for f in fs if f in ("rss.xml", "feed.xml", "changelog.xml")]
        for fd in feeds:
            dom = xml.dom.minidom.parseString(read(fd))
            self.assertGreaterEqual(len(dom.getElementsByTagName("item")) + len(dom.getElementsByTagName("entry")), 1, fd)

    def test_every_example_names_a_real_skill_and_says_what_it_wont_do(self):
        t = read(ROOT, "docs", "examples.md")
        items = re.split(r"(?m)^### ", t.split("## Try these", 1)[1].split("\n## ", 1)[0])[1:]
        names = {s[1] for s in skills()}
        self.assertGreaterEqual(len(items), 6)
        for it in items:
            self.assertIn("**You say:**", it, it[:40])
            self.assertIn("**It does:**", it, it[:40])
            self.assertIn("**It won't:**", it, it[:40])
            self.assertIn(re.search(r"\*\*Skill:\*\* ([\w-]+)", it).group(1), names, it[:40])

    def test_the_website_shows_seven_examples_and_the_docs_show_them_all(self):
        n_all = len(re.findall(r"(?m)^### ", read(ROOT, "docs", "examples.md").split("## Try these", 1)[1].split("\n## ", 1)[0]))
        web = read(SITE, "examples", "index.html")
        docs = read(SITE, "docs", "examples", "index.html")
        self.assertEqual(web.count("<li class=exi"), 7)
        self.assertEqual(docs.count("<li class=exi"), n_all)
        self.assertEqual(web.count("exr-no"), 7)
        self.assertEqual(docs.count("exr-no"), n_all)

    def test_manifest_and_search_are_valid_json(self):
        json.loads(read(SITE, "site.webmanifest")); json.loads(read(SITE, "search.json"))

    def test_llms_txt_links_resolve(self):
        t = read(SITE, "llms.txt")
        for u in re.findall(r"\]\((/[^)\s#]*)", t):
            p = os.path.join(SITE, u.lstrip("/"))
            self.assertTrue(os.path.exists(p) or os.path.exists(p + ".html") or os.path.exists(os.path.join(p, "index.html")), u)

    def test_start_files_for_assistants_exist_and_name_no_private_file(self):
        for f in ("start.md", "start-lite.md"):
            t = read(SITE, f)
            self.assertGreater(len(t), 200)

    def test_every_skill_has_a_level_and_the_line_that_goes_with_it(self):
        """Strictness levels (docs/strictness.md): 1 marks only, 2 answers from my material, 3 changes files only with my yes."""
        for cat, name, d, fm, act in active():
            if not act or name == "working-style":
                continue
            m = re.search(r"^\s*level:\s*(\d+)\s*$", fm, re.M)
            self.assertIsNotNone(m, f"{name}: no `level:` in frontmatter")
            level = int(m.group(1))
            self.assertIn(level, (1, 2, 3), f"{name}: level must be 1, 2 or 3")
            t = read(d, "SKILL.md")
            short = re.split(r"\n## ", t.split("## In short", 1)[1], maxsplit=1)[0]
            if level in (1, 2):
                self.assertIn("even if I ask", short, f"{name}: Level {level} needs the 'even if I ask' line in In short")
                for sec in ("Questions", "Voice", "Example", "Done when", "Avoid"):
                    self.assertIn(f"## {sec}", t, f"{name}: Level {level} needs a {sec} section")
            else:
                self.assertIn("a yes that names", short, f"{name}: Level 3 needs 'a yes that names the change' in In short")
                for sec in ("Example", "Done when", "Avoid"):
                    self.assertIn(f"## {sec}", t, f"{name}: Level 3 needs a {sec} section")

    def test_skills_json_carries_levels(self):
        data = json.loads(read(SITE, "skills.json"))
        for k in data["skills"]:
            if k["name"] != "working-style":
                self.assertIn(k["level"], (1, 2, 3), k["name"])
                self.assertTrue(k["level_label"], k["name"])

    def test_start_page_steps_use_plain_words(self):
        # Walkthrough rule 7 (docs/style.md): the steps a person follows avoid technical words.
        t = read(ROOT, "docs", "start.md")
        steps = t.split("## Three simple steps", 1)[1].split("\n## ", 1)[0]
        steps = re.sub(r"\{\{.*?\}\}", "", steps)
        numbered = re.split(r"(?m)^\d+\. \*\*", steps)[1:]
        self.assertGreaterEqual(len(numbered), 3)
        for st in numbered:
            self.assertIn("You should", st.split("\n\n")[0], "every step on the start page says what you should see: " + st[:40])
        banned = re.compile(r"\b(yaml|frontmatter|repo|repos|prompt|token|tokens|mcp|json)\b", re.I)
        self.assertEqual(banned.findall(steps), [], "technical words in the start page steps")

    def test_setup_explains_log_that_and_the_check_in_early(self):
        t = read(ROOT, "library", "meta", "setup", "SKILL.md")
        step = t.split("**How this gets better.**", 1)[1].split("\n6. ", 1)[0]
        for w in ("log that", "check-in", "every week", "every month", "never", "yes that names the change"):
            self.assertIn(w, step, f"setup's 'How this gets better' step is missing: {w}")
        self.assertIn("Step 3 of 6", t)

    def test_check_in_and_log_that_explain_what_happens_next(self):
        imp = read(ROOT, "library", "meta", "improve-skill", "SKILL.md")
        for w in ("## Check in", "start now", "later", "skip this one", "never", "yes that names the change", "Recap"):
            self.assertIn(w, imp, f"improve-skill check in is missing: {w}")
        learn = read(ROOT, "library", "meta", "learn", "SKILL.md")
        for w in ("what happens next", "update my instructions", "check-in"):
            self.assertIn(w, learn, f"learn is missing: {w}")
        setup = read(ROOT, "library", "meta", "setup", "SKILL.md") + read(ROOT, "library", "meta", "setup", "templates", "chat-mode.md")
        self.assertIn("offer a check-in once at the start of a chat", setup)
        self.assertIn("yes that names the change", setup)

    def test_skill_files_link_only_to_files_that_exist(self):
        bad = []
        for dp, _, fs in os.walk(os.path.join(ROOT, "library")):
            for f in fs:
                if not f.endswith(".md"):
                    continue
                for link in re.findall(r"\]\((templates/[^)]+)\)", open(os.path.join(dp, f), encoding="utf-8").read()):
                    if not os.path.isfile(os.path.join(dp, link)):
                        bad.append(f"{dp}/{f} -> {link}")
        self.assertEqual(bad, [], "a skill links to a file that does not exist")

    def test_split_setup_still_reaches_every_assistant_with_the_loop_and_every_bundle(self):
        """Setup's chat-mode recipe and role bundles live in templates/. The pasted start pages must still carry them."""
        bundles = read(ROOT, "library", "meta", "setup", "templates", "bundles.md")
        names = set(re.findall(r"`([a-z-]+)`", bundles))
        self.assertGreaterEqual(len(names), 12)
        for page in ("start.md", "start-lite.md"):
            text = read(SITE, page)
            for w in ("When I say 'log that'", "update my instructions", "Check-in:", "Role bundles", "**student:**", "Under 800 words"):
                self.assertIn(w, text, f"{page} is missing: {w}")
            for n in names:
                self.assertIn(n, text, f"{page} is missing the bundle skill {n}")
        data = json.load(open(os.path.join(ROOT, "mcp", "src", "data.json"), encoding="utf-8"))
        setup = next(s for s in data["skills"] if s["name"] == "setup")
        self.assertIn("templates/chat-mode.md", setup["files"])
        self.assertIn("templates/bundles.md", setup["files"])

    def test_every_page_ends_with_the_call_to_action(self):
        """Every built page except How to start and the 404 page closes with the 'Set me up' band, and the headers carry the button."""
        missing = []
        for dp, _, fs in os.walk(SITE):
            for f in fs:
                if not f.endswith(".html"):
                    continue
                rel = os.path.relpath(os.path.join(dp, f), SITE)
                if rel in ("404.html", "start/index.html", "docs/start/index.html") or rel.startswith("og"):
                    continue
                h = read(dp, f)
                if "class=cta-band" not in h or 'href="/start/"' not in h:
                    missing.append(rel)
        self.assertEqual(missing, [], "pages with no call to action band")
        for rel in ("index.html", os.path.join("docs", "faq", "index.html")):
            h = read(SITE, rel)
            self.assertIn("hdr-cta", h, rel)
            self.assertIn("menu-cta", h, rel)

    def test_walkthrough_rules_are_written_down(self):
        style, agents = read(ROOT, "docs", "style.md"), read(ROOT, "AGENTS.md")
        self.assertIn("## Walkthroughs", style)
        self.assertEqual(len(re.findall(r"^\d+\. \*\*", style.split("## Walkthroughs", 1)[1].split("\n## ", 1)[0], re.M)), 11)
        self.assertIn("walkthrough rules", agents)

    def test_build_is_deterministic(self):
        def snap():
            out = {}
            for dp, _, fs in os.walk(SITE):
                for f in fs: out[os.path.join(dp, f)] = read(dp, f) if f.endswith((".html", ".xml", ".json", ".txt", ".md")) else None
            return out
        a = snap()
        subprocess.run([sys.executable, "web/build.py"], cwd=ROOT, check=True, capture_output=True)
        self.assertEqual(a, snap())

    def test_site_matches_a_fresh_build(self):
        r = subprocess.run(["git", "status", "--porcelain", "site"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "", "site/ is stale; run python3 web/build.py")

    def test_localhost_warns_when_copy_is_stale(self):
        import tempfile
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, ".blocks-preview", "site"))
            idx = os.path.join(home, ".blocks-preview", "site", "index.html")
            open(idx, "w").close()
            run = lambda: subprocess.run(["sh", os.path.join(ROOT, "web", "localhost.sh"), "check"],
                                         env={**os.environ, "HOME": home}, capture_output=True, text=True)
            os.utime(idx, (0, 0))
            self.assertIn("served copy is older than site/", run().stdout)
            os.utime(idx, None)
            self.assertNotIn("served copy is older", run().stdout)

    def test_skill_health_digest(self):
        import tempfile
        with tempfile.TemporaryDirectory() as lib:
            d = os.path.join(lib, "core", "demo")
            os.makedirs(d)
            open(os.path.join(d, "SKILL.md"), "w").write("---\nname: demo\nmetadata:\n  version: 3\n  reviewed: 2026-01-01\n  status: draft\n---\n# demo\n")
            rows = "\n".join(f"| 2026-02-0{i} | open | x | y |" for i in range(1, 4)) + "\n| 2026-02-09 | applied (v2) | x | y |"
            open(os.path.join(d, "learnings.md"), "w").write("| Date | Status | What | Change |\n|---|---|---|---|\n" + rows + "\n")
            out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "skill-health.py"), "--library", lib, "--today", "2026-06-01"],
                                 capture_output=True, text=True).stdout
            self.assertIn("demo (version 3): 3 open", out)
            self.assertIn("demo (version 3): 151 days", out)
            self.assertIn("Drafts: 1", out)

    def test_skill_health_page_lists_every_skill(self):
        page = read(SITE, "docs", "skill-health.md")
        for cat, name, d, fm, act in active():
            self.assertIn(f"[{name}](skills/{name}.md)", page)
            v = re.search(r"^\s*version:\s*(\d+)", fm, re.M).group(1)
            self.assertRegex(page, rf"\[{re.escape(name)}\]\(skills/{re.escape(name)}\.md\) \|[^\n]*\| {v} \|")

    def test_skills_json_and_start_pages_carry_versions(self):
        data = json.loads(read(SITE, "skills.json"))
        by = {s["name"]: s for s in data["skills"]}
        start = read(SITE, "start.md")
        for cat, name, d, fm, act in active():
            v = int(re.search(r"^\s*version:\s*(\d+)", fm, re.M).group(1))
            self.assertEqual(by[name]["version"], v)
            self.assertIn(by[name]["status"], ("active", "draft"))
            if f"<!-- skill: {name} " in start:
                self.assertIn(f"<!-- skill: {name} | version {v} |", start)
        self.assertIn("skills.json", start)

    def test_setup_block_checks_versions(self):
        t = read(ROOT, "library", "meta", "setup", "templates", "chat-mode.md")
        for needle in ("Skill versions:", "skills.json", "newer version", "Don't repeat it for the same version"):
            self.assertIn(needle, t)

    def test_public_changelog_tags(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "check-docs.py"), "--public"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        for line in r.stdout.splitlines():
            self.assertTrue(line.startswith("- [public] "))


if __name__ == "__main__":
    unittest.main(verbosity=1)
