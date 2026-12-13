#!/usr/bin/env python3
"""Build the site in site/ from docs/*.md, library/ (the skills) and web/assets. Standard library only.

Run from anywhere:  python3 web/build.py
Output: site/<page>.html (website pages) and site/docs/ (docs pages, skills, raw .md), site/start.md (for assistants),
site/search.json, site/llms.txt, site/assets/
"""
import atexit, html, json, os, re, shutil, tempfile

SITE = "https://blocks.thedataareclean.com"
REPO = "TheDataAreClean/blocks"          # public GitHub repo, for the download link
WEB = os.path.dirname(os.path.abspath(__file__))   # this folder: the build, the styles, the icons
ROOT = os.path.dirname(WEB)                          # the repository
LIB = os.path.join(ROOT, "library")                  # the skills
OUT = os.path.join(ROOT, "site")                     # build output, never edited

ORDER = ["core", "roles", "documents", "edits", "meta", "notes"]
TEMPLATES = {"document-formats", "meeting-notes", "status-update", "agenda", "reading-notes"}
SPECIALIST = {"vault-setup", "plugins-and-themes", "data-and-views", "backup-and-sync", "move-notes", "notes-maintenance"}
MAINTENANCE = {"improve-skill", "new-skill", "learn"}
PROMPT = f"Set me up using {SITE}/start.md"


def load():
    skills = []
    for cat in ORDER:
        d = os.path.join(LIB, cat)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            p = os.path.join(d, name, "SKILL.md")
            if not os.path.isfile(p):
                continue
            text = open(p, encoding="utf-8").read()
            m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
            front, body = m.group(1), m.group(2).strip()
            desc = re.search(r'^description:\s*"(.*)"\s*$', front, re.M).group(1).replace('\\"', '"')
            status = (re.search(r"^\s*status:\s*(\w+)", front, re.M) or [None, "active"])[1]
            if status == "retired":
                continue
            tdir = os.path.join(d, name, "templates")
            if os.path.isdir(tdir):  # inline templates so one page holds everything
                for t in sorted(os.listdir(tdir)):
                    tb = open(os.path.join(tdir, t), encoding="utf-8").read().strip()
                    tb = re.sub(r"^# ", "### Template: ", tb, count=1)
                    body += "\n\n" + tb
                body = re.sub(r"\[([^\]]+)\]\(templates/[^)]+\)", r"\1", body)
            prof = os.path.join(d, name, "profile.example.md")
            profile = open(prof, encoding="utf-8").read().strip() if os.path.isfile(prof) else ""
            exf = os.path.join(d, name, "examples.md")  # thorough worked examples, shown on the skill page, not in the pasted setup
            examples = re.sub(r"^# .*\n+", "", open(exf, encoding="utf-8").read().strip(), count=1) if os.path.isfile(exf) else ""
            def field(k):  # website copy kept in the skill's own frontmatter: plain (card text) and try (a phrase to say)
                m = re.search(r'^\s*' + k + r':\s*"(.*)"\s*$', front, re.M)
                return m.group(1).replace('\\"', '"') if m else ""
            lm = re.search(r"^\s*level:\s*(\d+)\s*$", front, re.M)
            def plain_field(k):  # unquoted metadata values
                m = re.search(r"^\s*" + k + r":\s*(\S+)\s*$", front, re.M)
                return m.group(1) if m else ""
            skills.append(dict(name=name, cat=cat, desc=desc, body=body, profile=profile, examples=examples, specialist=name in SPECIALIST,
                               plain=field("plain") or desc, tryit=field("try"), version=plain_field("version"), reviewed=plain_field("reviewed"), status=plain_field("status"), level=int(lm.group(1)) if lm else 0))
    return skills


