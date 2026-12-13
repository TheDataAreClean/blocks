# Editing the site

How to change the blocks site. You never edit `site/`: it is built from the files below and replaced every time (run `python3 web/build.py`; the build also refreshes the four files of `site/` that are committed).

## Where things live

| You want to change | Edit | Appears at |
|---|---|---|
| A page's words | `docs/<page>.md` | `/<page>/` and `/docs/<page>/` |
| The header links and footer | `docs/_site.md` | every page |
| A skill, its card text or its "Try saying" phrase | `library/<category>/<name>/SKILL.md` | `/skills/` and `/docs/skills/<name>/` |
| An example | `docs/examples.md` | `/examples/` |
| Colours, spacing, type, the look | `web/assets/*.css` | everywhere |
| Icons | `web/icons/` | everywhere |
| How pages are built | `web/build.py` | not visible |

Every page and skill also has its raw markdown on the site: `docs/faq.md` is at `/docs/faq.md`, and a skill is at `/docs/skills/<name>.md`.

## See your changes

```
cd path/to/skills
sh web/dev.sh
```

Open http://localhost:8000. It builds the site, serves it, and rebuilds when you save a file. Refresh the browser to see the change. Stop it with Ctrl-C. On a Mac, `sh web/localhost.sh install` keeps a copy running in the background, and `sh web/localhost.sh sync` refreshes it.

## The two kinds of page

| | Website pages | Docs pages |
|---|---|---|
| Look | Header, big hero, coloured bands, footer. No sidebar. | Sidebar, "On this page" contents, search, previous and next. |
| Where they live | `/` `/start/` `/principles/` `/examples/` `/skills/` `/changelog/` `/style/` `/reference/` | everything under `/docs/` |
| Pages | Home, How to start, Principles, Examples, Skills, Changelog, Design system, Reference | Every page in `docs/` (overview, set it up yourself, connect, other tools, questions, future ideas, privacy, terms and the rest), and one page for every skill |

The website pages also exist as docs pages, built from the same file. Edit the text once and both change.

## Edit the words

All page text is markdown in `docs/`. One file per page. Each starts with:

```
---
title: How to start
description: One line for search engines and link previews.
order: 1
---
```

`order` sets the order in the docs sidebar and in previous and next links. The first `# Heading` is the page title and the sidebar label.

Which markdown works, and how to write every part, is on the Reference page (`docs/reference.md`). What each part looks like is on the Design system page (`docs/style.md`). Both are built from the real files, so they stay true.

**Links between pages:** write them as the file name, for example `[principles](principles.md)` or `[the writer skill](skills/writer.md)`. The build turns them into the right address. If the target doesn't exist, the build stops and says which page has the broken link.

## The header and footer

`docs/_site.md` holds the header links, the footer tagline, the "Made by" link and the footer link columns (each `###` heading under Footer is one column). Edit it like any markdown file. A link to a page is its file name, like `start.md`.

## Skills

Each skill has its own docs page, built from its `SKILL.md`. To change what a skill says, edit its `SKILL.md` (bump its version and add a line to `CHANGELOG.md`, as `AGENTS.md` says). Two website texts live in the skill's own frontmatter, under `metadata`:

```
metadata:
  plain: "The one-line plain-words description on the card."
  try: "A phrase to say, shown on the card with a Copy button."
```

A skill's group (Always on, Roles, Tasks, Templates, Notes, Behind the scenes) comes from its category and the `GROUPS` list in `web/build.py`. The `SPECIALIST` list only marks the notes skills that lean on Obsidian.

## Add a page

1. Create `docs/my-page.md` with the frontmatter above and a `# Title`.
2. Pick an `order` number. Pages are listed by it.
3. Run `sh web/dev.sh`. It appears in the docs sidebar at `/docs/my-page/`.
4. To make it a website page too, add its file name (without `.md`) to `SITE_PAGES` in `web/build.py`, and add a link to it in `docs/_site.md`.

## Look and feel

Everything visual is in `web/assets/`. Never type a colour or a size directly into a page.

| File | What it controls |
|---|---|
| `tokens.css` | Colours (Flexoki), light and dark, the type scale, line heights, widths and the spacing scale. Change a value here and it changes everywhere. |
| `site.css` | The docs layout and the shared parts: buttons, tables, search, header, footer. |
| `parts.css` | Filter chips, skill and example cards, tiles, do and don't lists, numbered steps. |
| `web.css` | The website layout: hero, bands, the four bricks, "Where to go" cards, the footer yard. |
| `skin.css` | The brick look: studs, lit edges, falling bricks, the finger. |
| `site.js` | Theme toggle, mobile menu, copy buttons, filter chips, search. |
| `fonts/` | Geist and Geist Mono, self-hosted. |
| `og/` | Share images (`node web/og/render.js [name]`). Every docs page and active skill needs one. |

The text colour on each brick colour is calculated when the site is built. If a colour change makes any text pair fall below contrast (7:1 for body and secondary text, 4.5:1 for links, buttons and brick labels), the build stops and says which one.

The logo, the pile of bricks, the footer yard and the favicon are drawn in `web/build.py` (`logo_svg()`, `scene()`, `yard_svg()`, `FAVICON`). The full rules are on the Design system page and in `DESIGN.md`.

## The assistant version

`/start.md` is plain text for AI assistants: the setup instructions plus the whole library. It is built from `library/meta/setup/SKILL.md` and every skill. You don't edit it directly.

## Before you commit

1. `sh web/dev.sh` and look through the pages, in light and dark and on a narrow window.
2. `sh scripts/preflight.sh`: runs every check below in one go (build, packs, privacy, docs consistency, no page wider than a phone screen, and all tests).
3. Add a line to `CHANGELOG.md`.

A push also runs these checks on GitHub (`.github/workflows/check.yml`).

## Publishing

The site is built and served by Cloudflare (Workers Builds) from this repository: build command `python3 web/build.py`, output folder `site` (see `wrangler.jsonc`). Nothing is built by hand. `site/` is not committed except four files (`index.html`, `start.md`, `llms.txt`, `_headers`), kept so changes to the setup text show in a pull request. A build refreshes them, and a repo test fails if they are stale.
