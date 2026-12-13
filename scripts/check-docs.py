#!/usr/bin/env python3
"""Check that the docs, the site, the plugin and the roadmap agree with each other and with the skills.

Run it through `sh scripts/preflight.sh` before every commit, push or pull request. It reads the repo only
(and the built site/ if it exists) and changes nothing. Each problem prints as one line; any problem exits 1.
When you add a fact that must stay in step across files (a count, a version, a URL, a list), add a check here.
"""
import datetime, glob, json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
problems = []


warnings = []  # printed at the end; they never fail the check


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


def bad(where, msg):
    problems.append(f"{where}: {msg}")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def front(text, key):
    m = re.search(rf"^\s*{key}:\s*(.*)$", text.split("---")[1] if text.startswith("---") else text, re.M)
    return m.group(1).strip().strip('"\'') if m else ""


# ---- the skills ----
active, retired = [], []
for f in sorted(glob.glob("library/*/*/SKILL.md")):
    t = read(f)
    (retired if re.search(r"^\s*status:\s*retired", t, re.M) else active).append((os.path.basename(os.path.dirname(f)), f, t))
active_names = {n for n, _, _ in active}
retired_names = {n for n, _, _ in retired}
N = len(active)

# skill count agrees everywhere it is stated
m = re.search(r"^(\d+) skills\.", read("plugin/blocks/README.md"), re.M)
if not m or int(m.group(1)) != N:
    bad("plugin/blocks/README.md", f"says {m.group(1) if m else 'no count'} skills, library has {N} active (run scripts/build-packs.py)")
plugin_skills = {os.path.basename(d) for d in glob.glob("plugin/blocks/skills/*")}
if plugin_skills != active_names:
    bad("plugin/blocks/skills", f"differs from library: extra {sorted(plugin_skills - active_names)}, missing {sorted(active_names - plugin_skills)}")
try:
    data = json.load(open("mcp/src/data.json", encoding="utf-8"))
    names = {s["name"] for s in (data["skills"] if isinstance(data, dict) and "skills" in data else data) if isinstance(s, dict) and "name" in s}
    if names and names != active_names:
        bad("mcp/src/data.json", f"skills differ from library: extra {sorted(names - active_names)}, missing {sorted(active_names - names)}")
except Exception as e:
    bad("mcp/src/data.json", f"unreadable: {e}")

# README catalogue lists every active skill once, and no retired or missing one
readme = read("README.md")
linked = re.findall(r"\]\(library/[a-z]+/([a-z-]+)/SKILL\.md\)", readme)
for n in sorted(active_names - set(linked)):
    bad("README.md", f"catalogue is missing skill `{n}`")
for n in sorted(set(linked) - active_names):
    bad("README.md", f"catalogue lists `{n}`, which is retired or does not exist")
for n in sorted({x for x in linked if linked.count(x) > 1}):
    bad("README.md", f"catalogue lists `{n}` more than once")

# retired skills stay out of everything built from the library
for n in retired_names:
    if os.path.exists(f"plugin/blocks/skills/{n}"):
        bad(f"plugin/blocks/skills/{n}", "retired skill is in the plugin")

# ---- versions ----
versions = {}
versions["plugin.json"] = json.load(open("plugin/blocks/.claude-plugin/plugin.json"))["version"]
mk = json.load(open(".claude-plugin/marketplace.json"))
versions["marketplace.json"] = mk["plugins"][0]["version"]
versions["mcp/package.json"] = json.load(open("mcp/package.json"))["version"]
if os.path.exists("site/skills.json"):
    versions["site/skills.json"] = json.load(open("site/skills.json"))["version"]
internal = re.findall(r"^## v(\d+\.\d+\.\d+) \((\d{4}-\d\d-\d\d)\)", read("CHANGELOG.md"), re.M)
if not internal:
    bad("CHANGELOG.md", "no release headings like `## vX.Y.Z (YYYY-MM-DD)`")