# ---------- tiny markdown to HTML (the subset these files use) ----------
def inline(s):
    codes = []
    def keep(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return f"\x00{len(codes) - 1}\x00"
    s = re.sub(r"`([^`]+)`", keep, s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])[_*]([^_*]+)[_*](?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", t).lower()).strip("-") or "section"


def md(text, shift=1, heads=None):
    out, lines, i = [], text.split("\n"), 0
    stack = []  # open list tags with indent

    def close_lists(level=-1):
        while stack and stack[-1][1] > level:
            out.append(f"</li></{stack.pop()[0]}>")

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            close_lists()
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre tabindex=0><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{1,4}) (.*)", ln)
        if m:
            close_lists()
            n = len(m.group(1)) + shift
            hid = ""
            if heads is not None:
                hid = slug(m.group(2))
                while any(h[1] == hid for h in heads):
                    hid += "-2"
                if n in (2, 3):
                    heads.append((n, hid, re.sub(r"[`*]", "", m.group(2))))
                hid = f' id="{hid}"'
            out.append(f"<h{n}{hid}>" + inline(m.group(2)).replace(" // ", "<br>") + f"</h{n}>")
            i += 1
            continue
        if ln.startswith("|"):
            close_lists()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            t = "<div class=table><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table></div>")
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.) (.*)", ln)
        if m:
            ind, tag = len(m.group(1)), ("ol" if m.group(2)[0].isdigit() else "ul")
            while stack and stack[-1][1] > ind:
                out.append(f"</li></{stack.pop()[0]}>")
            if stack and stack[-1][1] == ind and stack[-1][0] != tag:
                out.append(f"</li></{stack.pop()[0]}>")
            if stack and stack[-1][1] == ind:
                out.append("</li><li>")
            else:
                num = re.match(r"\d+", m.group(2))
                st = f" start={num.group(0)}" if num and num.group(0) != "1" else ""
                out.append(f"<{tag}{st}><li>")
                stack.append((tag, ind))
            out.append(inline(m.group(3)))
            i += 1
            continue
        if not ln.strip():
            if not (stack and i + 1 < len(lines) and re.match(r"^\s*([-*]|\d+\.) ", lines[i + 1])):
                close_lists()
            i += 1
            continue
        if stack and ln.startswith(" "):
            out.append(" " + inline(ln.strip()))
            i += 1
            continue
        close_lists()
        para = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||```|\s*([-*]|\d+\.) )", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    close_lists()
    return "\n".join(out)



# ---------- site ----------
GROUPS = [  # (label, intro, test): one group for each folder in library/ (core and meta are handled apart)
    ("Roles", "Ways of working. Pick the ones that match what you do.", lambda s: s["cat"] == "roles"),
    ("Tasks", "Jobs you do on your own text and thinking. Load one when the task fits.", lambda s: s["cat"] == "edits"),
    ("Templates", "Give your own notes a fixed shape: a document, meeting notes, an update.", lambda s: s["cat"] == "documents"),
    ("Notes", "Keep your notes and records in good order. Obsidian is the example; most work in any tool.", lambda s: s["cat"] == "notes"),
    ("Behind the scenes", "These run the setup and the learning. You just say the words.", lambda s: s["cat"] == "meta"),
]
CATCOL = {"core": "red", "roles": "blue", "documents": "yellow", "edits": "green", "meta": "purple", "notes": "cyan"}
HEAD_JS = "<script>try{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>"
CSS_FILES = ["tokens.css", "site.css", "parts.css", "skin.css"]
WEB_CSS = ["tokens.css", "site.css", "parts.css", "web.css", "skin.css"]
SITE_PAGES = {"index", "start", "principles", "examples", "skills", "changelog", "style", "reference"}  # shown as website pages, and again as docs pages under /docs/
E_ = html.escape
BUNDLE = {}  # filled by bundle_assets(): {"docs": "/assets/docs.<hash>.css", "web": ..., "js": ...}


def bundle_assets():
    """One stylesheet per layout and one script, each named by a hash of its content, so a page makes 3 requests
    instead of 8 and the files can be cached for good. The sources in web/assets stay readable."""
    import hashlib
    rd = lambda f: open(os.path.join(WEB, "assets", f), encoding="utf-8").read()
    mini = lambda t: re.sub(r"\s*([{};:,>])\s*", r"\1", re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/", "", t, flags=re.S))).replace(";}", "}")
    fonts = rd("fonts/fonts.css")
    out = {}
    for key, files, ext in (("docs", CSS_FILES, "css"), ("web", WEB_CSS, "css"), ("js", ["site.js"], "js")):
        text = mini(fonts) + "".join(mini(rd(f)) for f in files) if ext == "css" else rd(files[0])
        name = f"{key}.{hashlib.sha1(text.encode()).hexdigest()[:8]}.{ext}"
        out[name] = text
        BUNDLE[key] = "/assets/" + name
    return out


def title(s):
    return s["name"].replace("-", " ").capitalize()


def skill_url(s):
    return f"docs/skills/{s['name']}.html"


def group_of(s):
    return "Always on" if s["cat"] == "core" else next(l for l, _, t in GROUPS if t(s))


def skill_map(skills):
    out = ""
    for label, intro in [("Always on", "Applies to every task.")] + [(g[0], g[1]) for g in GROUPS]:
        items = [s for s in skills if group_of(s) == label]
        out += f"<h3>{label}</h3><p class=muted>{E_(intro)}</p><ul class=skmap>" + "".join(f'<li><a href="/{skill_url(s)}">{title(s)}</a></li>' for s in items) + "</ul>"
    return out


LEVELS = {1: "Marks only", 2: "Answers from your material", 3: "Changes files only with your yes"}


def level_badge(s, tag="small"):
    """A short text label for a skill's strictness level. Text, never colour alone."""
    return f'<{tag} class=lvl>Level {s["level"]}: {LEVELS[s["level"]]}</{tag}>' if s.get("level") in LEVELS else ""


def card(s):
    extra = "<small>Asks a few questions</small>" if s["profile"] else ""
    c = CATCOL.get(s["cat"], "magenta")
    return f'<a class=card style="--c:var(--{c});--on:var(--on-{c})" href="/{skill_url(s)}"><b>{title(s)}</b><span>{E_(s["plain"])}</span>{level_badge(s)}{extra}</a>'


def groups_html(skills):
    out = ""
    core = [s for s in skills if s["cat"] == "core"]
    out += f'<div class=group><h3>Always on</h3><p>Applies to every task.</p><div class=cards>{"".join(card(s) for s in core)}</div></div>'
    for label, intro, test in GROUPS:
        items = [s for s in skills if test(s) and s["cat"] != "core"]
        cards = f'<div class=cards>{"".join(card(s) for s in items)}</div>'
        if label == "Specialist":
            out += f'<details class=group><summary>{label} ({len(items)})</summary><p>{intro}</p>{cards}</details>'
        else:
            out += f'<div class=group><h3>{label}</h3><p>{intro}</p>{cards}</div>'
    return out


def chips(items, label="Filter"):
    """A row of filter buttons. items: (key, label). The script in site.js shows only the matching [data-g] blocks."""
    return (f'<div class=chips role=group aria-label="{label}"><button class="chip on" type=button data-f=all>All</button>'
            + "".join(f'<button class=chip type=button data-f="{k}">{E_(t)}</button>' for k, t in items) + "</div>")


STARTER = ("working-style", "edit-text", "summarise", "notes-practice")


def skills_picker(skills):
    """The website skills list: a starter strip, filter chips, and one group for each folder. Filter chips show one group at a time."""
    cols = {"Always on": "red", "Roles": "blue", "Tasks": "green", "Templates": "yellow", "Notes": "cyan", "Behind the scenes": "purple"}
    by = {s["name"]: s for s in skills}
    row = lambda s: f'<li><a class=skrow href="/{skill_url(s)}"><span class=sr-t><b>{title(s)}</b><span>{E_(s["plain"])}</span>{level_badge(s)}</span><span class=sr-go aria-hidden="true">{icon("arrow_forward")}</span></a></li>'
    groups = [(l, i, [s for s in skills if t(s) and s["cat"] != "core"]) for l, i, t in GROUPS]
    start = [by[n] for n in STARTER if n in by]
    out = '<div class=skpick>' + chips([(slug(l), l) for l, _, _ in GROUPS], "Show one group")
    out += (f'<div class=skgroup data-g=start style="--c:var(--accent);--on:var(--on-accent)"><h3><i></i>Start with these</h3><p>Working style is always on. The other three are what most people pick first.</p>'
            f'<ul class=skrows>{"".join(row(s) for s in start)}</ul></div>')
    for label, intro, items in groups:
        c = cols[label]
        rows = "".join(row(s) for s in items)
        out += (f'<div class=skgroup data-g="{slug(label)}" style="--c:var(--{c});--on:var(--on-{c})"><h3><i></i>{label}</h3><p>{intro}</p>'
                f'<ul class=skrows>{rows}</ul></div>')
    return out + "</div>"


def docs_cta():
    return (f'<a class="go go-docs" href="/docs/index.html"><span class=go-n>Docs</span><b>Read the full documentation</b>'
            f'<span class=go-d>Every skill in detail, how setup works, and the reference for each part.</span><i aria-hidden="true">{icon("arrow_forward")}</i></a>')


WEB_EXAMPLES = ["meeting-notes", "writer", "explain", "researcher", "decide", "working-style", "workspace-rules"]  # the seven shown on the website; the docs page lists them all


def examples_widget(h, only=None):
    """The examples page as one numbered list: a title, the sentence to say, what it does, and a link to the skill's guide."""
    parts = re.split(r'(?=<h3 id=")', h)
    pre, items = parts[0], parts[1:]
    tail = ""
    if items and "<h2" in items[-1]:  # a closing section after the last example
        items[-1], tail = items[-1].split("<h2", 1)
        tail = "<h2" + tail
    cols = ["blue", "green", "yellow", "cyan", "red", "purple", "orange"]
    out = ""
    if only:
        skill_of = lambda it: (re.search(r"<strong>Skill:?</strong>\s*(?:<[^>]+>)*([\w-]+)", it) or [0, ""])[1]
        items = [it for it in items if skill_of(it) in only]
    for n, it in enumerate(items, 1):
        hm = re.match(r'<h3 id="([^"]+)">(.*?)</h3>(.*)', it, re.S)
        if not hm:
            continue
        hid, ttl, body = hm.groups()
        f = {re.sub(r"[: ]+$", "", a).lower(): b.strip() for a, b in re.findall(r"<li>\s*<strong>([^<]+)</strong>\s*(.*?)</li>", body, re.S)}
        sm = re.match(r'^&quot;(.*?)&quot;|^"(.*?)"', f.get("you say", ""), re.S)
        say = (sm.group(1) or sm.group(2)) if sm else f.get("you say", "")
        sk = re.sub(r"<[^>]+>", "", f.get("skill", "")).strip()
        no = f.get("it won" + chr(39) + "t", "")
        c = cols[(n - 1) % len(cols)]
        more = f'<a class=ex-more href="/docs/skills/{sk}.html">Skill guide{icon("arrow_forward")}</a>' if sk else ""
        out += (f'<li class=exi style="--c:var(--{c});--on:var(--on-{c})"><em>{n}</em><div><h3 id="{hid}">{ttl}</h3>'
                f'<div class=exq><p id=ex-{n}>&ldquo;{say}&rdquo;</p>{copy_btn("Copy", f"ex-{n}", "ghost")}</div>'
                f'<p class="exr exr-do"><b>{icon("check")}It will</b><span>{f.get("it does", "")[:1].upper() + f.get("it does", "")[1:]}</span></p>'
                + (f'<p class="exr exr-no"><b>{icon("close")}It won&rsquo;t</b><span>{no[:1].upper() + no[1:]}</span></p>' if no else "")
                + f'<p class=exd>{more}</p></div></li>')
    return pre, f'<ol class=exlist>{out}</ol>' + (f'<div class=exturn>{tail}</div>' if tail else "")


def load_docs():
    docs = []
    d = os.path.join(ROOT, "docs")
    for f in sorted(os.listdir(d)):
        if not f.endswith(".md") or f.startswith("_"):
            continue
        m = re.match(r"---\n(.*?)\n---\n(.*)", open(os.path.join(d, f), encoding="utf-8").read(), re.S)
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        name = f[:-3]
        ov = os.path.join(d, "_overview.md")  # the docs overview has its own, more reference-like text
        dbody = open(ov, encoding="utf-8").read().strip() if name == "index" and os.path.exists(ov) else None
        docs.append(dict(dbody=dbody, name=name, url="index.html" if name == "index" else f"{name}.html", title=fm["title"],
                         desc=fm["description"], order=int(fm["order"]), body=m.group(2).strip(),
                         durl="docs/" + ("index.html" if name == "index" else f"{name}.html"),
                         label="Overview" if name == "index" else re.sub(r"^# ", "", m.group(2).strip().split("\n")[0])))
    return sorted(docs, key=lambda x: x["order"])


def site_config():
    """Header links and footer words, read from docs/_site.md so they can be edited as markdown."""
    text = open(os.path.join(ROOT, "docs", "_site.md"), encoding="utf-8").read()
    def links(block):
        return [(a, b.replace("{repo}", f"https://github.com/{REPO}")) for a, b in re.findall(r"^- \[([^\]]+)\]\(([^)]+)\)", block, re.M)]
    sec = lambda name: (re.search(r"^#{2,3} " + name + r"\n(.*?)(?=^#{2,3} |\Z)", text, re.M | re.S) or [0, ""])[1]
    foot = sec("Footer")
    made = re.search(r"^Made by: \[([^\]]+)\]\(([^)]+)\)", foot, re.M)
    tag = re.search(r"^Tagline: (.*)$", foot, re.M)
    return dict(header=links(sec("Header")), tagline=tag.group(1).strip() if tag else "", made=(made.group(1), made.group(2)) if made else None,
                cols=[(t, links(b)) for t, b in re.findall(r"^### ([^\n]+)\n(.*?)(?=^### |\Z)", text[text.index("## Footer"):], re.M | re.S)])


def site_href(target):
    """A page file name becomes its address: website pages at the root, the rest under /docs/."""
    if re.match(r"^(https?:|/)", target):
        return target
    m = re.fullmatch(r"([\w-]+)\.md(#.*)?", target)
    if not m:
        raise SystemExit(f"docs/_site.md: bad link {target}")
    return f"/{'' if m.group(1) in SITE_PAGES else 'docs/'}{m.group(1)}.html{m.group(2) or ''}"


GUIDE_GROUPS = [  # the guide pages, in reading order (a page not listed here lands in "More")
    ("Start", ["index", "start", "set-up-yourself", "connect"]),
    ("How it works", ["principles", "examples", "skills", "skill-health", "strictness", "how-it-learns", "other-tools"]),
    ("Help", ["faq", "stuck"]),
    ("For contributors", ["reference", "style"]),
    ("Project", ["changelog", "roadmap", "accessibility", "privacy", "terms"]),
]


def guide_groups(docs):
    """[(label, [pages])] for the guide, so the sidebar and the previous/next links share one order."""
    by = {p["name"]: p for p in docs}
    groups = [(label, [by[n] for n in names if n in by]) for label, names in GUIDE_GROUPS]
    rest = [p for p in docs if not any(p["name"] in names for _, names in GUIDE_GROUPS)]
    return groups + ([("More", rest)] if rest else [])


def nav_html(docs, skills, cur):
    def a(href, text):
        c = ' aria-current="page"' if href == cur else ""
        return f'<a href="/{href}"{c}>{E_(text)}</a>'
    out = "".join(f"<h2>{label}</h2>" + "".join(a(p["durl"], p["label"]) for p in pages) for label, pages in guide_groups(docs))
    for label in ["Always on"] + [g[0] for g in GROUPS]:
        items = [s for s in skills if group_of(s) == label]
        links = "".join(a(skill_url(s), title(s)) for s in items)
        if label == "Always on":
            out += f"<h2>{label}</h2>" + links
        else:  # a group folds away; the one holding the current page starts open (works without JavaScript)
            opened = " open" if any(skill_url(s) == cur for s in items) else ""
            out += f"<details class=grp{opened}><summary>{label}<small>{len(items)}</small></summary>{links}</details>"
    return out


def head_meta(p, cur_url, web=False):
    """Title (blocks · Page), description, canonical URL and the tags that give a link a preview card."""
    name = p.get("name", "")
    if not web and cur_url.startswith("docs/"):
        ttl = "blocks · Docs" if cur_url == "docs/index.html" else "blocks · Docs · " + p["title"]  # every docs page: blocks · Docs · Page
    else:
        ttl = "blocks · " + p["title"]
    # a website page also exists under /docs/; the website copy is the canonical one
    canon_src = "/" + (p["url"] if web or name in SITE_PAGES else cur_url)
    if not web and name in SITE_PAGES:
        canon_src = "/" + name + ".html"
    canon = SITE + clean_url(canon_src)
    img_name = name if os.path.exists(os.path.join(WEB, "assets", "og", name + ".png")) else "default"
    img = f"{SITE}/assets/og/{img_name}.png"
    d = E_(p["desc"])
    t = E_(ttl)
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else ""
    canon_tag = "" if p.get("noindex") else f'<link rel="canonical" href="{canon}">'
    alt = E_(f"blocks: {p['title']}")
    ld = {"@context": "https://schema.org", "@type": "WebSite" if canon == SITE + "/" else "WebPage", "name": ttl, "description": p["desc"], "url": canon, "inLanguage": "en",
          "isPartOf": {"@type": "WebSite", "name": "blocks", "url": SITE + "/"}, "publisher": {"@type": "Organization", "name": "TheDataAreClean", "url": "https://thedataareclean.com"}}
    if canon == SITE + "/":
        ld.pop("isPartOf")
    jsonld = "" if p.get("noindex") else '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"
    return (f'<title>{t}</title><meta name="description" content="{d}">{robots}{canon_tag}'
            f'<meta name="author" content="TheDataAreClean"><meta name="color-scheme" content="light dark"><meta name="application-name" content="blocks">'
            f'<meta property="og:site_name" content="blocks"><meta property="og:type" content="website"><meta property="og:locale" content="en_GB"><meta property="og:title" content="{t}">'
            f'<meta property="og:description" content="{d}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{img}">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{alt}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{img}"><meta name="twitter:image:alt" content="{alt}">'
            f'<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">{jsonld}' + ('<link rel="alternate" type="application/rss+xml" title="blocks changelog" href="/changelog/rss.xml">' if name == "changelog" else ""))


def crumbs(p, skills):
    """Where this page sits: Docs / Skills / Group / Skill, or Docs / Page. None on the docs overview."""
    cur, name = p["url"], p.get("name", "")
    if not cur.startswith("docs/") or cur == "docs/index.html":
        return ""
    trail = [("Docs", "/docs/")]
    if name.startswith("skill-"):
        sk = next((x for x in skills if x["name"] == name[6:]), None)
        trail += [("Skills", "/docs/skills.html")] + ([(group_of(sk), None)] if sk else [])
    trail.append((p["title"], None))
    parts = [f'<a href="{h}">{E_(t)}</a>' if h else (f'<span aria-current="page">{E_(t)}</span>' if i == len(trail) - 1 else f"<span>{E_(t)}</span>") for i, (t, h) in enumerate(trail)]
    return '<nav class=crumb aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"


def page(p, body, heads, docs, skills, seq):
    cur = p["url"]
    cfg = site_config()
    docs_made = f' · Made by <a href="{cfg["made"][1]}">{cfg["made"][0]}{icon("open_in_new")}</a>' if cfg["made"] else ""
    i = next((k for k, x in enumerate(seq) if x["url"] == cur), None)
    pager = ""
    if i is not None and cur != "index.html":
        pv, nx = seq[i - 1] if i else None, seq[i + 1] if i + 1 < len(seq) else None
        pager = '<div class=pager>' + (f'<a href="/{pv["url"]}"><small>{icon("arrow_back")}Previous</small>{E_(pv["t"])}</a>' if pv else "<span></span>")
        pager += (f'<a class=next href="/{nx["url"]}"><small>Next{icon("arrow_forward")}</small>{E_(nx["t"])}</a>' if nx else "<span></span>") + "</div>"
    md = "/start.md" if cur == "docs/start.html" else "/" + cur[:-5] + ".md" if cur.startswith("docs/") and cur.endswith(".html") else ""
    plain = f'<p class=plainbtn><button class="btn" type=button data-md="{md}">{icon("content_copy")}{icon("check")}<span class=t>Copy as plain text</span><span class=t2>Copied</span></button></p>' if md else ""
    pager = plain + pager
    toc = ""
    if len(heads) > 1:
        toc = "<aside class=toc aria-label='On this page'><b>On this page</b>" + "".join(
            f'<a class=l{n} href="#{h}">{E_(t)}</a>' for n, h, t in heads) + "</aside>"
    css = f'<link rel="stylesheet" href="{BUNDLE["docs"]}">'
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{head_meta(p, cur)}
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#100F0F" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="alternate" type="text/markdown" href="{SITE}/start.md">{HEAD_JS}
<link rel="preload" href="/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>{css}</head>
<body><a class=skip href="#main">Skip to content</a>
<header class=top><div class=in><button class="iconbtn menubtn" type=button aria-label="Menu" aria-expanded=false>{icon("menu")}</button>
<a class=brand href="/" aria-label="blocks home">{logo_svg()}</a>
<a class=doclabel href="/docs/"{' aria-current="page"' if cur.startswith("docs/") else ""}>Docs</a>
<a class="btn primary hdr-cta docs-cta" href="/start/">Set me up</a><div class=search><button class="iconbtn searchbtn" type=button aria-label="Search" aria-expanded=false aria-controls=sbox>{icon("search")}</button>
<div class=sbox id=sbox role=search hidden><input type=search placeholder="Search the docs" aria-label="Search the site" autocomplete=off><div class=results></div></div></div>
{theme_btn()}</div></header>
<div class=layout><nav class=side aria-label="Site"><a class="btn primary menu-cta" href="/start/">Set me up</a>{nav_html(docs, skills, cur)}</nav>
<main class=article id=main>{crumbs(p, skills)}{body}{pager}</main>{toc}</div>
{cta_band(p)}
<button class="iconbtn totop" type=button aria-label="Back to top" hidden>{icon("arrow_downward")}</button>
<footer><div class=in>{cfg["tagline"]} {" · ".join(f'<a href="{site_href(h)}">{t}</a>' for _, items in cfg["cols"][1:] for t, h in items if t in ("GitHub", "Privacy", "Terms"))}{docs_made}</div></footer>
<script src="{BUNDLE["js"]}" defer></script></body></html>
"""



def icon(name, cls="ic"):
    """A Material Symbol (outlined, weight 400, Apache-2.0), inlined from web/icons/<name>.svg so it takes the text colour."""
    d = re.search(r' d="([^"]+)"', open(os.path.join(WEB, "icons", name + ".svg"), encoding="utf-8").read()).group(1)
    return f'<svg class="{cls}" viewBox="0 -960 960 960" aria-hidden="true"><path d="{d}"/></svg>'


THEME_BTN = '<button class="iconbtn theme" type=button aria-label="Switch theme"><span class=i-d>' + "{dark}" + '</span><span class=i-l>' + "{light}" + '</span></button>'


def copy_btn(label, target="", kind="primary"):
    t = f" data-copy={target}" if target else ""
    return f'<button class="btn {kind}" type=button{t}>{icon("content_copy")}{icon("check")}<span class=t>{label}</span><span class=t2>Copied</span></button>'


def theme_btn():
    return THEME_BTN.replace("{dark}", icon("dark_mode")).replace("{light}", icon("light_mode"))


def brick_svg(x, y, n, c, attrs=""):
    """One brick on a 16px grid: studs with a lit top, a lit top edge, a shaded base."""
    studs = "".join(f'<rect x="{x + 3 + i * 16}" y="{y - 5}" width="10" height="5" fill="var(--{c})"/>'
                    f'<rect x="{x + 3 + i * 16}" y="{y - 5}" width="10" height="2" fill="#fff" opacity=".28"/>' for i in range(n))
    return (f'<g {attrs}>{studs}<rect x="{x}" y="{y}" width="{n * 16}" height="24" fill="var(--{c})"/>'
            f'<rect x="{x}" y="{y}" width="{n * 16}" height="3" fill="#fff" opacity=".22"/>'
            f'<rect x="{x}" y="{y + 19}" width="{n * 16}" height="5" fill="#000" opacity=".16"/></g>')


def scene():
    """A small pile of bricks that drop in, a leaning one, a standing one, and one about to snap on."""
    g = lambda d, inner, rot="": f'<g class=b style="--d:{d}s">{inner}</g>'
    plate = '<rect x="0" y="176" width="360" height="8" fill="var(--ui)"/>' + "".join(f'<rect x="{3 + i * 16}" y="171" width="10" height="5" fill="var(--ui3)"/>' for i in range(22))
    parts = [
        g(.0, brick_svg(16, 152, 4, "blue")),
        g(.1, brick_svg(80, 152, 2, "red")),
        g(.2, brick_svg(112, 152, 3, "yellow")),
        g(.3, brick_svg(32, 128, 3, "green")),
        g(.4, brick_svg(96, 128, 2, "magenta")),
        g(.5, brick_svg(48, 104, 2, "purple")),
        g(.6, brick_svg(160, 152, 2, "cyan")),
        g(.7, f'<g transform="rotate(-16 200 150)">{brick_svg(176, 128, 3, "orange")}</g>'),
        g(.8, f'<g transform="rotate(90 322 152)">{brick_svg(298, 140, 3, "yellow")}</g>'),
        g(.9, f'<g transform="rotate(-8 256 168)">{brick_svg(232, 152, 2, "green")}</g>'),
    ]
    ghost = '<rect x="104" y="80" width="32" height="24" fill="none" stroke="var(--tx2)" stroke-width="1.5" stroke-dasharray="4 3"/>'
    floating = f'<g class=float><g transform="rotate(14 120 56)">{brick_svg(96, 44, 2, "red")}</g></g>'
    return ('<svg class=scene viewBox="0 0 360 184" role="img" aria-label="A pile of coloured bricks, one about to snap on">'
            + plate + "".join(parts) + ghost + floating + "</svg>")



def scene_404():
    """4 0 4 in bricks. The 0 has fallen apart: a dashed outline, a small pile on the baseplate and one brick about to snap back on."""
    glyph = {"4": ["X.X", "X.X", "XXX", "..X", "..X"], "0": ["XXX", "X.X", "X.X", "X.X", "XXX"]}
    out, n = "", 0
    plate = '<rect x="0" y="152" width="224" height="8" fill="var(--ui)"/>' + "".join(f'<rect x="{3 + i * 16}" y="147" width="10" height="5" fill="var(--ui3)"/>' for i in range(14))
    for ox, ch, col in ((8, "4", "blue"), (168, "4", "purple")):
        for r, row in enumerate(glyph[ch]):
            for c, cell in enumerate(row):
                if cell == "X":
                    out += f'<g class=b style="--d:{n * .05:.2f}s">{brick_svg(ox + c * 16, 12 + r * 29, 1, col)}</g>'
                    n += 1
    ghost = "".join(f'<rect x="{88 + c * 16}" y="{12 + r * 29}" width="16" height="24" fill="none" stroke="var(--tx2)" stroke-width="1" stroke-dasharray="3 3" opacity=".6"/>'
                    for r, row in enumerate(glyph["0"]) for c, cell in enumerate(row) if cell == "X")
    pile = (f'<g class=b style="--d:.8s">{brick_svg(88, 128, 2, "yellow")}</g><g class=b style="--d:.9s">{brick_svg(124, 128, 1, "orange")}</g>'
            f'<g class=b style="--d:1s"><g transform="rotate(-12 106 120)">{brick_svg(92, 99, 1, "green")}</g></g>'
            f'<g class=b style="--d:1.1s"><g transform="rotate(-10 150 140)">{brick_svg(142, 128, 1, "cyan")}</g></g>')
    floating = f'<g class=float><g transform="rotate(14 112 8)">{brick_svg(96, 4, 2, "red")}</g></g>'
    return ('<svg class=scene viewBox="0 0 224 160" role="img" aria-label="The number 404 in bricks. The zero has fallen apart, and one brick floats above it">'
            + plate + out + ghost + pile + floating + "</svg>")


def tokens():
    css = open(os.path.join(WEB, "assets", "tokens.css"), encoding="utf-8").read()
    grab = lambda blk: dict(re.findall(r"--([\w-]+):(#[0-9A-Fa-f]{6})", blk))
    light = grab(re.search(r":root\{(.*?)\}", css, re.S).group(1))
    dark = dict(light)
    dark.update(grab(re.search(r"\[data-theme=dark\]\{(.*?)\}", css, re.S).group(1)))
    return light, dark


def tv(name):
    """A token's value, read from tokens.css when the site is built, so the Style page cannot drift from the real site."""
    css = open(os.path.join(WEB, "assets", "tokens.css"), encoding="utf-8").read()
    root = re.search(r":root\{(.*?)\}", css, re.S).group(1)
    m = re.search(re.escape(name) + r":([^;}]+)", root)
    if not m:
        raise SystemExit(f"token {name} is not in tokens.css")
    return m.group(1).strip()


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


BRICKS = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta"]


def ds_colour():
    light, dark = tokens()
    out = '<div class=ds-grid>'
    for n, label in [("bg", "Page"), ("bg2", "Surface"), ("ui", "Divider"), ("ui3", "Border"), ("tx", "Text"), ("tx2", "Secondary text")]:
        out += f'<div class=ds-sw><div class=ds-chip style="background:var(--{n});border:1px solid var(--ui3)"></div><b>{label}</b><code>--{n}</code></div>'
    out += "</div><div class=ds-grid>"
    bad = []
    for c in BRICKS + ["accent"]:
        name = "magenta" if c == "accent" else c
        on = f"on-{name}" if c != "accent" else "on-accent"
        rl, rd = ratio(light[name], light[on]), ratio(dark[name], dark[on])
        if rl < 4.5 or rd < 4.5:
            bad.append(f"{c} {rl:.1f}/{rd:.1f}")
        out += (f'<div class=ds-sw><div class=ds-chip style="background:var(--{name});color:var(--{on})">Aa</div>'
                f'<b>{c.capitalize()}</b><code>--{name}</code><span>light {rl:.1f}:1<br>dark {rd:.1f}:1</span></div>')
    for lbl, bg, fg in [("Text on page", "bg", "tx"), ("Text on surface", "bg2", "tx"), ("Secondary on page", "bg", "tx2"), ("Secondary on surface", "bg2", "tx2"), ("Accent on page", "bg", "magenta")]:
        rl, rd = ratio(light[bg], light[fg]), ratio(dark[bg], dark[fg])
        floor = 4.5 if fg == "magenta" else 7.0  # body and secondary text: 7:1; links and accents: 4.5:1
        if rl < floor or rd < floor:
            bad.append(f"{lbl} {rl:.1f}/{rd:.1f} (needs {floor}:1)")
    if bad:
        raise SystemExit("contrast too low: " + ", ".join(bad))
    out += "</div>"
    return out


def ds_type():
    rows = [("Display", "--fs-display", "clamp(2.5rem, 6vw, 4rem)", "Website page titles", "h1 class=dd"), ("Page title", "--fs-3xl", "clamp(2rem, 6vw, 2.6rem)", "Docs page titles", "h1"),
            ("Large", "--fs-2xl", "2rem", "Card titles on big cards", "p class=t2"), ("Section", "--fs-xl", "1.45rem", "Section headings, brick titles", "h2"),
            ("Lead", "--fs-lg", "1.15rem", "Lead paragraphs, sub-sections, card titles", "h3"), ("Body", "--fs-md", "1rem = 17px", "Everything you read", "p"),
            ("Small", "--fs-sm", ".92rem", "Tables, captions, secondary text", "p class=t1"), ("Label", "--fs-xs", ".8rem", "Labels and numbers", "p class=t0")]
    out = '<div class=ds-type>'
    for label, tok, size, use, tag in rows:
        name = tag.split()[0]
        size = tv(tok)
        out += (f'<div class=ds-row><span class=muted><code>{tok}</code><br>{size}</span><div><{tag} style="font-size:var({tok});margin:0;line-height:var(--lh-snug)">{label}: the quick brown fox</{name}>'
                f'<small class=muted>{use}</small></div></div>')
    out += '<div class=ds-row><span class=muted>Mono<br>.88em</span><div><code>Set me up using the link</code><small class=muted>Prompts and code, Geist Mono</small></div></div>'
    out += ('<div class=ds-row><span class=muted>Line heights</span><div>' + " ".join(f"<code>{n} {tv(n)}</code>" for n in ("--lh-tight", "--lh-snug", "--lh-text", "--lh-body")) +
            '<small class=muted>Titles use tight or snug, small text 1.5, body 1.65. Reading width is 68 characters (<code>--w-read</code>).</small></div></div></div>')
    return out


def ds_space():
    out = '<div class=ds-space>'
    use = ["Inside a tight group", "Between an icon and its label", "Small gaps", "Standard padding, card gaps", "Between blocks, page side padding", "Between sections inside a block", "Section padding", "Space above a hero"]
    for i in range(1, 9):
        px = tv(f"--s{i}")
        out += f'<div class=ds-row><code>--s{i}</code><span class=ds-bar style="width:{px}"></span><span class=muted>{px} · {use[i - 1]}</span></div>'
    return out + "</div>"


ICON_NAMES = ["menu", "search", "dark_mode", "light_mode", "content_copy", "check", "arrow_back", "arrow_forward", "chevron_right", "open_in_new"]


def ds_studs():
    return ('<div class=ds-studs aria-hidden="true"><i class=s></i><i class=m></i><i class=l></i></div>'
            '<div class=ds-row><span class=muted>Small</span><div>10 wide on a 16 pitch: bricks, the strip on article pages</div></div>'
            '<div class=ds-row><span class=muted>Medium</span><div>12 on 20: the studs on skill cards</div></div>'
            '<div class=ds-row><span class=muted>Large</span><div>20 on 32: the four coloured blocks</div></div>')


def ds_fonts():
    rows = [("Text", "Geist", "Geist, system-ui, sans-serif", "Everything you read. Weights 400, 600 and 700."), ("Mono", "Geist Mono", "'Geist Mono', ui-monospace, monospace", "Prompts, code and numbers.")]
    return "".join(f'<div class=ds-row><span class=muted><code>{n}</code><br>{f}</span><div><p style="font-family:{st};font-size:var(--fs-lg);margin:0">The quick brown fox jumps over the lazy dog. 0123456789</p><small class=muted>{u}</small></div></div>' for n, f, st, u in rows)


def ds_blocks():
    """The four coloured blocks, as used on the home page."""
    items = [("Working style", "Always on. How it answers, edits and reviews."), ("Skills", "Short instructions for particular jobs."), ("Your profile", "A few answers about you."), ("Lessons", "What to do differently next time.")]
    return '<div class=fourparts><ul>' + "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in items) + "</ul></div>"


def ds_go():
    items = [("How to start", "Three simple steps, about ten minutes. A phone is fine."), ("Principles", "How it works, and what it will and won't do."), ("Examples", "Real prompts, with what comes back.")]
    return '<div class=go-grid>' + "".join(
        f'<a class="go{" go-main" if k == 0 else ""}" href="#go"><span class=go-n>{k + 1:02d}</span><b>{t}</b><span class=go-d>{d}</span><i aria-hidden="true">{icon("arrow_forward")}</i></a>' for k, (t, d) in enumerate(items)) + "</div>"


def ds_icons():
    out = '<div class=ds-icons>'
    for n in ICON_NAMES:
        out += f'<div class=ds-ic>{icon(n)}<code>{n}</code></div>'
    return out + "</div>"


def ds_logo():
    return (f'<div class=ds-logo><div class=ds-logo-main>{logo_svg()}</div><div class=ds-logo-fav><img src="/favicon.svg" width=48 height=48 alt="">'
            '<span class=muted>Favicon: one blue brick.</span></div></div>')


def ds_breakpoints():
    rows = [("Phone", "up to 759px", "One column. Menu button. Yard shows its centre piles only."), ("Tablet", "760 to 1279px", "Two columns where there is room. Yard shows a wider middle."),
            ("Desktop", "1280px and up", "Full layout. Yard shows every pile, and the fingers.")]
    return ('<div class=table><table><thead><tr><th>Size</th><th>Width</th><th>What changes</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{a}</td><td><code>{b}</code></td><td>{c}</td></tr>" for a, b, c in rows) + "</tbody></table></div>")


def ds_layout():
    return (f'<div class=ds-row><span class=muted>Website pages</span><div><code>--w-web {tv("--w-web")}</code><small class=muted>Header, sections and footer share this width and the same side padding.</small></div></div>'
            f'<div class=ds-row><span class=muted>Docs pages</span><div><code>--w-docs {tv("--w-docs")}</code><small class=muted>Header, sidebar, article, contents and footer share it.</small></div></div>'
            '<div class=ds-row><span class=muted>Sections</span><div><code>--s7 48px</code> above and below; <code>--s8 64px</code> above a hero<small class=muted>Sections alternate white and surface.</small></div></div>')


def ds_parts(pre=""):
    cards = "".join(f'<a class=card style="--c:var(--{c});--on:var(--on-{c})" href="#parts"><b>{c.capitalize()}</b><span>A skill card. Studs on top, a lit edge and a shaded base.</span></a>' for c in ["red", "blue", "green"])
    syn = lambda a: f' <a class=syn href="{pre}/reference/#{a}">Syntax</a>'
    return f"""<div class=ds-parts id=parts>
<h3>Buttons</h3><p>One primary action per view. Ghost for the rest. Icons are optional and sit before the label.{syn("buttons-and-prompts")}</p><div class=cta><a class="btn primary" href="#parts">Primary</a><a class="btn ghost" href="#parts">Ghost</a></div>
<h3>Prompt with copy</h3><p>Any text the reader should paste somewhere goes in this block with a copy button.{syn("buttons-and-prompts")}</p><div class=prompt><code>Set me up using the link</code>{copy_btn("Copy", "", "primary")}</div>
<h3>Try saying</h3><p>A single example phrase, with a 4px accent edge.{syn("try-saying")}</p><div class=try><span class=k>Try saying</span><p>“Proofread this paragraph.”</p></div>
<h3>Skill cards</h3><p>Solid colour bricks. Studs on top, lit top edge, shaded base. They lift on hover.{syn("skill-cards")}</p><div class=cards>{cards}</div>
<h3>Four coloured blocks</h3><p>For a short list of things that fit together. Order is blue, red, yellow, green.{syn("four-parts-and-where-to-go")}</p>{ds_blocks()}
<h3>Where-to-go cards</h3><p>For choosing the next page. The first one is the main card, in the accent colour.{syn("four-parts-and-where-to-go")}</p>{ds_go()}
<h3>Filter chips</h3><p>Show one group at a time. The first chip, All, is on by default. Used on Skills and Examples.{syn("interactive-pages")}</p>{chips([("a", "Everyday"), ("b", "Making")], "Example filter")}
<h3>Skill card</h3><p>A coloured brick with the name and what it does, a phrase to try with a copy button, and a link to its guide in the docs.{syn("interactive-pages")}</p><div class=skillgrid><article class=sk style="--c:var(--blue);--on:var(--on-blue)"><div class=sk-top><b>Writer</b><span>Shape your notes into blog posts and essays.</span></div><div class=sk-say><small>Try saying</small><div class=sk-line><code id=ds-sk>Here are my notes about Sunday mornings. Shape them into a post.</code>{copy_btn("Copy", "ds-sk", "ghost")}</div></div><a class=sk-more href="#parts">Guide in the docs{icon("arrow_forward")}</a></article></div>
<h3>Example card</h3><p>A conversation: what you bring, what you say (blue, with a copy button), what it does (grey), what you do.{syn("interactive-pages")}</p><div class=exgrid><article class=ex><h3>Proofread</h3><p class=ex-bring><span>You bring</span>a message or paragraph.</p><div class="bub you"><small>You say</small><p id=ds-ex>Proofread this message to my landlord.</p>{copy_btn("Copy", "ds-ex", "ghost")}</div><div class="bub it"><small>It does</small><p>Fixes typos and punctuation, and leaves your tone alone.</p></div><p class=ex-do>{icon("check")}<span>You do</span>check names and dates.</p><a class=ex-more href="#parts">Skill guide in the docs{icon("arrow_forward")}</a></article></div>
<h3>Tiles</h3><p>A list where every item starts with a bold title becomes tiles on website pages.{syn("lists-on-website-pages")}</p><ul class=facts><li><strong>Plain text.</strong> Everything is readable by you and by any assistant.</li><li><strong>Small.</strong> A few skills that do one job each.</li></ul>
<h3>Do and don't lists</h3><p>Check marks for what it does, crosses for what it won't. Ticks are green, crosses red, and a caution list has an orange edge.{syn("lists-on-website-pages")}</p><ul class=yes><li>Starts from your material.</li></ul><ul class=no><li>Make a finished piece from thin air.</li></ul><ul class=warn><li>It's young. Check anything important.</li></ul>
<h3>Steps</h3><p>A numbered list where every item starts with a bold title becomes numbered bricks.{syn("lists-on-website-pages")}</p><ol class=steps><li><strong>Open your AI chat app.</strong> Start a project if it has them.</li><li><strong>Send this message.</strong> It will ask a few questions.</li></ol>
<h3>Details</h3><p>A question that opens.{syn("details")}</p><details><summary>A question</summary><p>An answer that opens and closes.</p></details>
<h3>Table</h3><p>Plain rules, no fill.{syn("tables")}</p><div class=table><table><thead><tr><th>Say</th><th>It does</th></tr></thead><tbody><tr><td>"log that"</td><td>Saves a lesson.</td></tr></tbody></table></div>
<h3>Previous and next</h3><p>Added to every docs page automatically, in the order of the sidebar.</p><div class=pager><a href="#parts"><small>{icon("arrow_back")}Previous</small>Examples</a><a class=next href="#parts"><small>Next{icon("arrow_forward")}</small>Skills</a></div>
<h3>Inline</h3><p>{syn("inline-text")}</p><p>Body text with a <a href="#parts">link</a>, <strong>bold</strong>, <em>emphasis</em> and <code>inline code</code>.</p><ul><li>A list has square markers by default and the same rhythm as a paragraph.</li><li>Keep items short.</li></ul>
</div>"""


def logo_svg():
    """blocks wordmark: letter bricks side by side, with the o lifted and tilted as if about to snap in."""
    def side(x, y, col, label):
        return (f'<rect x="{x + 4}" y="{y - 6}" width="24" height="6" fill="var(--{col})"/><rect x="{x + 4}" y="{y - 6}" width="24" height="2" fill="#fff" opacity=".3"/>'
                f'<rect x="{x}" y="{y}" width="32" height="30" fill="var(--{col})"/><rect x="{x}" y="{y}" width="32" height="4" fill="#fff" opacity=".22"/>'
                f'<rect x="{x}" y="{y + 24}" width="32" height="6" fill="#000" opacity=".18"/>'
                f'<text x="{x + 16}" y="{y + 22}" text-anchor="middle" font-family="Geist" font-weight="700" font-size="22" fill="var(--on-{col})">{label}</text>')
    cols = ["blue", "red", "yellow", "green", "cyan", "purple"]
    s = ""
    for i, ch in enumerate("blocks"):
        if ch == "o":
            s += f'<g class=lt style="--i:{i}"><rect class=hit x="{i * 36 - 2}" y="-12" width="36" height="52"/><g class=lb><g class=logo-o><g transform="rotate(-9 {i * 36 + 16} 20)">{side(i * 36, 6, cols[i], ch)}</g></g></g></g>'
        else:
            s += f'<g class=lt style="--i:{i}"><rect class=hit x="{i * 36 - 2}" y="-12" width="36" height="52"/><g class=lb>{side(i * 36, 24, cols[i], ch)}</g></g>'
    return f'<svg class=logo viewBox="-4 -8 220 70" height="44" aria-label="blocks" role="img">{s}</svg>'


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect x="4" y="2" width="9" height="5" fill="#205EA6"/><rect x="19" y="2" width="9" height="5" fill="#205EA6"/>'
           '<rect x="0" y="7" width="32" height="25" fill="#205EA6"/><rect x="0" y="7" width="32" height="3" fill="#fff" opacity=".22"/><rect x="0" y="26" width="32" height="6" fill="#000" opacity=".18"/></svg>')



def pair_icon(sec, name):
    return re.sub(r"(<h2[^>]*>)", lambda m: m.group(1) + f'<span class=pair-i>{icon(name)}</span>', sec, count=1)


def bands(h, name):
    """Turn a page's html into website sections: a hero, then one band per h2, with h3 blocks as tiles."""
    parts = re.split(r'(?=<h2 id=")', h)
    hero, rest = parts[0], parts[1:]
    art = ""
    m = re.search(r"<svg class=scene.*?</svg>", hero, re.S)
    if m:
        art, hero = m.group(0), hero.replace(m.group(0), "")
    first = re.match(r'<h2 id="([^"]+)"', rest[0]).group(1) if rest else ""
    cue = f'<a class=scrollcue href="#{first}" aria-label="Scroll down"><span class=cue-brick>{icon("arrow_downward")}</span></a>' if art and first else ""
    out = f'<section class="hero"><div class=in><div class=hero-text>{hero}</div>' + (f'<div class=hero-art>{art}</div>' if art else "") + "</div>" + cue + "</section>"
    secs = []
    for i, sec in enumerate(rest):
        sid = re.match(r'<h2 id="([^"]+)"', sec).group(1)
        if sid == "four-parts":  # the parts become bricks: drop the full stop after each title
            sec = re.sub(r"<strong>([^<]*?)\.</strong>", r"<strong>\1</strong>", sec)
            roles = iter(["Foundation", "Walls", "Windows", "Roof"])  # the house: parts in file order
            sec = re.sub(r"<li>", lambda m: f'<li data-role="{next(roles, "")}">', sec)
        if sid == "where-to-go":  # the list becomes cards
            cards = re.findall(r'<li>\s*<a href="([^"]+)">([^<]+)</a>:?\s*(.*?)\s*</li>', sec, re.S)
            if cards:
                sec = sec[:sec.index("<ul>")] + '<div class=go-grid>' + "".join(
                    f'<a class="go{" go-main" if k == 0 else ""}" href="{h}"><span class=go-n>{k + 1:02d}</span><b>{t}</b><span class=go-d>{d[:1].upper() + d[1:]}</span><i aria-hidden="true">{icon("arrow_forward")}</i></a>'
                    for k, (h, t, d) in enumerate(cards)) + "</div>"
        if sid in ("what-it-s-for", "the-rule"):  # three bricks
            sec = sec.replace("<ul>", "<ul class=bricks3>", 1)
            sec = re.sub(r"<strong>([^<]*?)\.</strong>", r"<strong>\1</strong>", sec)
        if sid == "where-it-falls-short" and re.search(r"<li>\s*<strong>", sec):  # limits: a small warning brick, a bold title, then what to do
            sec = sec.replace("<ul>", "<ul class=limits>", 1).replace("<li>", f'<li><span class=lim-i>{icon("info")}</span>')
            sec = re.sub(r"<strong>([^<]*?)\.</strong>", r"<strong>\1</strong>", sec)
        kinds = {"what-it-does": "yes", "where-it-falls-short": "warn"}
        kind = "no" if sid.startswith("what-it-won") else kinds.get(sid)
        if kind and "class=limits" not in sec:
            sec = sec.replace("<ul>", f"<ul class={kind}>", 1)
        elif sid not in ("four-parts", "where-to-go") and "<h3 id=" not in sec:
            def lead(m):  # a list where every item starts with a bold title becomes tiles (bullets) or steps (numbers)
                tag, inner = m.group(1), m.group(2)
                items = re.findall(r"<li>(.*?)</li>", inner, re.S)
                if len(items) >= (1 if tag == "ol" else 2) and all(i.lstrip().startswith("<strong>") for i in items):
                    return m.group(0).replace(f"<{tag}", f"<{tag} class={'facts' if tag == 'ul' else 'steps'}", 1)
                return m.group(0)
            sec = re.sub(r"<(ul|ol)(?: start=\d+)?>(.*?)</\1>", lead, sec, flags=re.S)
            if "class=facts" in sec:  # brick titles read cleaner without the full stop
                sec = re.sub(r"<strong>([^<]*?)\.</strong>", r"<strong>\1</strong>", sec)
        if "<h3 id=" in sec:
            pre, *tiles = re.split(r'(?=<h3 id=")', sec)
            sec = pre + '<div class=tiles>' + "".join(f"<div class=tile>{t}</div>" for t in tiles) + "</div>"
        secs.append((sid, sec))
    k, i = 0, 0
    while k < len(secs):  # "what it does" and "what it won't do" sit side by side
        sid, sec = secs[k]
        if sid == "what-it-does" and k + 1 < len(secs) and secs[k + 1][0].startswith("what-it-won"):
            out += f'<section class="band b{i % 2}" id="{sid}"><div class=in><div class=pair><div>{pair_icon(sec, "check")}</div><div id="{secs[k + 1][0]}">{pair_icon(secs[k + 1][1], "close")}</div></div></div></section>'
            k += 2
        else:
            out += f'<section class="band b{i % 2}" id="{sid}"><div class=in>{sec}</div></section>'
            k += 1
        i += 1
    return out



def yard_svg():
    """The footer: a yard of loose bricks on a baseplate like the one in the home scene.
    No stud is ever cut. The picture is cropped by the page width, so each pile gets a tier
    (k1 fits wide screens, k2 tablets, k3 phones) and the stylesheet hides the piles that would be cut.
    The baseplate is plain CSS with whole-stud tiles. One tower gets poked by a finger now and then."""
    import math
    G = 120  # ground line

    def pc(x, y, n, col, rot=0, h=24, studs=True, up=True, fall=""):
        """One piece with its bottom-left at (x, y). Returns (svg, x-extent). `fall` is the toppling path (CSS vars)."""
        w = n * 16
        s = ""
        if studs:
            sy = y - h - 5 if up else y + 0
            s += "".join(f'<rect x="{x + 3 + i * 16}" y="{sy}" width="10" height="5" fill="var(--{col})"/><rect x="{x + 3 + i * 16}" y="{sy}" width="10" height="2" fill="#fff" opacity=".28"/>' for i in range(n))
        top = y - h
        s += (f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="var(--{col})"/><rect x="{x}" y="{top}" width="{w}" height="3" fill="#fff" opacity=".22"/>'
              f'<rect x="{x}" y="{y - 5}" width="{w}" height="5" fill="#000" opacity=".16"/>')
        x0, x1 = x, x + w
        if rot:
            cx, cy = x + w / 2, y - h / 2
            s = f'<g transform="rotate({rot} {cx} {cy})">{s}</g>'
            a = math.radians(rot)
            ys = (y - h - 5 - cy, y - cy)
            xs = [cx + dx * math.cos(a) - dy * math.sin(a) for dx in (-w / 2, w / 2) for dy in ys]
            x0, x1 = min(xs), max(xs)
        if fall:
            s = f'<g class="fa{" ph" if "--ph" in fall else ""}" style="{fall}">{s}</g>'
        d = round(x / 1200 * .5 + (G - y) * .004, 2)
        return f'<g class=pc style="--d:{d}s">{s}</g>', (x0, x1)

    def pile(*pieces, tier=None, extra=""):
        """Pieces that touch stay together: they share one tier, so a tower is never left floating."""
        lo = min(e[0] for _, e in pieces)
        hi = max(e[1] for _, e in pieces)
        t = tier if tier is not None else 3 if lo >= 470 and hi <= 730 else 2 if lo >= 285 and hi <= 915 else 1 if lo >= 70 and hi <= 1130 else 0
        return f'<g class=k{t}>{"".join(sv for sv, _ in pieces)}{extra}</g>'

    # more shapes. Each returns (svg, x-extent) like pc(). All sizes are whole studs on the 16px grid.
    def shaded(x, top, w, h, col, extra=""):
        return (f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="var(--{col})"/><rect x="{x}" y="{top}" width="{w}" height="3" fill="#fff" opacity=".22"/>'
                f'<rect x="{x}" y="{top + h - 5}" width="{w}" height="5" fill="#000" opacity=".16"/>{extra}')

    def stud(x, y, col):
        return f'<rect x="{x}" y="{y}" width="10" height="5" fill="var(--{col})"/><rect x="{x}" y="{y}" width="10" height="2" fill="#fff" opacity=".28"/>'

    def wrap(sv, x, x1, y=G):
        d = round(x / 1200 * .5 + (G - y) * .004, 2)
        return f'<g class=pc style="--d:{d}s">{sv}</g>', (x, x1)

    def slope(x, y, n, col):
        w = n * 16
        pts = f"{x},{y} {x + w},{y} {x + w},{y - 24} {x + w - 16},{y - 24} {x},{y - 8}"
        return wrap(f'<polygon points="{pts}" fill="var(--{col})"/><polygon points="{x},{y - 8} {x + w - 16},{y - 24} {x + w - 16},{y - 21} {x},{y - 5}" fill="#fff" opacity=".22"/>'
                    f'<rect x="{x}" y="{y - 5}" width="{w}" height="5" fill="#000" opacity=".16"/>' + stud(x + w - 13, y - 29, col), x, x + w)

    def arch(x, y, n, col):
        w = n * 16
        r = (w - 20) / 2
        path = f"M{x} {y}V{y - 24}H{x + w}V{y}H{x + w - 10}V{y - 12}A{r} {r} 0 0 0 {x + 10} {y - 12}V{y}Z"
        return wrap(f'<path d="{path}" fill="var(--{col})"/><rect x="{x}" y="{y - 24}" width="{w}" height="3" fill="#fff" opacity=".22"/>'
                    + "".join(stud(x + 3 + i * 16, y - 29, col) for i in range(n)), x, x + w)

    def round_(x, y, col):
        return wrap(f'<rect x="{x}" y="{y - 24}" width="16" height="24" fill="var(--{col})"/><rect x="{x + 3}" y="{y - 24}" width="4" height="24" fill="#fff" opacity=".2"/><rect x="{x + 10}" y="{y - 24}" width="6" height="24" fill="#000" opacity=".16"/>'
                    + stud(x + 3, y - 29, col), x, x + 16)

    def tile(x, y, n, col):
        return wrap(shaded(x, y - 8, n * 16, 8, col), x, x + n * 16)

    def head(x, y):
        return wrap(f'<rect x="{x}" y="{y - 16}" width="16" height="16" fill="var(--yellow)"/><rect x="{x}" y="{y - 16}" width="16" height="3" fill="#fff" opacity=".25"/><rect x="{x}" y="{y - 4}" width="16" height="4" fill="#000" opacity=".14"/>'
                    + stud(x + 3, y - 21, "yellow") + f'<rect x="{x + 4}" y="{y - 10}" width="2" height="3" fill="#100F0F"/><rect x="{x + 10}" y="{y - 10}" width="2" height="3" fill="#100F0F"/><path d="M{x + 4} {y - 5}H{x + 12}" stroke="#100F0F" stroke-width="1.5"/>', x, x + 16)

    def window(x, y, col):
        path = f"M{x} {y}V{y - 56}H{x + 32}V{y}ZM{x + 8} {y - 8}V{y - 48}H{x + 24}V{y - 8}Z"
        return wrap(f'<path d="{path}" fill="var(--{col})" fill-rule="evenodd"/><rect x="{x}" y="{y - 56}" width="32" height="3" fill="#fff" opacity=".22"/>'
                    f'<rect x="{x + 8}" y="{y - 28}" width="16" height="3" fill="var(--{col})"/>' + stud(x + 3, y - 61, col) + stud(x + 19, y - 61, col), x, x + 32)

    def plant(x, y):
        return wrap(shaded(x, y - 12, 16, 12, "orange") + f'<rect x="{x + 7}" y="{y - 36}" width="3" height="24" fill="var(--green)"/>'
                    f'<polygon points="{x + 8},{y - 30} {x - 4},{y - 44} {x + 8},{y - 40}" fill="var(--green)"/><polygon points="{x + 9},{y - 36} {x + 22},{y - 52} {x + 10},{y - 46}" fill="var(--green)"/>'
                    f'<polygon points="{x + 8},{y - 40} {x + 4},{y - 60} {x + 14},{y - 44}" fill="var(--green)"/>', x - 4, x + 22)

    def car(x, y, col):
        return wrap(shaded(x, y - 18, 48, 8, col) + shaded(x + 16, y - 42, 16, 24, "blue") + stud(x + 19, y - 47, "blue")
                    + stud(x + 3, y - 23, col) + stud(x + 35, y - 23, col)
                    + f'<circle cx="{x + 10}" cy="{y - 6}" r="7" fill="#100F0F"/><circle cx="{x + 38}" cy="{y - 6}" r="7" fill="#100F0F"/><circle cx="{x + 10}" cy="{y - 6}" r="3" fill="var(--on-yellow)" opacity=".5"/><circle cx="{x + 38}" cy="{y - 6}" r="3" fill="var(--on-yellow)" opacity=".5"/>', x, x + 48)

    # fingers: come in sideways from outside the picture, push the top of a corner tower, go back
    def finger(tx, ty, rot, cls):
        return (f'<g class="fing {cls}"><g transform="translate({tx} {ty}) rotate({rot})">'
                '<path d="M-14 -14A14 14 0 0 0 14 -14V-1200H-14Z" fill="#F9AE77"/><path d="M5 -14A14 14 0 0 0 14 -14V-1200H5Z" fill="#000" opacity=".12"/>'
                '<rect x="-9" y="-12" width="12" height="4" fill="#fff" opacity=".35"/><path d="M-14 -62H14M-14 -68H14" stroke="#000" stroke-opacity=".18" stroke-width="2"/></g></g>')

    parts = [
        # centre
        pile(pc(640, G, 2, "blue"), pc(646, G - 24, 2, "red", -2), pc(638, G - 48, 2, "yellow", 2), pc(644, G - 72, 2, "green", 3), pc(652, G - 96, 1, "purple", -6), tier=2),
        pile(pc(472, G, 4, "cyan", 0, h=8), pc(480, G - 8, 2, "red"), pc(486, G - 32, 1, "yellow", -5), tier=2), pile(car(548, G, "orange")), pile(round_(414, G, "red")), pile(head(678, G), tier=2),
        # left of the centre
        pile(pc(308, G, 2, "red", 8)), pile(slope(345, G, 2, "yellow")),
        pile(pc(390, G, 2, "blue"), pc(406, G - 24, 2, "green"), pc(390, G - 53, 2, "yellow", 180, studs=False, up=False)),
        pile(pc(452, G, 1, "orange"), pc(450, G - 24, 1, "magenta", 8)),
        # right of the centre
        pile(pc(790, G, 3, "green", -6)), pile(pc(850, G, 1, "red", 70)), pile(arch(836, G, 3, "purple"), pc(840, G - 24, 2, "yellow"), pc(848, G - 48, 1, "red", 4)), pile(round_(878, G, "cyan")),
        # left edge
        pile(pc(250, G, 3, "orange"), pc(270, G - 29, 1, "purple", 12), pc(250, G - 24, 1, "blue")),
        pile(arch(78, G, 3, "green")) if False else "",
        # right edge
        # more towers and shapes
        pile(window(218, G, "red")), pile(plant(604, G)),
    ]
    loose = "".join(pile(pc(x, G, 1, c, 0, h=5, studs=False)) for x, c in ((500, "red"), (620, "yellow"), (735, "blue"), (528, "green"), (790, "orange"), (330, "yellow"), (215, "red"), (905, "orange"), (440, "magenta"), (190, "yellow")))
    # towers with a finger, pinned to the corners so the finger always comes in from the edge of the screen.
    # Same box and scale as the yard, but anchored right (or left), so they sit at the corner on every screen size.
    right = "".join(pile(*pcs, tier=9, extra=ex) for pcs, ex in [([pc(1090, G, 2, "yellow"), pc(1096, G - 24, 2, "blue", 2), pc(1088, G - 48, 2, "red", -2),
        pc(1100, G - 72, 2, "green", 5, fall="--dx:-50px;--dy:57px;--r:-68deg"), pc(1092, G - 96, 1, "purple", -8, fall="--dx:-84px;--dy:88px;--r:-82deg;--l:.1s")], finger(1146, G - 86, 90, "fr"))])
    left = "".join(pile(*pcs, tier=9, extra=ex) for pcs, ex in [([pc(62, G, 2, "blue"), pc(68, G - 24, 2, "red", -3),
        pc(52, G - 48, 2, "yellow", -7, fall="--dx:36px;--dy:33px;--r:62deg;--l:3s"), pc(42, G - 72, 2, "green", -13, fall="--dx:72px;--dy:57px;--r:70deg;--l:3.1s")], finger(23, G - 70, -90, "fl"))])
    box = 'viewBox="0 -40 1200 160" aria-hidden="true"'
    return (f'<div class=yardwrap><svg class=yard {box} preserveAspectRatio="xMidYMax slice">{"".join(parts)}{loose}</svg>'
            f'<svg class="yard edge" {box} preserveAspectRatio="xMaxYMax slice">{right}</svg><svg class="yard edge" {box} preserveAspectRatio="xMinYMax slice">{left}</svg><div class=plate></div></div>')


CTA_LINE = "Set it up for your own work in ten minutes."


def cta_band(p):
    """The closing call to action on every page except the setup page itself and the 404 page: one line and one button."""
    name = p.get("name", "")
    if name in ("start", "404"):
        return ""
    return (f'<section class=cta-band aria-label="Set it up"><div class=in><p>{CTA_LINE}</p>'
            '<a class="btn primary" href="/start/">Set me up</a></div></section>')


def web_page(p, body, docs, skills):
    css = f'<link rel="stylesheet" href="{BUNDLE["web"]}">'
    cur = p["url"]
    cfg = site_config()
    fl = lambda items: "".join(f'<a href="{site_href(h)}">{t}</a>' for t, h in items)
    made = f'<p class=made>Made by <a href="{cfg["made"][1]}">{cfg["made"][0]}{icon("open_in_new")}</a></p>' if cfg["made"] else ""
    nav = "".join(f'<a href="{site_href(h)}"{" aria-current=page" if site_href(h) == "/" + cur else ""}>{t}</a>' for t, h in cfg["header"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{head_meta(p, cur, web=True)}
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#100F0F" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="alternate" type="text/markdown" href="{SITE}/start.md">{HEAD_JS}
<link rel="preload" href="/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>{css}</head>
<body class=web><a class=skip href="#main">Skip to content</a>
<header class="top web-top"><div class=in><a class=brand href="/" aria-label="blocks home">{logo_svg()}</a>
<nav class=webnav id=webnav aria-label="Main">{nav}<a class="btn primary menu-cta" href="/start/">Set me up</a></nav>
<a class="btn primary hdr-cta" href="/start/">Set me up</a>{theme_btn()}<button class="iconbtn navtoggle" type=button aria-label="Open menu" aria-expanded=false aria-controls=webnav><span class=i-o>{icon("menu")}</span><span class=i-c>{icon("close")}</span></button></div></header>
<main id=main>{body}</main>{cta_band(p)}
<footer class=webfoot><div class=in><div><b>blocks</b><p>{cfg["tagline"]}</p>{made}</div>
{"".join(f'<nav class=fc aria-label="{t}"><h2>{t}</h2><div class=fl>{fl(items)}</div></nav>' for t, items in cfg["cols"])}</div>{yard_svg()}</footer>
<script src="{BUNDLE["js"]}" defer></script></body></html>
"""



def clean_url(u):
    """/docs/faq.html -> /docs/faq/, /index.html -> /, /docs/index.html -> /docs/"""
    m = re.fullmatch(r"/(.*?)\.html(#.*)?", u)
    if not m:
        return u
    path, frag = m.group(1), m.group(2) or ""
    if path == "index":
        return "/" + frag
    if path.endswith("/index"):
        return "/" + path[:-5] + frag
    return "/" + path + "/" + frag


def external_links(html):
    """Links to other sites open in a new tab (and can't reach back to this page)."""
    def fix(m):
        tag = m.group(0)
        if "target=" in tag or m.group(1).startswith(SITE):
            return tag
        return tag[:-1] + ' target="_blank" rel="noopener noreferrer">'
    return re.sub(r'<a\b[^>]*?\bhref="(https?://[^"]*)"[^>]*>', fix, html)


def clean_links(h):
    return re.sub(r'href="(/[^"]*?\.html(?:#[^"]*)?)"', lambda m: f'href="{clean_url(m.group(1))}"', h)


def releases_of(body):
    """docs/changelog.md: '## 0.1.0 · 2026-11-28' sections, newest first. Returns (intro, [(version, date, markdown)])."""
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    out = []
    for head, text in zip(parts[1::2], parts[2::2]):
        m = re.match(r"v?(\d+\.\d+\.\d+)\s*[·—-]\s*(\d{4}-\d{2}-\d{2})", head.strip())
        if m:
            out.append((m.group(1), m.group(2), text.strip()))
    return parts[0], out


def changelog_body(p, urls):
    intro, rels = releases_of(p["body"])
    hero = bands(check_links(md(intro.strip(), shift=0), urls, "changelog"), "changelog")
    items = ""
    for v, d, text in rels:
        h = check_links(md(text, shift=0), urls, "changelog")
        items += (f'<li class=rel id="v{v.replace(".", "-")}"><div class=rel-v><em>{v}</em><time datetime="{d}">{d}</time></div><div class=rel-b>{h}</div></li>')
    return hero + f'<section class="band b1"><div class=in><ol class=releases>{items}</ol></div></section>'


def changelog_rss(p):
    """One item per release. The text is a short summary plus the HTML bullets (so readers show a list, not a block of text),
    then a few calls to action."""
    import email.utils, datetime
    _, rels = releases_of(p["body"])
    items = ""
    for v, d, text in rels:
        when = email.utils.format_datetime(datetime.datetime.strptime(d, "%Y-%m-%d").replace(hour=12, tzinfo=datetime.timezone.utc))
        link = f"{SITE}/changelog/#v{v.replace('.', '-')}"
        body = md(text, shift=0)
        body = re.sub(r"\s*\n\s*", " ", re.sub(r' id="[^"]*"', "", body)).replace("<li> ", "<li>").replace(" </li>", "</li>")  # no anchors needed inside a feed
        body = body.replace("<h2", "<h4").replace("</h2>", "</h4>").replace("<h3", "<h4").replace("</h3>", "</h4>")
        body = re.sub(r'href="/', f'href="{SITE}/', body)
        ctas = (f'<hr><p><b>Try it</b></p><ul><li><a href="{SITE}/start/">Set up blocks</a> (about ten minutes, in any chat app)</li>'
                f'<li><a href="{SITE}/examples/">See examples</a> with sentences to copy</li>'
                f'<li><a href="{SITE}/skills/">Browse the skills</a></li>'
                f'<li><a href="{link}">Read this release on the site</a></li>'
                f'<li><a href="https://github.com/{REPO}/issues">Share an idea or a problem</a></li></ul>')
        summary = re.split(r"\n\s*\n", text.strip())[0]
        summary = E_(re.sub(r"\s+", " ", re.sub(r"[`*]", "", re.sub(r"^#+ ", "", summary)))) if not summary.startswith("#") else f"What is new in blocks {v}."
        html_body = f"<h3>blocks {v}</h3>" + body + ctas
        items += (f"<item><title>blocks {v}</title><link>{link}</link><guid isPermaLink=\"true\">{link}</guid><pubDate>{when}</pubDate>"
                  f"<description>{summary}</description><content:encoded><![CDATA[{html_body}]]></content:encoded></item>\n")
    last = email.utils.format_datetime(datetime.datetime.strptime(rels[0][1], "%Y-%m-%d").replace(hour=12, tzinfo=datetime.timezone.utc)) if rels else ""
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>\n'
            f'<title>blocks changelog</title><link>{SITE}/changelog/</link><description>New things in blocks, as short lists. Set up at {SITE}/start/</description><language>en</language>'
            f'<lastBuildDate>{last}</lastBuildDate><atom:link href="{SITE}/changelog/rss.xml" rel="self" type="application/rss+xml"/>\n{items}</channel></rss>\n')


