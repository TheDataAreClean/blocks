# future

What is planned for blocks, and nothing else. Ideas only, none promised, and dates can move. Shipped work lives in `CHANGELOG.md`, so delete an item here when it ships. The public version (without app names) is [docs/roadmap.md](docs/roadmap.md).

Rules:
- One idea per bullet. Start with a verb. Add a short reason after a dash if it isn't obvious.
- Version numbers: a major number for a change to how people use blocks, a minor number for a themed set of new things, a patch for fixes. Numbers start with 0 until the first full release, 1.0.0.

**Next (0.6.x)**
- Test the plugin in Claude Code and the connector in Claude and ChatGPT
- List the plugin in the Claude plugin directory, once tested (steps in `mcp/LISTING.md`)
- List the connector in the ChatGPT directory: needs identity verification, the domain token at `/.well-known/openai-apps-challenge`, a logo, a demo video and a support address (steps in `mcp/LISTING.md`)
- A feed per skill
- Keep the plain-text route (`start.md`, `start-lite.md`, `llms.txt`, per-page `.md`) working everywhere, as the fallback

**0.7.0: tooling**
- A sources register with an external link check, so dead or moved links are found before readers find them, and a Sources section in `DESIGN.md`, `docs/style.md`, `working-style` and `researcher` (only one skill cites a source today)
- An accessibility check (axe) in the Playwright step of the build, with checks beside it for the skip link, focus outline, 44px targets and colour never being the only cue, which `DESIGN.md` claims and no script tests
- One tool-name rule: the check reads a single list of allowed places (adapter notes, tool-fixed files) in place of today's wide exemptions. Agree the list first
- A renamed-from field, so `scripts/retired-names.txt` records what a renamed skill used to be called
- Regression prompts: two or three fixed prompts for each skill with the expected behaviour, run after every skill edit, so a proposed change is checked before it ships. This closes the lessons, change, check, health loop
- Name the lesson behind each skill change in `CHANGELOG.md`
- A product lens: a short note of who each page and skill is for, checked against what ships

**0.8.0: a personal layer**
- A page that explains the personal layer: what stays on the person's side and what comes from blocks
- One public page for the shared rules (levels, the named yes, the original-work rule, categories) that other repos link to instead of copying, with a check that fails when a skill another repo depends on is renamed or retired
- Guidance in `setup` for more than one vault
- A promote-to-blocks checklist in `new-skill`, for moving a personal skill into the core set. It uses the add-on convention only after atoms has proved it on `writer`. If it is adopted: a whole-file size rule for add-ons (about 400 words) and a trimming method that deletes nothing, by listing every rule before and after and comparing the skill's example answers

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
- Weekly review: reads the person's own notes from the week and lists open loops, stale items and what moved, plus a prompt that turns logged lessons into "what to change next"
- Source checker: flags claims in a draft with no source, and quotes that don't match, without adding facts
- Skill chaining: named sequences, such as `meeting-notes` then `edit-text`
- A contrast report page
- Decide whether to allow or block AI crawlers (today they are allowed, and `llms.txt` is published on purpose)
- Community skills, kept clearly apart from the core set, with a check that a draft follows the rules
- Opt-in anonymous lessons, with no personal details
- Translated pages and skills, keeping plain words plain

**Decided against**
- Holding links to 7:1 contrast. The brand magenta is 6.7:1 in light and 5.1:1 in dark, and meeting 7:1 would change it visibly. Links stay at 4.5:1 (owner, 2026-12-13); revisit only if the brand colour changes
- A per-skill strictness setting, or any profile setting that loosens a level. The levels stay fixed as shipped in 0.3.0. Decided by the owner on 2026-12-03; do not add one in near versions
- Adding `documentation`, `adopt`, `chart-design` or `ux-design` to blocks. They stay in atoms