else:
    latest = internal[0][0]
    for k, v in versions.items():
        if v != latest:
            bad(k, f"version {v}, but the newest CHANGELOG.md release is {latest}")
    key = lambda v: tuple(int(x) for x in v.split("."))
    vs = [v for v, _ in internal]
    if vs != sorted(vs, key=key, reverse=True):
        bad("CHANGELOG.md", "release headings are not newest first")
    public = re.findall(r"^## (\d+\.\d+\.\d+) · (\d{4}-\d\d-\d\d)", read("docs/changelog.md"), re.M)
    internal_map = dict(internal)
    for v, d in public:
        if v.split(".")[2] != "0":
            bad("docs/changelog.md", f"release {v} is a patch; patches stay in CHANGELOG.md only (CHANGELOG.md rule 7)")
        if v not in internal_map:
            bad("docs/changelog.md", f"release {v} has no matching entry in CHANGELOG.md")
        elif internal_map[v] != d:
            bad("docs/changelog.md", f"release {v} is dated {d}, CHANGELOG.md says {internal_map[v]}")
    if public and key(public[0][0]) > key(latest):
        bad("docs/changelog.md", f"newest public release {public[0][0]} is ahead of CHANGELOG.md")
    pv = [v for v, _ in public]
    if pv != sorted(pv, key=key, reverse=True):
        bad("docs/changelog.md", "release headings are not newest first")

# ---- the changelog: lines meant for the public one are tagged `- [public] ` (from 0.5.0 on) ----
def changelog_sections():
    """[(heading, [lines])] for CHANGELOG.md, newest first."""
    out, cur = [], None
    for line in read("CHANGELOG.md").splitlines():
        if line.startswith("## "):
            cur = (line[3:].strip(), [])
            out.append(cur)
        elif cur is not None:
            cur[1].append(line)
    return out


def ver_key(v):
    return tuple(int(x) for x in v.split("."))


def public_state():
    """Tagged lines per section and the public bullet counts, shared with --public."""
    tagged, malformed = {}, []
    for head, lines in changelog_sections():
        mv = re.match(r"v(\d+\.\d+\.\d+)", head)
        if mv and ver_key(mv.group(1)) < (0, 5, 0):
            continue
        if not mv and head != "Unreleased":
            continue
        key = mv.group(1) if mv else "Unreleased"
        tagged[key] = [l for l in lines if l.startswith("- [public] ")]
        for l in lines:
            if re.match(r"- \[(?i:public)\]", l) and not l.startswith("- [public] "):
                malformed.append((key, l[:60]))
    pub = {}
    cur = None
    for line in read("docs/changelog.md").splitlines():
        m2 = re.match(r"## (\d+\.\d+\.\d+) · ", line)
        if m2:
            cur = m2.group(1)
            pub[cur] = 0
        elif cur and line.startswith("- "):
            pub[cur] += 1
    return tagged, malformed, pub


def awaiting():
    """Tagged lines not yet covered by a public release: everything newer than the newest public release >= 0.5.0."""
    tagged, _, pub = public_state()
    done = [v for v in pub if ver_key(v) >= (0, 5, 0)]
    floor = max(done, key=ver_key) if done else "0.5.0"
    out = []
    for k, lines in tagged.items():
        if k == "Unreleased" or ver_key(k) > ver_key(floor) or (not done and ver_key(k) >= (0, 5, 0)):
            out += lines
    return out


if "--public" in sys.argv:
    for l in awaiting():
        print(l)
    sys.exit(0)

tagged, malformed, pub_counts = public_state()
for k, l in malformed:
    bad("CHANGELOG.md", f"`{l}` in {k} is not exactly `- [public] ` at the start of the line")
prev_floor = (0, 5, 0)
released = sorted([k for k in tagged if k != "Unreleased"], key=ver_key)
for pv, n in pub_counts.items():
    if ver_key(pv) < (0, 5, 0):
        continue
    avail = sum(len(tagged[k]) for k in released if ver_key(k) <= ver_key(pv))
    if n < 1:
        bad("docs/changelog.md", f"release {pv} has no bullets")
    if avail == 0:
        bad("docs/changelog.md", f"release {pv} has a public entry but CHANGELOG.md has no `[public]` lines up to it")
