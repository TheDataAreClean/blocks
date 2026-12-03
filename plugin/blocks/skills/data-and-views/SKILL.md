---
name: data-and-views
description: "Use when keeping my records as Obsidian notes and showing them with Bases tables or Datacore dashboards, or doing the same in a spreadsheet."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 9
  reviewed: 2026-12-02
  plain: "Keep your records as notes or rows, with tables and dashboards. Obsidian, or adapt it to a sheet."
  try: "Here are my expenses. Propose the fields and a monthly view, and ask before creating anything."
---

# data and views

Builds on `working-style` and `notes-practice`. Model what my records already are. Propose the fields and views, and ask before creating or changing them; I decide what to track.

## In short
- One note or row per record, one folder or tab per record type, and the fields are the data.
- Keep raw values and work out totals by formula, never by hand.
- Propose the fields and views, and create or change nothing without a yes that names the change. I decide what to track.
- Use Bases tables first, dashboards only when tables aren't enough. In a spreadsheet, use tabs, lookups, filter views and charts instead.
- Done when every column has a display name, numbers match a hand check, and each view answers one question.

## Questions
Ask only what is missing: What are the records? What do you want to answer with them? Which tool? What do you track today?

## Modelling
- One note per record (a transaction, a task, an expense line). Its frontmatter is the data; the body is free notes.
- One folder per record type, so views can filter by path. Don't move or rename those folders without updating every view.
- Relations are quoted wikilinks in frontmatter. A note can show what links to it by embedding a base view filtered on `this.file`.
- Keep raw values and compute the rest (monthly cost, net, totals) in formulas, never by hand.

## Bases (default)
A `.base` file is YAML next to its data:
- `filters`: `file.path.startsWith("area/folder/")`, `note.status == "active"`, combined with `and` / `or`.
- `formulas`: `net: 'if(note.type == "income", note.amount, -note.amount)'`.
- `properties`: a sentence-case `displayName` for every column.
- `views`: `type: table`, `order`, `sort`, `groupBy`, `summaries` (`formula.net: Sum`).
- Link to a base as `[[name.base|label]]`, or embed one view as `![[name.base#View]]`. Base code blocks inside notes may not render, so prefer files.

## Dashboards (when tables aren't enough)
- Datacore `datacorejsx` block: `dc.useQuery('@page and path("area/folder")')`, read fields with `page.value("field")`, end with `return function View() { ... }`.
- Charts plugin: `window.renderChart(chartJsConfig, element)` for bars and lines. Draw treemaps yourself.
- Use theme variables (`var(--text-muted)`) so it works in light and dark.
- One dashboard per area, with a period picker, a few totals, one trend and a breakdown. Format numbers for the locale.

## In a spreadsheet
The model carries over as it is; only the names change.
- One tab per record type, one row per record, a column per field. Keep raw values; work out net, monthly cost and totals with formulas, never by typing them.
- Relations are an ID or name column with a lookup (`XLOOKUP`, `VLOOKUP`). There are no backlinks, so add a summary view where I need them.
- Bases views become filter views or pivot tables, one per question. Dashboards become charts on a summary tab with a period picker, a few totals, one trend and one breakdown.
- Keep a `fields` tab (column, type, allowed values) and turn the lists into drop-downs.
- Say what is harder here (live links between records, per-record notes) so I can decide whether it is worth it.

## Example
My expenses. Proposed: one note per expense with `date`, `amount`, `category` and `account`, and a table grouped by month with a total by formula. Nothing is created until I say yes to those fields and that view.

## Done when
Every column has a display name, numbers match a hand check on a few records, and each view answers one question.

## Avoid
Creating fields or views before I agree, totals typed by hand, one view trying to answer many questions, and dashboards where a table would do.
