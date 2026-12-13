# future

What is planned for blocks, and nothing else. Ideas only, none promised, and dates can move. Shipped work lives in `CHANGELOG.md`, so delete an item here when it ships. The public version (without app names) is [docs/roadmap.md](docs/roadmap.md).

Rules:
- One idea per bullet. Start with a verb. Add a short reason after a dash if it isn't obvious.
- Version numbers: a major number for a change to how people use blocks, a minor number for a themed set of new things, a patch for fixes. Numbers start with 0 until the first full release, 1.0.0.

**Next (0.5.x)**
- Test the plugin in Claude Code and the connector in Claude and ChatGPT
- List the plugin in the Claude plugin directory, once tested (steps in `mcp/LISTING.md`)
- List the connector in the ChatGPT directory: needs identity verification, the domain token at `/.well-known/openai-apps-challenge`, a logo, a demo video and a support address (steps in `mcp/LISTING.md`)
- Keep trimming `setup` (about 840 words, with the chat-mode recipe and role bundles in `setup/templates/`) and `working-style` (about 850), whose `In short` is pasted into everyone's instructions
- Review the skills over 700 words (`writer`, `notes-practice`, `notes-maintenance`, `vault-setup`) for reference material that belongs in `templates/`; no skill is over the 900-word cap, and the cap is checked
- A feed per skill
- Per-page "copy as plain text" button
- Keep the plain-text route (`start.md`, `start-lite.md`, `llms.txt`, per-page `.md`) working everywhere, as the fallback

**0.6.0: small fixes**
- Shipped in this release's work: `edit-text` Simplify and Proofread lines, the `researcher` source line, secondary text at 7:1 with a 7:1 build gate, `install.sh --copy`, the folder-to-group table on Reference, the versioning line in `CHANGELOG.md`, README links to `DESIGN.md` and `CONTRIBUTING.md` (delete these when 0.6.0 is cut)
- Decide whether links must also meet 7:1: magenta is 6.7:1 light and 5.1:1 dark, so meeting it changes the link colour visibly. Ask the owner first
- Use "skills" on reference pages and "helper" only inside step-by-step instructions, and make the "check in" wording agree (docs review, finding 3)
- Say the Obsidian advice, the install commands and the check-in contents once each and link to them from other pages (docs review, findings 4 to 6)
- Run the screenshot review in `web/presentation.md` for Home, How to start, Principles, Skills and Examples (docs review, finding 12)

**0.7.0: tooling**
- A sources register with an external link check, so dead or moved links are found before readers find them
- An accessibility check (axe) in the Playwright step of the build
- A product lens: a short note of who each page and skill is for, checked against what ships

**0.8.0: a personal layer**
- A page that explains the personal layer: what stays on the person's side and what comes from blocks
- A promote-to-blocks checklist in `new-skill`, for moving a personal skill into the core set. It uses the add-on convention only after atoms has proved it on `writer`

**1.0.0: gate**
Before 1.0.0, all of these pass:
- A cold install of the plugin and of the connector, on a machine that has never seen blocks
- Contrast at 7:1 for body and secondary text (built in 0.6.0, rechecked here)
- A VoiceOver pass over Home, How to start, Skills and Examples

**Later (not scheduled)**
- Shorter phone setup: three questions, then one paste
- Skill finder: two or three questions that point to a skill
- Starter profiles
- "Try it" with sample input, and before and after examples on each skill's page
- Skill dependencies, so setup pastes only what is needed
- Gem or equivalent for Gemini, from `start-lite.md`
- Editor and agent integrations (Cursor, VS Code) reading `library/` or `llms.txt`
- Command-line helper to fetch the setup, list skills and update them
- Embeddable setup button and an offline docs bundle
- Profile import and export: one file to move a setup between assistant apps, with a diff
- Multiple profiles: keep more than one, such as work and personal, and switch by name. Each stays a plain file the person owns and edits; nothing is shared between them or sent anywhere, and the assistant never picks a profile for them
- Search results that show the matching line
- Weekly review: reads the person's own notes from the week and lists open loops, stale items and what moved, plus a prompt that turns logged lessons into "what to change next"
- Source checker: flags claims in a draft with no source, and quotes that don't match, without adding facts
- Skill chaining: named sequences, such as `meeting-notes` then `edit-text`
- Accessibility statement and a contrast report page
- Decide whether to allow or block AI crawlers (today they are allowed, and `llms.txt` is published on purpose)
- Community skills, kept clearly apart from the core set, with a check that a draft follows the rules
- Opt-in anonymous lessons, with no personal details
- Translated pages and skills, keeping plain words plain

**Decided against**
- A per-skill strictness setting, or any profile setting that loosens a level. The levels stay fixed as shipped in 0.3.0. Decided by the owner on 2026-12-03; do not add one in near versions
- Adding `documentation`, `adopt`, `chart-design` or `ux-design` to blocks. They stay in atoms