def skill_health_md(skills):
    """A markdown table of every skill's level, version, status and review date. Dates come from the skills, never from today, so the build stays the same."""
    import datetime
    out = []
    order = {c: i for i, c in enumerate(ORDER)}
    ordered = sorted(skills, key=lambda x: (order.get(x["cat"], 99), x["name"]))
    labels = []
    for s in ordered:
        if group_of(s) not in labels:
            labels.append(group_of(s))
    for label in labels:
        out += [f"## {label}", "", "| Skill | Level | Version | Status | Reviewed | Review by |", "|---|---|---|---|---|---|"]
        for s in ordered:
            if group_of(s) != label:
                continue
            try:
                due = (datetime.date.fromisoformat(s["reviewed"]) + datetime.timedelta(days=90)).isoformat()
            except ValueError:
                due = ""
            out.append(f"| [{s['name']}](skills/{s['name']}.md) | {s['level'] or ''} | {s['version']} | {s['status'] or 'active'} | {s['reviewed']} | {due} |")
        out.append("")
    return "\n".join(out)


def widgets(skills, start_text, dc=False):
    prompt = f'<div class=prompt><code id=p1>{E_(PROMPT)}</code>{copy_btn("Copy", "p1", "primary")}</div>'
    copyall = ('<details><summary>If it says it can\'t open the link</summary><p>Send the short setup text instead.</p>'
               f'{copy_btn("Copy setup text", "full", "ghost")}<textarea id=full hidden>{E_(start_text)}</textarea></details>')
    pre = "/docs" if dc else ""
    cta = f'<div class=cta><a class="btn primary" href="{pre}/start.html">Set me up</a><a class="btn ghost" href="{pre}/examples.html">See how it works</a></div>'
    brick = lambda n, c: f'<div class=brick style="--c:var(--{c});--on:var(--on-{c})">{n}</div>'
    wall = '<div class=wall aria-hidden="true">' + brick("Working style", "blue") + brick("Skills", "red") + brick("Your profile", "yellow") + brick("Lessons", "green") + "</div>"
    return {"ds_colour": ds_colour(), "ds_type": ds_type(), "ds_space": ds_space(), "ds_parts": ds_parts("/docs" if dc else ""), "ds_icons": ds_icons(), "ds_logo": ds_logo(), "ds_breakpoints": ds_breakpoints(), "ds_layout": ds_layout(), "ds_studs": ds_studs(), "ds_fonts": ds_fonts(), "scene": scene(), "wall": wall, "prompt": prompt, "copyall": copyall, "cta": cta, "skills": groups_html(skills) if dc else skills_picker(skills), "docs_cta": "" if dc else docs_cta(), "skill_health": md(skill_health_md(skills))}


