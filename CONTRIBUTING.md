# Contributing

This is a small toolkit, shared as is. Changes that keep it small, plain and honest are welcome.

## Where things live

| Folder | What is in it |
|---|---|
| `library/` | The skills: `core/`, `roles/`, `documents/`, `edits/`, `meta/`, `notes/`. Each is a folder with a `SKILL.md`. |
| `docs/` | The written pages, as markdown. One file per page. |
| `web/` | What builds and styles the site: `build.py`, `assets/`, `icons/`, and an editing guide in `web/README.md`. |
| `scripts/` | `preflight.sh` (run it before every push), `check.sh` (private or tool-specific words), `check-docs.py` (docs agree with each other and the repo), `check-mobile.js` (no page overflows a phone screen), `build-packs.py` and the tests. |
| `plugin/`, `mcp/` | The plugin (with its marketplace file at the root) and the read-only MCP server. The plugin, the marketplace file and `mcp/src/data.json` are generated, never hand-edited. |
| `FUTURE.md`, `CHANGELOG.md`, `inbox.md` | The roadmap (private wording), the full change record, and loose ideas. |
| `site/` | The built site. Never edited by hand. Only `index.html`, `start.md`, `llms.txt` and `_headers` are committed, so changes to the setup text show in a pull request; `python3 web/build.py` refreshes them and a test fails if they are stale. |

## Changing a skill

1. Edit its `SKILL.md`.
2. Bump `version` and set `reviewed` in its frontmatter.
3. Add a line to `CHANGELOG.md`. Patch releases (0.2.1) never go in the public changelog on the site (`docs/changelog.md`); only selected items from minor and major releases do. A key change made in a patch that readers should know about goes into the public entry of the next minor or major release instead. Tag lines that readers should hear about with `- [public] ` (from 0.5.0); `python3 scripts/check-docs.py --public` lists them at release time.
4. Run `python3 scripts/build-packs.py` so the plugin and server data follow.

Rules for skills (original work only, no app or model names, one named recommendation) are in `AGENTS.md`.

## Changing a page or the look

Page words are in `docs/`. Colours, type and spacing are tokens in `web/assets/tokens.css`. How to write each part is on the Reference page, and what each looks like is on the Design system page. The full guide is `web/README.md`.

## Pages must fit a phone

Every page, including new ones, must fit at 375px and 320px wide with no sideways scroll. Let long words, URLs and inline code wrap, and put wide content in a scroller. `scripts/check-mobile.js` tests every built page (preflight and CI run it; it skips if Playwright isn't installed locally, so run `npm install --no-save playwright` once to get it).

## Before you open a pull request

```
sh scripts/preflight.sh
```

It rebuilds the packs and the site, checks nothing private or app-specific is included, checks the docs agree with each other (skill count, versions, URLs, roadmap, sidebar order, share images), and runs every test. The same steps run in CI on every push. To run it automatically before every push: `git config core.hooksPath .githooks`.