for k in released:
    if k.split(".")[2] == "0" and k not in pub_counts and ver_key(k) >= (0, 5, 0):
        bad("docs/changelog.md", f"minor release {k} has no public entry")

# ---- the docs pages ----
pages = sorted(os.path.basename(f)[:-3] for f in glob.glob("docs/*.md") if not os.path.basename(f).startswith("_"))
orders = {}
for p in pages:
    o = front(read(f"docs/{p}.md"), "order")
    orders.setdefault(o, []).append(p)
for o, ps in orders.items():
    if len(ps) > 1:
        bad("docs/", f"pages {', '.join(ps)} share order {o}")
build = read("web/build.py")
m = re.search(r"GUIDE_GROUPS = \[(.*?)\n\]", build, re.S)
grouped = re.findall(r'"([\w-]+)"', " ".join(re.findall(r"\[(.*?)\]\)", m.group(1)))) if m else []
for p in pages:
    if p not in grouped:
        bad("web/build.py", f"GUIDE_GROUPS does not list docs page `{p}`")
for g in grouped:
    if g not in pages:
        bad("web/build.py", f"GUIDE_GROUPS lists `{g}`, which has no docs page")
nav = read("docs/_overview.md") + read("docs/_site.md") + read("docs/index.md")
for p in pages:
    if p not in ("index", "skills") and f"{p}.md" not in nav:
        bad("docs/", f"page `{p}` is not linked from the overview, the header or the footer")

# retired names: a renamed page, part or group must not survive in the words (scripts/retired-names.txt)
retired = [tuple(x.strip() for x in l.split("|", 1)) for l in read("scripts/retired-names.txt").splitlines() if l.strip() and not l.startswith("#") and "|" in l]
scan = glob.glob("docs/*.md") + glob.glob("library/**/*.md", recursive=True) + glob.glob("web/*.md") + ["README.md", "AGENTS.md", "CONTRIBUTING.md", "DESIGN.md"]
for f in sorted(scan):
    if f in ("docs/changelog.md",):
        continue
    txt = read(f)
    for old, new in retired:
        if old in txt:
            bad(f, f"still says \"{old}\"; now say {new} (scripts/retired-names.txt)")

# share images: one per docs page and active skill, none left over
og = {os.path.basename(f)[:-4] for f in glob.glob("web/assets/og/*.png")}
need = set(pages) | {f"skill-{n}" for n in active_names}
for n in sorted(need - og):
    bad("web/assets/og", f"missing {n}.png (run: node web/og/render.js {n})")
for n in sorted(og - need - {"default"} - {f"variant-{i:02d}" for i in range(1, 11)}):
    bad("web/assets/og", f"{n}.png belongs to no page or active skill (delete it)")

# ---- the roadmap: public page mirrors FUTURE.md ----
fut = read("FUTURE.md")
fv = re.findall(r"^\*\*(\d+\.\d+\.\d+)(?:\s*:|\s*\()", fut, re.M)
fv_next = re.search(r"^\*\*Next \((\d+\.\d+)\.x\)\*\*", fut, re.M)
rv = re.findall(r"^## (\d+\.\d+\.\d+):", read("docs/roadmap.md"), re.M)
if fv != rv:
    bad("docs/roadmap.md", f"release sections {rv} differ from FUTURE.md {fv}")
if fv_next and internal:
    cur = ".".join(internal[0][0].split(".")[:2])
    if fv_next.group(1) != cur:
        bad("FUTURE.md", f"'Next ({fv_next.group(1)}.x)' but the newest release is {internal[0][0]}")
if not re.search(r"^## Next", read("docs/roadmap.md"), re.M):
    bad("docs/roadmap.md", "missing the `## Next` section that mirrors FUTURE.md")