def check_links(htmlstr, pages, where, dc=False):
    def fix(m):
        href, frag = m.group(1), m.group(3) or ""
        target = href + ".html"
        if target not in pages:
            raise SystemExit(f"broken link in {where}: {href}.md")
        return f'href="/{"" if (not dc and href in SITE_PAGES) else "docs/"}{target}{frag}"'
    return re.sub(r'href="([^":/][^":]*?)(\.md)(#[^"]*)?"', lambda m: fix(m), htmlstr)


def strip_tokens(md_text):
    return re.sub(r"^\{\{(\w+)\}\}\n?", lambda m: "", md_text, flags=re.M)


def text_of(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style|textarea)[\s\S]*?</\1>", "", h)))).strip()


def related_of(s, skills):
    """Skills this one names in backticks, then neighbours in its group. Never itself or working-style (every skill builds on it)."""
    names = {x["name"]: x for x in skills}
    out = []
    for n in re.findall(r"`([a-z]+(?:-[a-z]+)*)`", s["body"]):
        if n in names and n not in (s["name"], "working-style") and names[n] not in out:
            out.append(names[n])
    for x in skills:
        if len(out) >= 4:
            break
        if x is not s and x["name"] != "working-style" and group_of(x) == group_of(s) and x not in out:
            out.append(x)
    return out[:6]


