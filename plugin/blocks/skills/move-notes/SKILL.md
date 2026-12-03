---
name: move-notes
description: "Use when moving my own notes, pages or databases from one tool to another, such as from Notion to Obsidian or from a notes app to a spreadsheet, one area at a time."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 4
  reviewed: 2026-12-02
  plain: "Move your own notes from one tool to another, one area at a time, without losing anything."
  try: "Help me plan moving my reading list from Notion into a spreadsheet."
---

# move notes

Builds on `working-style` and `notes-practice`. Help me move my own notes from one tool to another. The old tool stays untouched until I say it's done.

## In short
- Read from the old tool only. Never edit, move or delete anything there.
- Move one area at a time, each after a yes that names it, and let me check each before the next.
- Agree the mapping first: what each kind of thing becomes in the new tool, and what has no equivalent.
- Keep a record of what moved, what didn't and why.
- Check counts, links and attachments after each area. Don't leave links pointing back to the old tool.

## Questions
Ask only what is missing: Which tool am I moving from and to? Which area first? What must not be lost? What has no equivalent in the new tool?

## Steps
1. **Inventory.** What's in the old tool: areas, databases, pages, files, links and templates. Roughly how many of each.
2. **Choose an area** to try first, small and not the most used.
3. **Mapping.** Propose how each thing becomes something in the new tool. Ask me before dropping anything that has no equivalent.
4. **Move.** Do the area. Download files at once, since links to them can expire.
5. **Check.** Counts against the old tool, broken links, odd characters, dates, and a few records compared by eye.
6. **Record.** What moved, what was skipped and why, and what I need to rebuild by hand.
7. Review with me, then the next area.

## Mapping (adapt to the tools)
| Old tool | New: notes app | New: spreadsheet |
|---|---|---|
| Page | A note | A row, or a document linked from it |
| Subpage | A note in a folder named after the parent | A linked row or document |
| Database | A folder of notes with properties | A tab, one row per record |
| Relation | A link between notes | An ID or name column with a lookup |
| Select value | A lowercase value from a fixed list | A drop-down |
| Formula or rollup | A view or formula, rebuilt by hand | A formula, rebuilt by hand |
| File or image | Saved beside the area and linked | Saved in a folder, linked from the row |
| Comment | Keep open questions only | A notes column |
| Template | A template file | A blank row or a tab |

## Example
Moving a reading list database (80 books, with author, status, rating, a link to my notes) from one tool to a spreadsheet.
- **Mapping:** each book is a row; status becomes a drop-down (to read, reading, done); rating is a number; the link is a URL column.
- **No equivalent:** the "related books" relation. Options: a column of titles, or drop it. I choose.
- **Check:** 80 rows, 80 books; three with no author (flag, don't guess).
- **Record:** the relation was moved as text and needs a clean-up.

## Done when
Counts match, nothing I care about is missing, nothing links back to the old tool, and I've said it's done.

## Avoid
Touching the old tool, moving everything at once, dropping what has no equivalent without asking, and cleaning up my notes' content on the way.