# skill size: a healthy range, not an exact number (see AGENTS.md rule 6)
SKILL_WORD_CAP = 900      # a SKILL.md over this must move reference material into templates/
IN_SHORT_WORD_CAP = 150   # the In short block is pasted into people's instructions
IN_SHORT_BULLET_CAP = 5
for n, _, t in active:
    words = len(t.split())
    if words > SKILL_WORD_CAP:
        bad(f"library/.../{n}/SKILL.md", f"{words} words, over the {SKILL_WORD_CAP} cap: move formats, checklists or reference lists into templates/ and link them")
    m = re.search(r"## In short\n(.*?)\n## ", t, re.S)
    if m:
        bullets = len(re.findall(r"^- ", m.group(1), re.M))
        if bullets > IN_SHORT_BULLET_CAP or len(m.group(1).split()) > IN_SHORT_WORD_CAP:
            bad(f"library/.../{n}/SKILL.md", f"In short has {bullets} bullets and {len(m.group(1).split())} words; keep it to {IN_SHORT_BULLET_CAP} bullets and {IN_SHORT_WORD_CAP} words because setup pastes it verbatim")

# ---- every skill has the same shape (AGENTS.md rules 5 to 7) ----
def sections(t):
    return re.findall(r"^## (.+)$", t, re.M)


for n, f, t in active:
    where = f"library/.../{n}/SKILL.md"
    secs = sections(t)
    if n != "working-style":
        for need in ("In short", "Example", "Done when", "Avoid"):
            if need not in secs:
                bad(where, f"missing the `## {need}` section")
        if "In short" in secs and secs.index("In short") != 0:
            bad(where, "`## In short` must be the first section")
        tail = [x for x in secs if x in ("Example", "Done when", "Avoid")]
        if tail != ["Example", "Done when", "Avoid"] or secs[-3:] != ["Example", "Done when", "Avoid"]:
            bad(where, "the last three sections must be Example, Done when, Avoid, in that order")
    fm = t.split("---")[1] if t.startswith("---") else ""
    if not front(t, "description").startswith("Use "):
        bad(where, "description must start with `Use `")
    for k in ("plain", "try"):
        if not front(t, k):
            bad(where, f"frontmatter is missing `{k}`")
    if not re.fullmatch(r"\d+", front(t, "version")):
        bad(where, "version must be a whole number")
    rv = front(t, "reviewed")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", rv) or rv > datetime.date.today().isoformat():
        bad(where, f"reviewed `{rv}` must be a past or present date as YYYY-MM-DD")
    if front(t, "status") not in ("active", "draft", "retired"):
        bad(where, f"status `{front(t, 'status')}` must be active, draft or retired")

# every file in templates/ is linked from its SKILL.md
for n, f, t in active:
    d = os.path.dirname(f)
    for tf in sorted(glob.glob(f"{d}/templates/*")):
        if os.path.basename(tf) not in t:
            bad(f"library/.../{n}/SKILL.md", f"does not link templates/{os.path.basename(tf)}")

# strictness page: each leveled skill sits in the row of its own level (level 3 notes skills are named as a group)
st = read("docs/strictness.md")
rows = {m.group(1): m.group(0) for m in re.finditer(r"^\| (\d)\. .*$", st, re.M)}
for n, f, t in active:
    lv = re.search(r"^\s*level:\s*(\d)", t, re.M)
    if not lv or n == "working-style":
        continue
    if f"`{n}`" in rows.get(lv.group(1), ""):
        continue
    other = [k for k, r in rows.items() if f"`{n}`" in r]
    if other:
        bad("docs/strictness.md", f"lists `{n}` at level {other[0]}, but its SKILL.md says level {lv.group(1)}")
    elif lv.group(1) != "3" or not os.path.basename(os.path.dirname(os.path.dirname(f))) == "notes":
        bad("docs/strictness.md", f"does not list `{n}` at level {lv.group(1)}")
build_py = read("web/build.py")
for var in ("WEB_EXAMPLES", "LITE_CORE"):
    mm = re.search(rf"^{var}\s*=\s*[\(\[](.*?)[\)\]]", build_py, re.S | re.M)
    for nm in re.findall(r'"([a-z-]+)"', mm.group(1)) if mm else []:
        if nm not in active_names:
            bad("web/build.py", f"{var} names `{nm}`, which is not an active skill")

