---
title: Other tools
description: It runs best in Obsidian, but the same system works in a spreadsheet or any notes app, with some adapting.
cta: Using another tool? Setup adapts to it.
order: 9
---
# Using it with other tools

I use Obsidian, and the instructions are written with it in mind. I recommend it because it keeps your notes as plain text files on your own device, shows them as tables and links, and doesn't lock anything in.

None of the ideas need it, though. The system underneath is simple: one record per note or row, the same field names everywhere, values from a short fixed list, raw numbers with the totals worked out by formula. You can keep that in Google Sheets, Excel, a notes app, or a plain folder of text files. You'll have to do some of the adapting yourself, and a few things have no exact equivalent.

## What carries over as it is

Working style, the roles, documents, edits, and the setup and lessons skills are plain instructions. They don't mention a tool, so they work wherever you keep your notes and whichever assistant you use.

## What needs translating

The notes skills (vault setup, data and views, plugins and themes, notes maintenance, backup and sync, move notes) use Obsidian as the example. Vault setup and plugins and themes lean on it most; the others are general. The thinking in all of them still applies. Tell your assistant where you keep things ("I use a Google Sheet, translate the Obsidian parts") and it can map them across. Here is a rough guide.

| In Obsidian | In a spreadsheet | In another notes app |
|---|---|---|
| A vault | One spreadsheet file | A notebook or top-level folder |
| A folder for each kind of record | One tab for each kind of record | A folder or tag for each kind |
| A note | A row | A note |
| Properties at the top of a note | Columns | Whatever fields it has, or a line at the top |
| `fields.md`, the list of every field | A "fields" tab: each column, its type, its allowed values | A note with the same list |
| A link between notes | An ID or name in a column, with a lookup | A link, if the app has them |
| A Bases view | A filter view or a pivot table | A saved search or filter |
| A formula in a base | A formula in a column | Usually none; keep the numbers in a sheet |
| A dashboard | Charts on a summary tab | Often none |
| Plugins | Add-ons, used sparingly | Extensions, if any |
| Sync and git | The tool's own sharing and version history | The same |

## A worked example: expenses in a sheet

In Obsidian, each expense is a note with properties and a base that groups by month. In a sheet:

| date | amount | category | account | note |
|---|---|---|---|---|
| 2026-03-04 | 420 | food | card | lunch with a friend |
| 2026-03-05 | 1800 | travel | card | train ticket |

- One tab for expenses, one row for each. The column names match the property names.
- A `fields` tab lists each column, its type and allowed values (category: food, travel, home, other). The category column is a drop-down made from it.
- Dates are written the same way everywhere (2026-03-04). Amounts are positive; direction goes in another column.
- A summary tab uses a pivot table by month and category, and a chart. The totals are formulas, never typed.
- Check by hand: add five rows yourself and compare with the pivot.

The thinking is the same. The difference is that a row can't link to a note, so longer notes go in a document linked from the row.

## Notion

If you use Notion, the same habits apply. The words change:

- A **database** with one row per record is the main tool. A page for each thing, not loose pages.
- **Properties** are your fields. Use select and multi-select for fixed lists, and one date format.
- **Relations** link databases, and **rollups** and **formulas** work out totals. Keep the raw numbers in properties and compute the rest.
- **Views** (table, board, filter) are saved on the database. Make one for each question.
- Page history and exports have limits that depend on your plan, and an export loses some relations. Keep a periodic export as your backup.

Ask your assistant to use `notes-practice` with "I use Notion". If it isn't sure how Notion does something, it should say so, not guess.

## What you give up

- Links between records are weaker in a sheet, and plain notes apps rarely have tables you can filter.
- Dashboards and views will be less flexible, or need a separate tool.
- The setup, sync and plugin skills can only advise. They can't do things the tool doesn't offer.
- Moving an existing Obsidian vault into a sheet, or the other way, is manual work. Do one small area first.

If you're starting fresh, I'd still try Obsidian first. If you already live in another tool, keep it. The habits matter more than the app.