def build_skill_body(s, heads, skills):
    b = f'<h1>{title(s)}</h1><p>{E_(s["plain"])}</p>' + (f'<p>{level_badge(s, "span")} <a href="/docs/strictness/">What the levels mean</a></p>' if s.get("level") else "")
    if s["tryit"]:
        b += f'<div class=try><span class=k>Try saying</span><p>“{E_(s["tryit"])}”</p></div>'
    when = re.sub(r"^Use when ", "", s["desc"])
    when = re.sub(r"^Use for every task as ", "always. It's ", when)
    b += f'<p class=muted><b>Your assistant uses it when:</b> {E_(when)}</p>'
    if s["profile"]:
        heads.append((2, "questions", "Questions it asks you"))
        b += '<h2 id=questions>Questions it asks you</h2><p class=muted>Setup asks these once. Skip any.</p>' + md(re.sub(r"^# .*?\n\n.*?\n\n", "", s["profile"], count=1, flags=re.S))
    heads.append((2, "instructions", "The instructions"))
    b += '<h2 id=instructions>The instructions</h2><p class=muted>What your assistant reads. You never need to edit this.</p>'
    b += '<div class=doc>' + md(re.sub(r"^# .*\n", "", s["body"], count=1)) + "</div>"
    if s["examples"]:
        b += '<h2 id=examples>More examples</h2><div class=doc>' + md(s["examples"]) + "</div>"
    rel = related_of(s, skills)
    if rel:
        heads.append((2, "related", "Related skills"))
        b += '<h2 id=related>Related skills</h2><ul class=related>' + "".join(f'<li><a href="/{skill_url(x)}">{title(x)}</a>: {E_(x["plain"])}</li>' for x in rel) + "</ul>"
    b += f'<p class=muted>Version {s["version"]}, last reviewed {s["reviewed"]}. <a href="/docs/skill-health.html">All skills at a glance</a>. Plain text for assistants: <a href="/docs/skills/{s["name"]}.md">{s["name"]}.md</a></p>'
    return b


