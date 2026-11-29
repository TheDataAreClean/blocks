# future

A running log of possible features for blocks. Ideas only, none promised. Add one line when you think of something, move it when it ships, and delete it if it stops making sense. The public version (without app names) is [docs/roadmap.md](docs/roadmap.md).

How to use it:
- **One idea per bullet.** Start with a verb. Add a short reason after a dash if it isn't obvious.
- **Status in brackets:** `[idea]`, `[next]`, `[building]`, `[shipped vX.Y.Z]`, `[dropped]`.
- **When it ships,** note the version here and add a line to `CHANGELOG.md`.

## Release roadmap
Every idea below is placed in a release. Dates are not promised, and a bundle can move. The rule: a major number for a change to how people use blocks, a minor number for a themed set of new things, a patch for fixes.

**2.0.0: first public release, "use it anywhere"**
- Claude plugin, hosted MCP server, `blocks-skills.zip`, `skills.json`, website page on how to connect, and the skills tidy-up (see "2.0.0 release plan" and "Skills 2.0.0 candidate")
- Keep the plain-text route working everywhere, as the fallback
- Per-page "copy as plain text" button
- ChatGPT listing, if wanted

**2.1.0: stay current**
- Update notice, once, when a skill in use has a new version (builds on `skills.json`)
- A feed per skill
- Tag `CHANGELOG.md` entries as public
- Skill health page built from frontmatter, and the learnings digest
- Build check for missing sections (turned on at 2.0.0, extended here), and `localhost.sh` stale-copy warning

**2.2.0: easier to start**
- Shorter phone setup: three questions, then one paste
- Skill finder: two or three questions that point to a skill
- Starter profiles and role bundles
- "Try it" with sample input, and before and after examples on each skill's page
- Skill dependencies, so setup pastes only what is needed

**2.3.0: more assistants**
- Gem or equivalent for Gemini, from `start-lite.md`
- Editor and agent integrations (Cursor, VS Code) reading `library/` or `llms.txt`
- Command-line helper to fetch the setup, list skills and update them
- Embeddable setup button, offline docs bundle, profile import and export
- Search results that show the matching line

**2.4.0: new skills and a tighter loop**
- Strict mode: a setting in the profile that tightens the boundaries. Marks and questions only, no rewrites, summaries or drafts even on request, and a refusal line when asked to originate work `[idea]`
- Weekly review skill and the weekly review prompt that turns lessons into "what to change next"
- Source checker skill
- Skill chaining
- Accessibility statement and contrast report page
- Decide on AI crawlers

**3.0.0: shared by others**
- Community skills, kept apart from the core set, with a check that a draft follows the rules
- Opt-in anonymous lessons, with no personal details
- Translated pages and skills

## Use it without visiting the site
- Hosted MCP server (read-only): tools like `list_skills`, `get_skill`, `get_setup`, so any assistant that supports connectors can pull skills directly. Shipped as its own Worker at `mcp.blocks.thedataareclean.com/mcp` `[built, untested, public at 2.0.0]`
- Plugin bundle for Claude: the skills already follow the Agent Skills format, so package `library/` as an installable plugin or skill pack with a manifest. Cheapest route, since it reuses the folder as it is. The package build must exclude every `profile.md`, as `scripts/check.sh` does for commits `[built, untested, public at 2.0.0]`
- Custom GPT or app listing for ChatGPT, pointing at the same MCP server or the plain-text URLs `[building]`
- Gem or equivalent for Gemini, loaded from `start-lite.md` `[idea]`
- Editor and agent integrations (for example Cursor or VS Code) that read `library/` from a folder or from `llms.txt` `[idea]`
- Keep the plain-text route working everywhere: `start.md`, `start-lite.md`, `llms.txt` and per-page `.md` stay the fallback for any assistant `[idea]`
- Plugin or connector for Claude, ChatGPT and other assistant apps, so people call a skill by name without copying from the site `[built, untested, public at 2.0.0]` for Claude (plugin) and any connector-capable app (MCP); a ChatGPT listing is still `[building]`
- Command-line helper to fetch the setup, list skills and update them `[idea]`
- One-file installable bundle in the open Agent Skills format: `blocks-skills.zip`, published only when `BLOCKS_PUBLISH_PACKS=1` `[built, untested, public at 2.0.0]`

## Keep it up to date
- Update notice, once, when a skill in use has a new version `[idea]`
- A feed per skill, so people follow only the skills they use `[idea]`
- Tag entries in `CHANGELOG.md` as public, to make promoting them at release time quicker `[idea]`

## Make it easier to start
- Shorter phone setup: three questions, then one paste `[idea]`
- Starter profiles for common kinds of work `[idea]`
- Translated pages and skills, keeping plain words plain `[idea]`

## Share what works
- Community skills, kept clearly apart from the core set `[idea]`
- A check that a draft skill follows the rules before it is shared `[idea]`
- Opt-in anonymous lessons, with no personal details `[idea]`

## Site and docs
- Search results that show the matching line, not just the page `[idea]`
- Per-page "copy as plain text" button for assistants `[idea]`
- Decide whether to allow or block AI crawlers (today they are allowed, and `llms.txt` is published on purpose) `[idea]`

