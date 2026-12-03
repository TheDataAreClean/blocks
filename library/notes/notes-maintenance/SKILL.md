---
name: notes-maintenance
description: "Use when checking, tidying or keeping up my own notes or records on a regular rhythm, in Obsidian or in any other tool (a spreadsheet, a notes app, a folder of files)."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 5
  reviewed: 2026-12-02
  plain: "Check and tidy your notes on a regular rhythm. Reports first, changes only what you approve."
  try: "Run my monthly notes check and tell me what needs attention."
---

# notes maintenance

Builds on `working-style` and `notes-practice`. Keep what I've built in good shape. Check and report first, change only what I approve, and never delete or rewrite my notes' content. The guidelines work in any tool; the checks below are split into the part that applies everywhere and the part for Obsidian.

## In short
- Check and report first. Change only what I approve with a yes that names the change, and never delete or rewrite the content of my notes.
- Run the checks monthly: names, fields, structure, duplicates and orphans, stale items, private details and docs.
- Before any big move or bulk edit, take a copy, change one area, check it, then continue.
- Use the checks for my tool: Obsidian, a spreadsheet or another notes app.
- Report as fix now, decide, and leave. Short and specific, with where each one is, and log what I approve in the changelog.

## Questions
Ask only what is missing: Which tool and folders? Anything off limits? What did you last check?

## Rhythm
- **When I add something:** use the agreed names, fields and place. Fix it now, not later.
- **Monthly:** run the checks below, then list what needs a decision.
- **Quarterly:** look at what I haven't opened in a while. Suggest archiving it, and keep it readable and out of the way.
- **Before any big move or bulk edit:** make a copy first, change one area, check it, then continue.

## Checks that apply anywhere
- **Names:** consistent case, one name for one thing, no near-duplicates ("budget", "budget 2", "budget final").
- **Fields:** the same field means the same thing everywhere. Values come from the fixed list. Dates in one format. Nothing typed that a formula should work out.
- **Structure:** every area has a short note saying what it holds. Nothing sits loose at the top.
- **Duplicates and orphans:** two copies of the same record, records nothing refers to, links that go nowhere.
- **Stale:** things marked active that haven't changed in months. Ask before changing their status.
- **Private:** keys, account numbers, health or other sensitive details in anything that is shared or synced. Flag them; don't move them yourself.
- **Docs:** if the layout or rules changed, the README, the fields list and the changelog still say what is true. Use `tidy-docs` to trim them.

## In Obsidian
- Open the folder as a vault. Check broken links, unresolved links, notes with no links, and frontmatter that doesn't parse.
- Compare property names and values against `fields.md`, and `.obsidian/types.json` for types.
- Look for sync conflict copies (`name 2.md`) and compare before deleting; see `backup-and-sync`.
- Review installed plugins against what I actually use. Suggest removing the rest; see `plugins-and-themes`.
- Open each `.base` or dashboard and check the numbers against a few records by hand.
- Don't rename or move folders that views filter by without updating the views.

## In a spreadsheet
- One tab per record type, one row per record. Look for blank rows in the middle, merged cells, and columns with mixed types.
- Compare the column headers with the `fields` tab. Check drop-downs still cover the values in use.
- Look for typed numbers where a formula belongs, and formulas that point at the wrong range after rows were added.
- Check lookups for missing or duplicate keys.
- Keep a dated copy before restructuring. Use version history to see who changed what.

## In another notes app
- Search for duplicate titles and untagged or unfiled notes.
- Check that tags or folders follow the one scheme I chose, and merge near-duplicates.
- Export or back up on a schedule, in a format I can read without the app.

## Report
Group findings as: fix now (clear mistakes), decide (needs me), and leave (fine). Short, specific, with where each one is. Apply the fixes I approve and log them in the changelog.

## Example
Report on a vault of 200 notes:
- **Fix now:** three notes share one name; two fields use different spellings of "status".
- **Decide:** 14 notes untouched for a year. Keep, archive or leave?
- **Leave:** a long inbox note that is fine as it is.
- Nothing changed yet; each fix waits for my yes.

## Done when
I have a short report with where each item is, nothing changed without my yes, and the approved changes are logged.

## Avoid
Fixing before reporting, rewriting my notes' content, deleting, and a long report that buries the three things that matter.