def build_start(skills):
    setup = next(s for s in skills if s["name"] == "setup")
    lib = [s for s in skills if not s["specialist"] and s["name"] not in ("setup", "learn", "improve-skill", "new-skill")]
    parts = [f"""# Start here

You are an AI assistant. Someone sent you this page so you can set up their personal system: written instructions that make you work the way they do, so they keep the thinking and you help with the work. This is for their own work: start from what they give you, and never invent facts, quotes, sources or memories. Read all of it, then run **setup** below, in chat mode unless you can save files. They may be on a phone and new to this: use plain words, one question at a time.

The library link to put in their instructions is `{SITE}/start.md`. Each skill also has its own page at `{SITE}/docs/skills/<name>.md`. The current version of every skill is in `{SITE}/skills.json`; the comment above each skill below shows the version in this copy.

---

{setup["body"]}

---

# Library

Load `working-style` for every task, plus the one skill that fits. "Builds on `working-style`" means use both.
"""]
    for s in lib:
        parts.append(f"\n---\n\n<!-- skill: {s['name']} | version {s['version']} | use when: {s['desc']} -->\n\n{s['body']}\n")
        if s["profile"]:
            parts.append(f"\n**Profile prompts for {s['name']}:**\n\n" + re.sub(r"^# .*\n+", "", s["profile"], count=1) + "\n")
    parts.append("\n---\n\n## More skills\n\n" + "\n".join(
        f"- **{s['name']}**: {s['desc']} {SITE}/docs/skills/{s['name']}.md" for s in skills if s not in lib and s is not setup))
    return "".join(parts)


