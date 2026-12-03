# future

What is planned for blocks, and nothing else. Ideas only, none promised, and dates can move. Shipped work lives in `CHANGELOG.md`, so delete an item here when it ships. The public version (without app names) is [docs/roadmap.md](docs/roadmap.md).

Rules:
- One idea per bullet. Start with a verb. Add a short reason after a dash if it isn't obvious.
- Version numbers: a major number for a change to how people use blocks, a minor number for a themed set of new things, a patch for fixes. Numbers start with 0 until the first full release, 1.0.0.

**Next (0.3.x)**
- Test the plugin in Claude Code and the connector in Claude and ChatGPT
- List the plugin in the Claude plugin directory, once tested (steps in `mcp/LISTING.md`)
- List the connector in the ChatGPT directory: needs identity verification, the domain token at `/.well-known/openai-apps-challenge`, a logo, a demo video and a support address (steps in `mcp/LISTING.md`)
- Keep trimming `setup` (about 1,250 words) and `working-style` (about 850), whose `In short` is pasted into everyone's instructions
- Cut the skills still over 600 words toward a page: `writer`, `meeting-notes`, `notes-practice`, `notes-maintenance`, `artist`, `vault-setup`, `plugins-and-themes`, `researcher`, `teacher`, `data-and-views`, `backup-and-sync`, `feedback`, `move-notes`
- Per-page "copy as plain text" button
- Keep the plain-text route (`start.md`, `start-lite.md`, `llms.txt`, per-page `.md`) working everywhere, as the fallback

**0.4.0: your rules**
- Workspace rules: sensible defaults for file names, field names and folder structure, written as plain rules the person can read and change. `setup` asks a few questions and adapts the defaults to their answers, and the rules can be exported for use in other tools. Never renames or moves anything without a yes that names the change
- Per-skill strictness override: let a person set a level for a single skill in their own `profile.md`. Tighter is always allowed, looser only up to a limit the skill sets (suggested: only `analyst`, `researcher`, `decide` and `explain`), and never past adding facts, writing the person's conclusion, or changing files without a yes. A relaxed answer says so and labels what it writes as a draft to rewrite. `adapt` translation stays the one exception. Hand-edited and documented first, `setup` support later. Open: which skills may relax, how to treat `adapt`, hand-edit or `setup`

**0.5.0: your role**
- More role skills: student, designer and manager, built the way `writer` and `researcher` are (marks, asks and points; the person does the work)
- Role bundles: choosing a role in `setup` pre-selects its skills, and the profile questions fit the role

**0.6.0: stay current**
- Update notice, once, when a skill in use has a new version (builds on `skills.json`)
- A feed per skill
- Tag `CHANGELOG.md` entries as public
- Skill health page built from frontmatter (version, reviewed date, status, open lessons), and a learnings digest showing skills with the most open lessons or overdue reviews
- Build checks beyond links: fail on skills over a page, missing sections, or skills missing from the catalogue
- `localhost.sh` warns when the served copy is older than `site/`

**0.7.0: easier to start**
- Shorter phone setup: three questions, then one paste
- Skill finder: two or three questions that point to a skill
- Starter profiles and role bundles
- "Try it" with sample input, and before and after examples on each skill's page
- Skill dependencies, so setup pastes only what is needed

**0.8.0: more assistants**
- Gem or equivalent for Gemini, from `start-lite.md`
- Editor and agent integrations (Cursor, VS Code) reading `library/` or `llms.txt`
- Command-line helper to fetch the setup, list skills and update them
- Embeddable setup button and an offline docs bundle
- Profile import and export: one file to move a setup between assistant apps, with a diff
- Multiple profiles: keep more than one, such as work and personal, and switch by name. Each stays a plain file the person owns and edits; nothing is shared between them or sent anywhere, and the assistant never picks a profile for them
- Search results that show the matching line

**0.9.0: new skills and a tighter loop**
- Weekly review: reads the person's own notes from the week and lists open loops, stale items and what moved, plus a prompt that turns logged lessons into "what to change next"
- Source checker: flags claims in a draft with no source, and quotes that don't match, without adding facts
- Skill chaining: named sequences, such as `meeting-notes` then `edit-text`
- Accessibility statement and a contrast report page
- Decide whether to allow or block AI crawlers (today they are allowed, and `llms.txt` is published on purpose)

**1.0.0: shared by others**
- Community skills, kept clearly apart from the core set, with a check that a draft follows the rules
- Opt-in anonymous lessons, with no personal details
- Translated pages and skills, keeping plain words plain
