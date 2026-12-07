# AGENTS.md

For any AI agent working in this folder, whatever the model or tool. The human guide is [README.md](README.md).

## First run
If the person is new here, asks to get set up, or has no `profile.md` anywhere, offer the guided setup: read [`library/meta/setup/SKILL.md`](library/meta/setup/SKILL.md) and follow it step by step, in files mode.

## Using skills
1. Read `library/core/working-style/SKILL.md` and, if present, its `profile.md`. It applies to every task.
2. Match the task to one skill by the `description` in each `<category>/<name>/SKILL.md` frontmatter. Load only that one.
3. Read the skill's `profile.md` if present. If it's missing and the task needs it, ask only the questions you need from `profile.example.md`.
4. Precedence: what the person says now, then the skill, then `working-style`.
5. If an output misses or the person corrects it, offer to log it with `learn`.
6. When you load a skill that has three or more `open` learnings, or was `reviewed` over 90 days ago, say so in one line and offer `improve-skill`. Once; don't nag.
7. If the person's `working-style` profile has a check-in date that has passed, offer the check-in once at the start of a chat (see `improve-skill`). Never mid-task, and never change anything without a yes that names the change.

## Rules for editing
0. **Original work:** these skills help with the person's own work. Start from their material, never present invented facts, quotes, sources or memories as real, and leave decisions to them. A skill refines, organises, checks or explains what the person already made. It never writes something from nothing for them. Word skill descriptions and README lines the same way: "turn my notes into", not "write me a".
1. **Layout:** skills live in `library/<category>/<name>/`. The website's pages are `docs/*.md` (frontmatter `title`, `description`, `order`; tokens `{{cta}}`, `{{prompt}}`, `{{copyall}}`, `{{skills}}`). `web/build.py` turns the docs and skills into `site/` (sidebar, contents, search, a page per skill, `start.md` for assistants, `llms.txt`) and fails on broken internal links. Look and feel lives in `web/assets/` (`tokens.css`, `site.css`, `skin.css`, `site.js`); `scripts/check.sh` checks nothing private would be committed.
2. **One skill per folder:** `library/<category>/<name>/SKILL.md`. Beside it, only what the skill needs: `profile.example.md` (public prompts), `profile.md` (private answers), `learnings.md` (created with the first lesson), `templates/` or examples.
3. **Names:** lowercase words joined by hyphens; `name` matches the folder. Every file is lowercase except `README.md`, `AGENTS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `DESIGN.md`, `FUTURE.md`, `SKILL.md` and `LICENSE`.
4. **Tool-neutral:** never name an AI app or model anywhere; the one named recommendation is Obsidian. Obsidian is where this runs best, not a requirement: the `library/notes/` skills say what each Obsidian feature is for, so the same job can be done in a spreadsheet or another notes app, and they should say so. Voice and positioning rules are in [DESIGN.md](DESIGN.md).
5. **No personal details in `SKILL.md` or `profile.example.md`.** They go in `profile.md`.
6. **Short:** aim for about a page (600 words). That is a target, not a pass mark: up to about 700 is fine; 700 to 900 only when the rules and steps stay clear and reference material (formats, checklists, lists of types) lives in `templates/` beside the skill, linked from `SKILL.md`; 900 is a hard cap that `scripts/check-docs.py` enforces. Open with an `## In short` of three to five bullets and at most 150 words, which `setup` pastes verbatim into a person's instructions, then steps, one short example, "Done when" and "Avoid". Before adding to a long skill, ask whether it is a rule (keep it, and cut one) or reference (move it). Plain-language modes go in a "Ways to help" list, never named commands. Thorough worked examples go in `examples.md` beside the skill; the website shows them and the pasted setup leaves them out. Say what to do. Cut what the model does unprompted. A rule repeated in three skills moves into `working-style`.
7. **Name other skills in backticks** (`working-style`), don't link them: skills are loaded one at a time. Root docs use relative links.
8. **Every edit to a `SKILL.md`** bumps `metadata.version`, sets `metadata.reviewed`, and gets a line in `CHANGELOG.md`. New skills go in the `README.md` catalogue and the `plain` and `try` lines in the skill's frontmatter. Then run `python3 scripts/build-packs.py` and `python3 web/build.py`.
    `sh scripts/preflight.sh` does the rest for you: it rebuilds the packs, the MCP data and `site/`, redraws any share image whose title or text changed (`web/og/manifest.json`), and checks that counts, versions, links and the changelog agree. Commit what it changes.
