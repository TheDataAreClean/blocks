# changelog

What changed in the skills and the site, newest first.

## Rules
1. **One line per change that matters:** skills added, changed, retired or renamed; rules; site structure or design. Not typo fixes.
2. **Newest on top**, under a release heading `## vX.Y.Z (YYYY-MM-DD)`. Changes that haven't shipped yet go under `## Unreleased`.
3. **Start with a verb:** Added, Changed, Renamed, Retired, Removed, Fixed. Name the skill or file, and its new version.
4. **Write it in the same commit as the change.** Never edit a released entry; add a new line that corrects it.
5. **Cutting a release** renames `Unreleased` to the version and date, and adds a summary to `docs/changelog.md`, which feeds the site and its RSS feed.
6. **The public changelog (`docs/changelog.md`) lists only public-facing changes:** new or changed skills, pages and ways to start, written for a reader of the site. Major and minor releases go in; patches (fixes, build, speed, internals) stay in this file unless a person would notice; if one is worth telling readers, it goes in the public entry of the next minor or major release, never under the patch. Borderline calls are checked with the owner. Write each entry as one short bullet; the feed shows them as a list.
7. **Two changelogs, two readers.** This file is the full internal record, one line per change, written with the change. `docs/changelog.md` is the public one. To promote an entry, write a new short line for it at release time instead of copying, in words a visitor understands. Every public line should trace back to a line here.

## Unreleased

- Changed `writer` (version 17, 911 to 730 words): merged the repeated Working rules into In short, folded Voice references and Editing safeguards into Voice, put the paragraph-review format on one line, and kept every command. Fixed `writer/examples.md`, which showed a drafted first draft, a picked title and a suggested rewrite, against the level 1 promise; each now marks or points and the person writes. Changed `setup` (version 19, 1,416 to 1,340 words, which is mostly the pasted loop and the role bundles): merged the mode lines into In short, folded Rules into Avoid and shortened the steps, keeping every step, the loop and the tested wording. Checked headings and required sections across all skills: all match the standard (`working-style` is the base and `proposal-reviews` is retired).
- Changed `researcher` (version 10) and `analyst` (version 5): removed wording that implied they give a conclusion or recommendation ("most defensible conclusion", "recommendation" in the comparison shape), so both match the promise that the conclusion and decision are mine. Audited every skill against the levels and principles: levels, "even if I ask" lines and yes wording all match; no other conflicts. Part of 0.4.0.
- Added `workspace-rules` (level 3, version 1, draft): writes plain, numbered rules for file and folder names, dates, field names, attachments and archive from a few answers, saved in the person's private `profile.md` only after a yes that names the change; checks a list of names against the rules and only lists what breaks; exports the rules as one block. `setup` (version 19) offers it to people who keep notes. Share image, catalogue line, examples and profile prompts added. Third part of 0.4.0.
- Added role bundles: `setup` (version 19, about 1,400 words, up 40) starts from a matching set when the person names a role (student, designer, manager, writer, researcher, teacher, analyst, artist), says so, and lets them drop or add; the role skill's own profile questions fit the role. `docs/skills.md` lists the bundles. Second part of 0.4.0.
- Added three role skills at level 1, each version 1, status draft until used: `student` (questions, quizzes, gaps and a revision plan from my notes; never writes my answers), `designer` (checks my work against my brief and audience; never makes the design) and `manager` (prepares a 1:1, decision or update and lists open loops; never writes the message). Each has `examples.md` and `profile.example.md`, a catalogue line in `README.md` and a share image; `docs/strictness.md` lists them. First part of 0.4.0.
- Changed the roadmap: 0.4.0 and 0.5.0 are merged into 0.4.0 "your rules and your role" (workspace rules, role skills, role bundles); the later versions move down one (0.5.0 stay current to 0.8.0 new skills and a tighter loop). Removed the per-skill strictness setting from the plan: levels stay fixed, and `FUTURE.md` says not to add one in near versions.

## v0.3.0 (2026-12-03)