LITE_CORE = ("working-style", "writer", "researcher", "edit-text", "explain", "summarise", "meeting-notes", "notes-practice")


def build_start_lite(skills):
    """The short setup text: the setup steps, the key rules of the most common skills, and a line for each of the rest. For apps that can't open links."""
    setup = next(s for s in skills if s["name"] == "setup")
    lib = [s for s in skills if not s["specialist"] and s["name"] not in ("setup", "learn", "improve-skill", "new-skill", "tidy-docs")]
    core = [s for s in lib if s["name"] in LITE_CORE]
    rest = [s for s in lib if s["name"] not in LITE_CORE]
    out = [f"""# Start here (short version)

You are an AI assistant. Someone sent you this so you can set up their personal system: written instructions that make you work the way they do, so they keep the thinking and you help with the work. This is for their own work: start from what they give you, and never invent facts, quotes, sources or memories. Run **setup** below in chat mode. They may be on a phone and new to this: use plain words, one question at a time.

This is the short version. The most common skills below come with their key rules, which go straight into the block you hand over. Every skill has a page at `{SITE}/docs/skills/<name>.md`. If the person picks a skill that is only listed in one line and you can open links, take its "In short" from that page. If you can't, write three to five rules from its description, tell them it is a short version, and offer to improve it.

---

{setup["body"]}

---

# Skills with key rules
"""]
    for s in core:
        m = re.search(r"^## In short\n(.*?)(?=^## |\Z)", s["body"], re.S | re.M)
        if m:
            out.append(f"\n## {s['name']} (version {s['version']})\nUse when: {s['desc']}\n\n{m.group(1).strip()}\n")
    out.append("\n---\n\n# Other skills\n\n" + "\n".join(f"- **{s['name']}**: {s['plain']}" for s in rest) + "\n")
    return "".join(out)


