# future

A running log of possible features for blocks. Ideas only, none promised. Add one line when you think of something, move it when it ships, and delete it if it stops making sense. The public version (without app names) is [docs/roadmap.md](docs/roadmap.md).

How to use it:
- **One idea per bullet.** Start with a verb. Add a short reason after a dash if it isn't obvious.
- **Status in brackets:** `[idea]`, `[next]`, `[building]`, `[shipped vX.Y.Z]`, `[dropped]`.
- **When it ships,** note the version here and add a line to `CHANGELOG.md`.

## Use it without visiting the site
- Hosted MCP server (read-only): tools like `list_skills`, `get_skill`, `get_setup`, so any assistant that supports connectors can pull skills directly. Built in `mcp/` as its own Worker; serving it from the site's host is still open `[building]`
- Plugin bundle for Claude: the skills already follow the Agent Skills format, so package `library/` as an installable plugin or skill pack with a manifest. Cheapest route, since it reuses the folder as it is. The package build must exclude every `profile.md`, as `scripts/check.sh` does for commits `[building]`
- Custom GPT or app listing for ChatGPT, pointing at the same MCP server or the plain-text URLs `[building]`
- Gem or equivalent for Gemini, loaded from `start-lite.md` `[idea]`
- Editor and agent integrations (for example Cursor or VS Code) that read `library/` from a folder or from `llms.txt` `[idea]`
- Keep the plain-text route working everywhere: `start.md`, `start-lite.md`, `llms.txt` and per-page `.md` stay the fallback for any assistant `[idea]`
- Plugin or connector for Claude, ChatGPT and other assistant apps, so people call a skill by name without copying from the site `[idea]`
- Command-line helper to fetch the setup, list skills and update them `[idea]`
- One-file installable bundle in the open Agent Skills format `[idea]`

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
- Weekly review: reads the person's own notes from the week and lists open loops, stale items and what moved `[idea]`
- Source checker: flags claims in a draft with no source, and quotes that don't match, without adding facts `[idea]`
- Skill chaining: named sequences, such as `meeting-notes` then `edit-text` `[idea]`
- Before and after examples on each skill's page `[idea]`

## Learning loop
- Learnings digest: one command that shows skills with the most open lessons or overdue reviews `[idea]`
- Skill health page built from frontmatter (version, reviewed date, status, open lessons) `[idea]`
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

## Skills 2.0.0 candidate
- Tidy the skills to the rules: add the missing `In short`, `Done when` and `Avoid` sections (22 of 30 lack one), and trim `setup` (about 1,100 words) and `working-style` (about 900), which is pasted into everyone's instructions. Wait for real lessons in the learnings logs first `[idea]`

## Parked