# ---- install lines and addresses ----
host = re.search(r'"pattern":\s*"([^"]+)"', read("mcp/wrangler.jsonc")).group(1)
docs_md = [f for f in glob.glob("**/*.md", recursive=True) if not f.startswith(("node_modules", "mcp/node_modules", "site/", "plugin/blocks/skills/", "library/", "_templates/"))]
for f in docs_md:
    t = read(f)
    if f in ("CHANGELOG.md", "FUTURE.md"):
        continue
    for x in re.findall(r"/plugin marketplace add ([\w/@.-]+)", t):
        if x != "TheDataAreClean/blocks":
            bad(f, f"marketplace line adds `{x}`")
    for x in re.findall(r"/plugin install ([\w/@.-]+)", t):
        if x != "blocks@blocks":
            bad(f, f"install line uses `{x}`, expected blocks@blocks")
    for x in re.findall(r"https://(mcp\.[a-z.]*thedataareclean\.com)(/\S*)?", t):
        if x[0] != host:
            bad(f, f"connector host `{x[0]}` is not the deployed `{host}`")
        elif x[1] and not x[1].startswith("/mcp"):
            bad(f, f"connector path `{x[1]}` is not /mcp")

# ---- file hygiene ----
allowed_caps = {"README.md", "AGENTS.md", "CHANGELOG.md", "CONTRIBUTING.md", "DESIGN.md", "FUTURE.md", "SKILL.md", "LICENSE", "CHATGPT.md", "LISTING.md"}
for f in docs_md:
    b = os.path.basename(f)
    if b != b.lower() and b not in allowed_caps:
        bad(f, "file names are lowercase except the named root files (AGENTS.md rule 3)")

# ---- edits against the base branch: version bump and changelog ----
base = None
for cand in ("origin/main", "main"):
    if subprocess.run(["git", "rev-parse", "--verify", "-q", cand], capture_output=True).returncode == 0:
        base = cand
        break
if base:
    def sh(*a):
        return subprocess.run(a, capture_output=True, text=True).stdout
    changed = set(sh("git", "diff", "--name-only", f"{base}...HEAD").split()) | set(sh("git", "diff", "--name-only", "HEAD").split())
    skills_changed = [f for f in changed if re.fullmatch(r"library/[a-z]+/[a-z-]+/SKILL\.md", f) and os.path.exists(f)]
    for f in skills_changed:
        old = sh("git", "show", f"{base}:{f}")
        if not old:
            continue
        ov = re.search(r"^\s*version:\s*(\d+)", old, re.M)
        nv = re.search(r"^\s*version:\s*(\d+)", read(f), re.M)
        if ov and nv and int(nv.group(1)) <= int(ov.group(1)):
            bad(f, f"edited but version is still {nv.group(1)} (AGENTS.md rule 8)")
    for f in skills_changed:
        old = sh("git", "show", f"{base}:{f}")
        if not old:
            continue
        ow, nw = len(old.split()), len(read(f).split())
        if ow and nw > ow * 1.10:
            warn(f, f"grew {ow} to {nw} words (over 10%); check it still earns its place, or move reference material to templates/")
        ex = os.path.join(os.path.dirname(f), "examples.md")
        if os.path.exists(ex) and ex not in changed:
            warn(f, "changed but its examples.md did not; check the examples still match")
    if skills_changed and "CHANGELOG.md" not in changed:
        bad("CHANGELOG.md", "a SKILL.md changed but CHANGELOG.md did not (AGENTS.md rule 8)")
    if skills_changed and not any(f.startswith("plugin/") for f in changed):
        bad("plugin/", "a SKILL.md changed but the plugin did not: run python3 scripts/build-packs.py")

# skills past their 90-day review date (never fails; the Skill health page lists the same dates)
for n, f, t in active:
    try:
        age = (datetime.date.today() - datetime.date.fromisoformat(front(t, "reviewed"))).days
    except ValueError:
        continue
    if age > 90:
        warn(f, f"last reviewed {age} days ago (over 90)")
if warnings:
    print(f"{len(warnings)} warning(s), not failures:")
    for w in warnings:
        print("  ~ " + w)

if problems:
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print("  - " + p)
    sys.exit(1)
print(f"Docs agree: {N} skills, version {internal[0][0] if internal else '?'}, {len(pages)} pages, roadmap mirrors FUTURE.md.")