## Skills
- Strict mode: a profile setting with firmer boundaries (marks and questions only, never finished text, even on request) for people who want blocks to stay strictly on their own work `[idea]`
- Weekly review: reads the person's own notes from the week and lists open loops, stale items and what moved `[idea]`
- Source checker: flags claims in a draft with no source, and quotes that don't match, without adding facts `[idea]`
- Skill chaining: named sequences, such as `meeting-notes` then `edit-text` `[idea]`
- Before and after examples on each skill's page `[idea]`

## Learning loop
- Learnings digest: one command that shows skills with the most open lessons or overdue reviews `[idea]`
- `skills.json` (same switch) lists each skill's version and reviewed date `[built, untested, public at 2.0.0]`; next, a skill health page built from frontmatter (version, reviewed date, status, open lessons) `[idea]`
- Weekly review prompt that turns logged lessons into "what to change next" `[idea]`
- Skill dependencies: a skill states which others it builds on, so setup pastes only what is needed and stays under the word limit `[idea]`

## Site and docs (more)
- Skill finder: two or three questions that point to a skill, for people who don't know the names `[idea]`
- Role bundles: one paste for a role such as researcher or analyst `[idea]`
- "Try it" with sample input next to each skill's example prompt `[idea]`
- Profile import and export: one file to move a setup between assistant apps, with a diff `[idea]`
- Offline docs bundle: a zip of the plain-text docs and skills `[idea]`
- Accessibility statement and a contrast report page `[idea]`
- Embeddable setup button for other sites `[idea]`

## Build and tooling
- Build checks beyond links: fail on skills over a page, missing `In short` sections, or skills missing from the catalogue `[idea]`
- `localhost.sh` warns when the served copy is older than `site/` `[idea]`

## 2.0.0 release plan
The first public entry is 2.0.0, released together with the website page. Nothing below is announced before then. Already built and kept off the site: the plugin (`plugin/blocks/`), the MCP server (`mcp/`, live at `mcp.blocks.thedataareclean.com`), `blocks-skills.zip` and `skills.json` (off unless `BLOCKS_PUBLISH_PACKS=1`).
- Test the plugin in Claude Code and the server in Claude and ChatGPT `[next]`
- Finish the skills tidy-up below `[built, awaiting your tests and tag]`
- Turn on `BLOCKS_PUBLISH_PACKS=1` in the site build `[built, awaiting your tests and tag]`
- Write the web page: how to connect (plugin, connector URL, zip), with the setup steps per app `[built, awaiting your tests and tag]`
- Add the public 1.0-style changelog entry for 2.0.0, cut the release, and tag it `[built, awaiting your tests and tag]`
- (Moved to Directories below.)

## Directories (later)
Listing in the official plugin directories, once the plugin and connector have been used in real clients. The steps, checked 2026-11-29, are in `mcp/LISTING.md`.
- Submit the plugin to the Claude plugin directory (`claude.ai/directory/manage`, "Plugin bundle", path `plugin/blocks`); the checklist is already met `[idea]`
- Submit the connector to the ChatGPT directory: needs OpenAI identity verification, the domain token at `/.well-known/openai-apps-challenge`, a logo, a demo video and a support address (privacy and terms pages now exist) `[idea]`

## Skills 2.0.0 candidate
A tidy-up pass over the skills, to do once real lessons show which ones fail in use. Found by reading all 30 skills on 2026-11-28; the rules are in `AGENTS.md`, rule 6.
- Add the missing `## In short` (three to five bullets, which `setup` pastes) to: `proposal-reviews`, `improve-skill`, `learn`, `new-skill`, `setup`, `tidy-docs`, `data-and-views`, `notes-maintenance`, `plugins-and-themes`, `vault-setup` `[idea]`
- Add the missing `Done when` to: `working-style`, `document-formats`, `meeting-notes`, `proposal-reviews`, `edit-text`, `explain`, `improve-skill`, `learn`, `setup`, `tidy-docs`, `notes-maintenance`, `plugins-and-themes`, `artist`, `researcher`, `writer` `[idea]`
- Add the missing `Avoid` to: `document-formats`, `meeting-notes`, `proposal-reviews`, `explain`, `improve-skill`, `learn`, `setup`, `tidy-docs`, `data-and-views`, `notes-maintenance`, `plugins-and-themes`, `vault-setup`, `writer` `[idea]`
- Trim `setup` (about 1,100 words) to under a page, moving detail into `examples.md` `[idea]`
- Trim `working-style` (about 900 words), since its `In short` is pasted into everyone's instructions `[idea]`
- Cut seven skills over 600 words toward a page: `writer`, `meeting-notes`, `notes-practice`, `move-notes`, `notes-maintenance`, `backup-and-sync`, `feedback` (590) `[idea]`
- Then turn on the build check for missing sections (see "Build and tooling"), which fails today for 22 skills `[idea]`
- Gather evidence first: on 2026-11-28 `inbox.md` was empty and the two learnings logs (`working-style`, `writer`) held only a few rows, so nothing yet showed which skills fail in use. Use `learn` for a while, then run `improve-skill` where lessons pile up `[idea]`
- Release as 2.0.0 together with the plan above, with each edit bumping the skill's `version` and `reviewed` and getting a `CHANGELOG.md` line `[idea]`

## Parked