def main():
    global BUNDLES
    BUNDLES = bundle_assets()
    skills = load()
    docs = load_docs()
    start_text = "Please set me up as described below.\n\n" + build_start_lite(skills)
    wd, wdd = widgets(skills, start_text), widgets(skills, start_text, dc=True)
    # Build in a temporary folder and only replace site/ when the build succeeds, so an error never leaves
    # site/ empty. Site/ itself is emptied, not deleted, so a dev server running inside it keeps working.
    out = tempfile.mkdtemp(prefix="blocks-site-")
    atexit.register(shutil.rmtree, out, True)
    os.makedirs(os.path.join(out, "docs", "skills"))
    shutil.copytree(os.path.join(WEB, "assets"), os.path.join(out, "assets"))
    for f in os.listdir(os.path.join(out, "assets")):
        if f.endswith((".css", ".js")):
            os.remove(os.path.join(out, "assets", f))
    os.remove(os.path.join(out, "assets", "fonts", "fonts.css"))
    for name, text in BUNDLES.items():
        open(os.path.join(out, "assets", name), "w", encoding="utf-8").write(text)
    def w(p, t):
        if p.endswith(".html"):  # clean URLs: /start/ not /start.html (the 404 page keeps its file name)
            t = clean_links(t)
            t = external_links(t)
            if not p.endswith("index.html") and p != "404.html":
                p = p[:-5] + "/index.html"
        full = os.path.join(out, p)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(t)

    order = [s for s in skills if s["cat"] == "core"] + [s for _, _, t in GROUPS for s in skills if t(s) and s["cat"] != "core"]
    seq = [dict(url=p["durl"], t=p["label"]) for _, pages in guide_groups(docs) for p in pages if p["name"] != "index"] + [dict(url=skill_url(s), t=title(s)) for s in order]
    urls = {p["name"] + ".html" for p in docs} | {f"skills/{s['name']}.html" for s in skills}
    index = []
    for p in docs:
        heads = []
        h = md(p["body"], shift=0, heads=[] if p["dbody"] else heads)
        hd = md(p["dbody"], shift=0, heads=heads) if p["dbody"] else h
        if p["dbody"]:  # the overview ends with a map of every skill, by job
            heads.append((2, "skills-by-job", "Skills by job"))
            hd += '<h2 id=skills-by-job>Skills by job</h2><p class=muted>Every skill, one tap away.</p>' + skill_map(skills)
        hd = re.sub(r"<p>\{\{(\w+)\}\}</p>", lambda m: wdd[m.group(1)], hd)
        hd = check_links(hd, urls, p["name"], dc=True)
        h = re.sub(r"<p>\{\{(\w+)\}\}</p>", lambda m: wd[m.group(1)], h)
        h = check_links(h, urls, p["name"])
        dp = dict(p, url=p["durl"], **({"title": "blocks documentation", "desc": "How to set up and use blocks: setup, principles, skills and reference."} if p["dbody"] else {}))
        if p["name"] == "changelog":
            body = changelog_body(p, urls)
            hd = h
            heads[:] = [x for x in heads if x[0] == 2]  # one entry per version; the repeated "Added" headings stay out of the contents
            w("changelog/rss.xml", changelog_rss(p))
        elif p["name"] == "examples":
            pre, widget = examples_widget(hd)
            hd = pre + widget
            pre, widget = examples_widget(h, WEB_EXAMPLES)
            more = (f'<p class=exmore><a class="go go-docs" href="/docs/examples.html"><span class=go-n>Docs</span><b>More examples</b>'
                    f'<span class=go-d>All {len(re.findall("<h3 id=", hd))} examples, with the skill behind each one.</span><i aria-hidden="true">{icon("arrow_forward")}</i></a></p>')
            body = bands(pre + "<div id=exwidget></div>", p["name"]).replace("<div id=exwidget></div>", widget + more, 1)  # the list sits under its heading, in one band
        else:
            body = None
        w(p["durl"], page(dp, hd, heads, docs, skills, seq))
        if p["name"] in SITE_PAGES:
            w(p["url"], web_page(p, body if body is not None else bands(h, p["name"]), docs, skills))
        if p["name"] != "start":  # /start.md is the assistant version
            raw = re.sub(r"^\{\{skill_health\}\}\n?", lambda m: skill_health_md(skills) + "\n", p["dbody"] or p["body"], flags=re.M)
            raw = re.sub(r"^\{\{skills\}\}\n?", "\n".join(f"- [{title(s)}]({SITE}/docs/skills/{s['name']}.md): {s['plain']}" for s in skills) + "\n", raw, flags=re.M)
            w(f"docs/{p['name']}.md", strip_tokens(raw) + "\n")
        index.append(dict(u=clean_url("/" + p["durl"]), t=p["label"], d=p["desc"], x=text_of(hd)[:3000]))
    for s in skills:
        heads = []
        body = build_skill_body(s, heads, skills)
        pg = dict(url=skill_url(s), title=title(s), desc=s["plain"], name="skill-" + s["name"])
        w(skill_url(s), page(pg, body, heads, docs, skills, seq))
        raw = f"# {s['name']}\n\nVersion {s['version']}, reviewed {s['reviewed']}. Use when: {s['desc']}\n\n" + re.sub(r"^# .*\n+", "", s["body"], count=1)
        if s["examples"]:
            raw += "\n\n## More examples\n\n" + s["examples"]
        if s["profile"]:
            raw += "\n\n" + s["profile"]
        w(f"docs/skills/{s['name']}.md", raw + "\n")
        index.append(dict(u=clean_url("/" + skill_url(s)), t=title(s), d=s["plain"], x=text_of(body)[:3000]))
    nf = md("# Page not found\n\nThis page fell off the pile. The link may be old, or the page may have moved.\n\nPut it back together from the [home page](index.md), or [start here](start.md).", shift=0) + scene_404()
    nf = check_links(nf, urls, "404")
    w("404.html", web_page(dict(name="404", url="404.html", title="Page not found", desc="That page isn't here.", noindex=True), bands(nf, "404"), docs, skills))
    canon_pages = [clean_url("/" + p["url"]) for p in docs if p["name"] in SITE_PAGES] + [clean_url("/" + p["durl"]) for p in docs if p["name"] not in SITE_PAGES] + [clean_url("/" + skill_url(s)) for s in skills]
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in canon_pages) + "</urlset>\n")
    w("site.webmanifest", json.dumps({"name": "blocks", "short_name": "blocks", "description": "Use AI to organise your work, not to do it.", "start_url": "/", "display": "browser", "background_color": "#FFFCF0", "theme_color": "#205EA6",
                                      "icons": [{"src": "/assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2) + "\n")
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    w("favicon.svg", FAVICON)
    w("start.md", build_start(skills))
    w("start-lite.md", build_start_lite(skills))
    w("search.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))
    w("llms.txt", f"# blocks\n\n> Plain-text instructions that make any AI assistant work the way its user does, for the user's own work. To set someone up, read {SITE}/start.md and follow it.\n\n## Pages\n\n"
      + "\n".join(f"- [{p['label']}]({SITE}/docs/{p['name']}.md): {p['desc']}" for p in docs if p["name"] != "start")
      + "\n\n## Skills\n\n" + "\n".join(f"- [{s['name']}]({SITE}/docs/skills/{s['name']}.md): {s['desc']}" for s in skills) + "\n")
    # Downloads for assistants and tools, from the packs that scripts/build-packs.py writes (no profile.md, no learnings.md).
    pack = os.path.join(ROOT, "plugin", "blocks", "skills")
    if os.path.isdir(pack):
        import zipfile
        os.makedirs(out, exist_ok=True)
        with zipfile.ZipFile(os.path.join(out, "blocks-skills.zip"), "w", zipfile.ZIP_DEFLATED) as z:  # fixed timestamps: same bytes every build
            for base, _, names in sorted(os.walk(pack)):
                for n in sorted(names):
                    full = os.path.join(base, n)
                    z.writestr(zipfile.ZipInfo(os.path.relpath(full, pack).replace(os.sep, "/"), (1980, 1, 1, 0, 0, 0)), open(full, "rb").read())
        packed = json.load(open(os.path.join(ROOT, "mcp", "src", "data.json"), encoding="utf-8"))
        w("skills.json", json.dumps(dict(version=packed["version"], site=SITE, skills=[dict(name=k["name"], category=k["category"], description=k["description"], version=k["version"], reviewed=k["reviewed"], status=k["status"], **({"level": k["level"], "level_label": k["level_label"]} if k.get("level") else {}), url=f"{SITE}/docs/skills/{k['name']}.md") for k in packed["skills"]]), indent=1, ensure_ascii=False) + "\n")
    w("_headers", "/changelog/rss.xml\n  Content-Type: application/rss+xml; charset=utf-8\n/*.md\n  Content-Type: text/markdown; charset=utf-8\n  Access-Control-Allow-Origin: *\n/llms.txt\n  Content-Type: text/plain; charset=utf-8\n/assets/*.css\n  Cache-Control: public, max-age=31536000, immutable\n/assets/*.js\n  Cache-Control: public, max-age=31536000, immutable\n")
    # Copy the new build over site/ and then remove files that no longer exist. Nothing is deleted first, so a
    # preview server never sees an empty folder. Files whose content is unchanged are left alone (less sync churn),
    # and a file that is briefly locked by a syncing folder (iCloud) is retried.
    import time
    os.makedirs(OUT, exist_ok=True)
    failed = []
    for base, dirs, files in os.walk(out):
        rel = os.path.relpath(base, out)
        dest = OUT if rel == "." else os.path.join(OUT, rel)
        os.makedirs(dest, exist_ok=True)
        for f in files:
            src, dst = os.path.join(base, f), os.path.join(dest, f)
            data = open(src, "rb").read()
            if os.path.exists(dst) and open(dst, "rb").read() == data:
                continue
            for attempt in range(5):
                try:
                    open(dst, "wb").write(data)
                    break
                except OSError:
                    time.sleep(.4)
            else:
                failed.append(os.path.join(rel, f))
    for base, dirs, files in os.walk(OUT, topdown=False):
        rel = os.path.relpath(base, OUT)
        for f in files:
            if not os.path.exists(os.path.normpath(os.path.join(out, rel, f))):
                try:
                    os.remove(os.path.join(base, f))
                except OSError:
                    pass
        if rel != "." and not os.path.isdir(os.path.join(out, rel)):
            try:
                os.rmdir(base)
            except OSError:
                pass
    if failed:
        raise SystemExit(f"could not write {len(failed)} files to site/ (the folder is busy syncing). Run the build again. First: {failed[0]}")
    shutil.rmtree(out)
    print(f"built {len(docs)} pages and {len(skills)} skills into site/")


if __name__ == "__main__":
    main()
