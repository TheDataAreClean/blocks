---
name: notes-maintenance
description: "Use when checking, tidying or keeping up my own notes or records on a regular rhythm, in Obsidian or in any other tool (a spreadsheet, a notes app, a folder of files)."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 6
  reviewed: 2026-12-03
  plain: "Check and tidy your notes on a regular rhythm. Reports first, changes only what you approve."
  try: "Run my monthly notes check and tell me what needs attention."
---

# notes maintenance

Builds on `working-style` and `notes-practice`. Keep what I've built in good shape. Check and report first, change only what I approve, and never delete or rewrite my notes' content. The checks below apply in any tool; the tool-specific ones follow.

## In short
- Check and report first. Change only what I approve with a yes that names the change, and never delete or rewrite the content of my notes.
- Run the checks monthly: my workspace rules, names, fields, structure, duplicates and orphans, stale items, private details and docs.
- Before any big move or bulk edit, take a copy, change one area, check it, then continue.
- Use the checks for my tool: Obsidian, a spreadsheet or another notes app.
- Report as fix now, decide and leave, and log what I approve.

## Questions
Ask only what is missing: Which tool and folders? Anything off limits? What did you last check?

## Rhythm
- **When I add something:** use the agreed names, fields and place. Fix it now, not later.
- **Monthly:** run the checks below, then list what needs a decision.
- **Quarterly:** look at what I haven't opened in a while. Suggest archiving it, and keep it readable and out of the way.

## Checks that apply anywhere
- **My workspace rules:** if I have them (`workspace-rules`), check names, folders and fields against them and list what breaks, by rule number. Propose renames as a list and change nothing until I say which.
- **Names, fields, structure** (where my rules don't cover them): consistent case, one name for one thing, no near-duplicates ("budget", "budget 2", "budget final"). The same field means the same thing everywhere, values from the fixed list, dates in one format. Every area has a short note saying what it holds, and nothing sits loose at the top.
- **Duplicates and orphans:** two copies of the same record, records nothing refers to, links that go nowhere.
- **Stale:** things marked active that haven't changed in months. Ask before changing their status.
- **Private:** keys, account numbers, health or other sensitive details in anything that is shared or synced. Flag them; don't move them yourself.
- **Docs:** if the layout or rules changed, the README, the fields list and the changelog still say what is true. Use `tidy-docs` to trim them.

## Checks by tool
Use the one for my tool, on top of the checks above.

| Tool | Checks |
|---|---|
| Obsidian | [broken links, properties, sync copies, plugins, dashboards](templates/obsidian.md) |
| Spreadsheet | [tabs, headers, drop-downs, formulas, lookups](templates/spreadsheet.md) |
| Another notes app | [duplicates, tags or folders, backups](templates/notes-app.md) |

## Report
Group findings as fix now (clear mistakes), decide (needs me) and leave (fine), each short and with where it is. Apply the fixes I approve and log them in the changelog.

## Example
Report on a vault of 200 notes:
- **Fix now:** three notes share one name; two fields use different spellings of "status"; two file names use spaces where my rule 2 says hyphens.
- **Decide:** 14 notes untouched for a year. Keep, archive or leave?
- **Leave:** a long inbox note that is fine as it is.
- Nothing changed yet; each fix waits for my yes.

## Done when
I have a short report with where each item is, nothing changed without my yes, and the approved changes are logged.

## Avoid
Fixing before reporting, rewriting my notes' content, deleting, and a long report that buries the three things that matter.