9. **Don't edit a skill to fix a one-off.** Log it in `learnings.md`.
10. **Retire, don't delete:** set `status: retired`.
11. **Generated, never hand-edited:** the plugin folders (`plugin/` and the marketplace folder at the root) and `mcp/src/data.json` come from `library/` via `python3 scripts/build-packs.py` (run it after any skill edit; CI fails if they are stale). They never include `profile.md` or `learnings.md`. The read-only MCP server is in `mcp/`, the install notes in `mcp/README.md`.
12. **In the owner's Obsidian vault:** no links across vaults or back to Notion, and no plugin installs unless asked.

13. **Before every commit, push or pull request, run `sh scripts/preflight.sh`** and fix everything it reports. It rebuilds the packs and the site and runs the private-word check, the docs consistency check (`scripts/check-docs.py`) and every test. Never push with it red. When you add a page, skill, release or roadmap item, update every place `scripts/check-docs.py` names, and add a check there for any new fact that must stay in step. Once per clone, run `git config core.hooksPath .githooks` so a push is blocked while preflight fails.

14. **The public changelog (`docs/changelog.md`, the site page and its RSS feed) never lists patch releases** (0.2.1, 0.3.2 and so on). Only minor and major releases appear, and only selected, visitor-facing items from them. Patch detail stays in `CHANGELOG.md`. If a patch has a key change readers should know about, it is folded into the public entry of the next minor or major release, written as a new short line then, never announced under the patch. `scripts/check-docs.py` fails if a patch version shows up in the public changelog. From 0.5.0, start each `CHANGELOG.md` line that belongs in a public entry with `- [public] `; `python3 scripts/check-docs.py --public` lists the tagged lines still waiting for one.

15. **Every page must fit a phone screen** (375px and 320px wide): no sideways scrolling, nothing running off the right edge. Long words, URLs and inline `code` must wrap (the base styles set `overflow-wrap` on `code`, `li`, `p` and table cells; keep that). Wide content such as code blocks and tables sits in its own scroller. `scripts/check-mobile.js` checks every built page, runs in preflight and CI, and covers new pages automatically. Run `python3 web/build.py` first, since it checks the built `site/`.

16. **Anything a person has to do follows the walkthrough rules** on the Design system page (`docs/style.md`, "Walkthroughs"): one step at a time, say where we are, name the exact button, say what they will see and what to do if not, an example with every question, plain words (no YAML, frontmatter, repo, prompt, token, MCP or JSON), show before saving, confirm the end, recap, and an easy exit. A file changes only after a yes that names the change; "ok" is not a yes. The plain-words rule is tested in `scripts/test-repo.py`.
17. **Follow `web/presentation.md` when you change what shows on the Home, How to start, Principles, Skills or Examples pages**, and review those pages against it before every release. Reorganise what is there; do not redesign it.

## Frontmatter
```yaml
name: edit-text            # matches the folder
description: "Use when …"  # what and when, one or two sentences
license: CC-BY-4.0
metadata:
  category: edits          # core, roles, documents, edits, notes, meta
  status: active           # draft, active, retired
  version: 2               # +1 on every SKILL.md edit
  reviewed: 2026-11-28     # last edit or review
```

## learnings.md
One table, newest row first: **Date** (`YYYY-MM-DD`), **Status** (`open`, `applied (vN)`, `promoted`, `declined`), **What happened** (the task, the output, what was wanted), **What should change** (an instruction).

## Learning loop
1. **Use:** `working-style` plus one skill.
2. **Capture:** when an output misses, is corrected, or a better way shows up, log it with `learn`. Lessons with no home go to `inbox.md`.
3. **Review:** at three open learnings, or 90 days since `reviewed`, run `improve-skill`.
4. **Promote:** a lesson that fits most skills moves into `working-style`.
5. **Grow:** a request seen three times, or a ripe inbox idea, becomes a skill via `new-skill`, starting as `draft`.
6. **Prune:** a skill unused for six months, or covered by another, is retired.
7. **Tidy:** now and then, or when asked ("tidy the docs"), run `tidy-docs` to cut repetition and filler from the documentation. Keep notes and records in good shape with `notes-maintenance`.

## Private files
This folder is the public repo. Personal files stay in it but are ignored by git: every `profile.md`, `scripts/private-words.txt` (words that must never be published, one per line) and anything in `private/`. Run `scripts/check.sh` before every commit; it stops if anything private would go in.