- Fixed the docs header on phones: the search and theme buttons stay on the right (the hidden desktop button no longer cancels their auto margin).
- Released 0.3.0. Fixed the wording on Home, Principles and the overview so the promise reads the same everywhere ("a yes that names the change; "Ok" is not a yes"), fixed the check-in typo and the Lessons line, and renumbered the roadmap: new 0.4.0 (your rules: workspace rules, per-skill strictness) and 0.5.0 (your role), the old 0.3.0 to 0.6.0 moved to 0.6.0 to 0.9.0. Dropped the relaxed-mode and periodic-deep-review ideas (the check-in covers the second). Added the public 0.3.0 entry to `docs/changelog.md`.
- Fixed the header "Set me up" button to match the theme toggle (40px high, square, 1px edge) and kept the menu links right-aligned beside it.
- Added a call to action on every page: a "Set me up" button in the website and docs headers (on phones it is the first item in the menu, so the header is unchanged), and a closing band above the footer with a line from the page's optional `cta:` frontmatter, a "Set me up" button and a "Can't open the link?" link. How to start and the 404 page have none; Stuck? has a "Back to setup" band. A test fails any built page without the band, `AGENTS.md` and `docs/reference.md` describe `cta`, and the mobile check still passes at 375px and 320px.
- Simplified the closing call to action to one line and one "Set me up" button (the Stuck? page says "Fixed it? Pick up where you left off."), removed "How to start" from the website header since the button goes to the same page, and fixed the menu button showing on desktop in the docs sidebar and as a full-width, 44px button in the phone menu.
- Phone menus: the "Set me up" button now spans the same width as the menu items, and sits at the bottom of the website menu (still at the top of the docs menu).
- The closing call to action is now a full-width pink bar directly above the footer on every page (docs pages too), with a white "Set me up" button.
- Examples page: "You say" lines are now one short sentence a person would type, "It does" says what happens to their material, and "It won't" names the thing the request tempts you to expect. Rules that were typed into the prompt now come from the skill. Balance recorded in `web/presentation.md`.
- Principles: five-item groups now sit as a pyramid (How it's built: 2 bricks over 3) or two wide cards over three (Where it falls short). Rule in `web/presentation.md`.
- Added `web/presentation.md` (eight rules for how the main pages read and look, and a review step before every release) and `AGENTS.md` rule 17. Home: "What it's for" is three bricks and the roof text of the four parts is no longer clipped. Principles: "What it does" and "What it won't do" have five items each.
- The closing bar says the same one line on every page ("Set it up for your own work in ten minutes."); the per-page `cta` frontmatter is gone.
- Changed the website and docs for 0.3.0 (step 7): each skill card, row and page shows a text label for its level ("Level 1: Marks only") with a link to the strictness page; Home says it never changes a file without a yes that names the change and mentions the check-in; How to start says what you should see after each step and links the new Stuck? page, and the words table adds "check in"; Principles adds the explicit-yes promise, a short level section and the limit that a chat app can only offer a check-in when you open a chat; How it improves gains a "Check in" step; the FAQ gains "What is a level?" and "Will it change my files?"; Examples gains "Check in on my setup"; Skills points to the levels. Added `docs/stuck.md` (the five common snags, in the Help and reference group, with a share image and a footer link). A test checks every start page step says what you should see.
- Added the check-in: `improve-skill` (version 9) has a "Check in" section, run when I say "check in" or once at the start of a chat when my check-in date has passed. It says what it is, why now and how long, offers start now, later, skip this one or never, lays out open lessons, skills not reviewed in 90 days and blank answers as numbered items with keep, change or skip, changes nothing without a yes that names the change, and closes with a recap and the next date. `setup` (version 18) puts the check-in line and the same offer in the pasted block's loop. `learn` (version 7) now always says what it logged, where, and what happens next (in chat: saved in this chat only until the updated instructions are pasted). `AGENTS.md` step 7 offers the check-in. Step 5 of 0.3.0.
- Changed `setup` (version 17): a new step "How this gets better" explains "log that" and the check-in in three lines, practises "log that" once on a labelled sample (never kept as a lesson), asks how often to check in (every week, every month or never) and saves "Check-in: monthly, last done <date>"; every step starts with where the person is ("Step 3 of 6"); the hand-over ends with a three-line recap. Trimmed the intro and repeated notes (net 1,251 words). Added a "Check-in" prompt to `working-style/profile.example.md`. The nudge itself and `review-my-setup` come in step 5 of 0.3.0.
- Added strictness levels: every skill now has `level: 1`, `2` or `3` in its frontmatter (1 marks only, 2 answers from my material, 3 changes files only with my yes; `working-style` is the base rule and has none), `docs/strictness.md` explains them, and `skills.json` and the packs carry `level` and `level_label`. Each skill one version up, reviewed 2026-12-02. Level 3 skills now say in In short that a change needs a yes that names the change ("ok" is not a yes): `learn`, `improve-skill`, `new-skill`, `setup`, `tidy-docs` and the seven notes skills. `edit-text` gained the "even if I ask" line. Added an Example to `data-and-views` and `vault-setup`, and an Example and Avoid to `setup`. A test fails any skill with no level or missing its level's line and sections. Step 3 of 0.3.0.
- Added the walkthrough rules (11 rules for anything a person has to do: one step at a time, say what they will see, plain words, show before saving, confirm the end) to `docs/style.md` and `AGENTS.md` rule 16, with a test in `scripts/test-repo.py` that the start page steps use plain words. Step 2 of 0.3.0.
- Changed `setup` (version 15, 1,293 to 1,101 words) and `working-style` (version 17, 956 to 850 words; its In short, which people paste, is unchanged): merged repeated lines, shortened the chat-mode and files-mode text, kept every rule and the pasted loop. First step toward 0.3.0.
- Added `scripts/check-mobile.js`, which fails if any built page overflows a phone screen (375px and 320px); it runs in `scripts/preflight.sh` and CI, and `AGENTS.md` rule 15 and `CONTRIBUTING.md` state the rule for new pages.
- Fixed a mobile layout break: long inline code (the connector address, install lines) ran off the screen on the changelog, start and other pages; inline `code` now wraps. Checked every built page at 375px wide.
- Changed the public changelog rules: `docs/changelog.md` no longer lists patch releases (0.2.1 removed; its key items are not announced until the next minor or major entry), `scripts/check-docs.py` and `scripts/test-packs.py` fail if a patch version appears there, and `AGENTS.md` rule 14 and `CONTRIBUTING.md` state both rules.
- Added `scripts/preflight.sh`, which runs every check in one go (packs, site build, private words, docs consistency, all tests), and `scripts/check-docs.py`, which fails when the docs disagree: skill count, versions across plugin, marketplace, server and changelogs, release dates, roadmap sections against `FUTURE.md`, docs page order and sidebar, share images, install lines and the connector address, and a changed skill with no version bump or changelog line. CI runs it, `.githooks/pre-push` can block a push on it, and `AGENTS.md` rule 13 and `CONTRIBUTING.md` say to run it before every commit, push and pull request.
- Changed `docs/roadmap.md` to mirror `FUTURE.md` by release (0.3.0 to 1.0.0), without app names, and removed the shipped plugin, connector and bundle ideas.
- Fixed the docs: `web/README.md` (skill groups, page lists, hosting, pre-commit steps), the folder tables in `README.md` and `CONTRIBUTING.md`, `AGENTS.md` (file-name list, build-packs step), and the `FUTURE.md` list of skills over 600 words.
- Fixed share images: added `connect`, `privacy`, `roadmap`, `terms` and `skill-notes-practice`, removed the three for retired or renamed skills, and `web/og/render.js` now skips retired skills and takes names to render only those.
- Fixed docs page order so every page has its own number.

## v0.2.1 (2026-11-29)

- Changed the plugin, marketplace and server version to 0.2.1.

- Changed the five roles to one shape (`writer` 13, `analyst` 2, `artist` 11, `researcher` 7, `teacher` 2; reviewed 2026-11-29): each now has the same strict line in its In short (never write the finished work, even if asked), named Commands, Questions and Voice, and an Example and Done when (new on `artist` and `researcher`).
- Added `profile.example.md` (setup questions) to `analyst`, `artist`, `researcher` and `teacher`, as `writer` has.
- Changed the `try` line ("Try saying") on all five roles to ask for marks and questions and leave the writing to me (each one version up again: `writer` 14, `analyst` 3, `artist` 12, `researcher` 8, `teacher` 3).
- Changed the docs footer to the tagline and three links (GitHub, Privacy, Terms); the full link columns stay on the website footer.
- Changed the website build so every link to another site opens in a new tab (`target="_blank"` with `rel="noopener noreferrer"`), including the footer's Made by link.
- Changed the documents, edits, notes and meta skills to the roles' standard (each one version up, reviewed 2026-11-29): the strict "never write it, even if I ask" line in `agenda`, `document-formats`, `meeting-notes`, `reading-notes`, `status-update`, `decide`, `explain`, `plan` and `feedback`; a Questions section across documents, edits and notes; a Voice section across documents and edits; and the missing Example, Done when and Avoid on `document-formats`, `meeting-notes`, `edit-text`, `explain`, `notes-maintenance`, `plugins-and-themes`, `vault-setup`, `data-and-views`, `learn`, `improve-skill`, `new-skill`, `tidy-docs`, `setup` and `writer`.
- Changed `new-skill` to ask for my yes before saving and to build in the strict line; `tidy-docs` now waits for my yes before changing any file.
- Changed the try lines for `explain`, `edit-text`, `data-and-views` and `tidy-docs` to start from my material and leave the writing to me.
- Retired note on `proposal-reviews`: it points to `feedback` and `summarise`.
- Fixed `writer`: the paragraph review no longer offers a suggested version, and "draft" wording now says work from my notes.

## v0.2.0 (2026-11-29)

- Added the page `docs/connect.md` ("Connect your tools"): the plugin install lines, the connector address, and the zip and skills list, in the Start group of the sidebar.
- Changed the website footer to a brand column and three link columns, Guide, Project and Legal (privacy and terms are in Legal); they are the `###` sections of `docs/_site.md`.
- Changed the footer's licence link to read "CC BY", and added an "Or install it" section (plugin, connector, zip) to `docs/start.md`.
- Changed the Examples page: every example has an "It will" row and a quiet "It won't" row, and a closing "Things it will turn down" section. The website shows six; the docs page lists all 14.
- Changed the docs to write the brand as *blocks* (italics) in running text, with a rule in `DESIGN.md`.
- Added a "Reusing blocks" section to `docs/terms.md` (what CC BY 4.0 lets people do, how to credit, an example line), an FAQ answer, and a footer link to it in place of the bare licence link.
- Added `docs/privacy.md` and `docs/terms.md`, and `mcp/LISTING.md` (how to submit to the official plugin directories, moved to FUTURE.md as a later step).
- Changed twelve skills to meet rule 6: each now opens with an `## In short` of three to five bullets (new on `learn`, `improve-skill`, `new-skill`, `setup`, `tidy-docs`, `data-and-views`, `notes-maintenance`, `plugins-and-themes`, `vault-setup`; trimmed on `working-style`, `backup-and-sync`, `notes-practice`). Each bumped one version and reviewed 2026-11-29. A test now fails if any skill loses its In short.
- Changed `web/build.py` to publish `blocks-skills.zip` and `skills.json` on every build; the `BLOCKS_PUBLISH_PACKS` switch is gone.
- Fixed the plugin install lines in the generated plugin README to `/plugin marketplace add TheDataAreClean/blocks` then `/plugin install blocks@blocks`.
- Changed `explain` (version 5): when I give my own understanding, it says what I got right and wrong first, which the Examples page promises.
- Changed the skills to strict by default (`working-style`, `edit-text`, `adapt`, `summarise`, `plan`, `decide`, `meeting-notes`, `artist`, `writer`, `feedback`, `researcher`, `status-update`, `agenda`, `document-formats`, `reading-notes`; each one version up, reviewed 2026-11-29): they mark fixes, gaps and questions, or sort the person's own notes under headings, and the person writes the text. They never write a rewrite, summary, edit or draft, even on request. Translation is the one stated exception, in `adapt`. `writer` has an outline command in place of draft, and the document skills now sort notes under headings instead of writing documents. Updated their `plain` and `try` lines, the README catalogue, the FAQ, the principles page and the matching Examples.
- Added a "Relaxed mode" idea to `FUTURE.md` and `docs/roadmap.md` (an opt-in setting for a short labelled version on request).
- Changed the release numbers: what was 1.0.0 is now 0.1.0, 1.1.0 is 0.1.1, 1.2.0 is 0.1.2 and this release, first called 2.0.0, is 0.2.0. Version 1.0.0 is kept for a later release, and the roadmap in `FUTURE.md` is renumbered to match.
- Changed the plugin, marketplace and server version to 0.2.0.

## v0.1.2 (2026-11-29)

The plugin, the MCP server and the docs navigation (these lines were under Unreleased until the 0.2.0 cut).

- Added an installable plugin (`plugin/blocks/`, with `.claude-plugin/marketplace.json`) and a read-only MCP server (`mcp/`, tools `list_skills`, `get_skill`, `get_setup`), both generated from `library/` by `scripts/build-packs.py`. They never include `profile.md` or `learnings.md`. CI fails if they are out of date.
- Added tests: `mcp/test.mjs` (19 checks of the MCP server) and `scripts/test-packs.py` (15 checks of the packs, the zip switch and the docs navigation), both run in CI. Tapping no longer leaves the scroll cue or skill-list arrows moved on touch screens. Added `scripts/test-repo.py` (28 repo-wide checks of every skill, doc and built page: names, versions, links and anchors, feeds, sitemap, search, private files). It found and fixed a real bug: the contents links on the Examples page did not scroll to their cards. Rule 6 (the In short section) is still missing or off in 12 skills; a test stops that from growing until the 0.2.0 tidy-up.
- Added `blocks-skills.zip` and `skills.json`, built by `web/build.py` from the same pack, (published from v0.2.0).
- Added docs navigation: a breadcrumb on every docs page, "Related skills" at the end of each skill page, a "Skills by job" map on the docs overview, guide pages grouped in the sidebar (Start, How it works, Help and reference, Project) with previous/next following the same order, folding skill groups (the group holding the current page starts open), and a back-to-top button.
- Added `wrangler.jsonc` (site folder as assets, empty `previews` block) so Cloudflare branch preview builds stop failing with a missing `previews` block.
- Added `FUTURE.md`, a running log of possible features (it may name AI apps, so `scripts/check.sh` skips it like this file).
- Changed the docs header: a "Docs" link beside the logo, and search is now a button that opens the input and results in a panel (keyboard: `/` opens, arrows move, Escape closes). Tested on phone and desktop widths.
- Changed the docs overview into a reference-style page with its own text (`docs/_overview.md`); the home page keeps its landing text.
- Added `docs/roadmap.md`, a page of future ideas.
- Changed the changelog feed to show each release as a bulleted list with links to set up and browse, and added the public-only rule above.
- Fixed the docs on a phone: the copy box and its button now stack as on the website, and menu links are larger to tap.

## v0.1.0 (2026-11-28)

First public version. Everything before it was built and reworked the same day, so it is written up as one release.

### Skills
- 30 skills in six folders: `core` (`working-style`, always on), `roles` (`artist`, `researcher`, `writer`, `teacher`, `analyst`), `edits` (`edit-text`, `explain`, `summarise`, `plan`, `decide`, `adapt`, `feedback`), `documents` (`document-formats`, `meeting-notes`, `status-update`, `agenda`, `reading-notes`), `notes` (`notes-practice`, `vault-setup`, `data-and-views`, `plugins-and-themes`, `notes-maintenance`, `backup-and-sync`, `move-notes`) and `meta` (`setup`, `learn`, `improve-skill`, `new-skill`, `tidy-docs`).
- Every skill starts from the person's own work, asks before changing anything, and stops where they take over. Each has `## In short`, steps, an example, "Done when" and "Avoid", and most have an `examples.md`.
- Tool-agnostic: Obsidian is the recommended home, and the notes skills build on `notes-practice`, which maps each habit to Obsidian, Notion, a spreadsheet or a plain notes app. No skill names an AI app.
- Skills that were too specific to one person were generalised or replaced: `proposal-reviews` retired for `feedback`, `notion-migration` is now `move-notes`, `sync-and-git` is now `backup-and-sync`, and `writer` has no built-in voice.
- `working-style` carries a labelled sample profile. It flags any SAMPLE line and never treats it as a fact; `setup` never saves or hands it over.
- `setup` pastes each skill's key rules into the person's block, keeps it under about 800 words with a stated cut order, checks the end wasn't cut off, and reminds them to save lessons and export their setup.

### Learning loop
- "log that", "update my instructions", "export my setup", "continue setup" and "reset" work in a chat app and on files. `learn` and `improve-skill` run in both, and an assistant mentions three open lessons or a 90-day review once.

### Docs
- Pages: Home, How to start, Set it up yourself, Principles, Examples, Skills, How it improves, Other tools, Questions, Style, Reference and this changelog, with plain-text copies of each and `llms.txt` for assistants.
- `start.md` is the full setup for assistants. `start-lite.md` (about 2,200 words) is the short text behind "copy the setup text".
- `README.md`, `AGENTS.md`, `CONTRIBUTING.md` and `DESIGN.md` describe the standard, the tool-agnostic stance and the design rules.

### Site and build
- Two layouts: website pages (home, start, principles, examples, skills) and docs pages under `/docs/`, with clean URLs. Header, footer and links come from `docs/_site.md`.
- The skills page has a "Start with these" strip and one filter chip for each folder. Examples are filterable conversation cards.
- Brick design on tokens (`web/assets/tokens.css`): every font size, line height, width and space is a token. Light and dark follow the system until the visitor chooses, and the build stops if text contrast falls under 4.5:1.
- `web/build.py` builds into a temporary folder and only replaces `site/` when it succeeds, checks every link, and bundles the CSS and JS into hashed files cached for a year. A page makes three requests instead of eight.
- `web/dev.sh` previews with rebuild on change; `web/localhost.sh` keeps it running on macOS.
- `scripts/check.sh` flags private files and AI app names before a commit, and a GitHub check runs it with the build.
- Fixed: the docs menu button showing on wide screens, the 404 page's old `.html` links, overlapping text in the Style page's spacing and type tables, and tighter spacing at the top of the phone home page.
