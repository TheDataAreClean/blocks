---
name: vault-setup
description: "Use when organising my notes: setting up a new Obsidian vault or bringing one up to standard (layout, root docs, naming, fields, settings), or applying the same ideas in a spreadsheet or another notes app."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 11
  reviewed: 2026-12-02
  plain: "Organise your notes: layout, names and fields. Obsidian, or adapt it to a sheet."
  try: "Help me organise my recipe notes, in Obsidian or a spreadsheet."
---

# vault setup

Builds on `working-style` and `notes-practice`. Propose the layout, names and fields from my notes and ask before creating, moving or renaming anything; the choices are mine. If a `profile.md` sits next to this file, it holds my house theme and settings; apply them.

## In short
- Propose the layout, names and fields from my notes, and create, move or rename nothing without a yes that names the change.
- One vault per owner or audience, top-level folders by area, each with a `README.md` saying what it holds.
- Names are lowercase and unique, because links resolve by file name. One field name means one thing, values come from a fixed list, dates are `YYYY-MM-DD`.
- Apply my house settings from `profile.md` if there is one. Install plugins with `plugins-and-themes`.
- Not using Obsidian: keep the habits and translate the names to tabs, columns and a `fields` tab, and say what has no equivalent.

## Questions
Ask only what is missing: Who is this vault for? What areas of life or work does it hold? What do you already have? Which tool?

## Layout
- One vault per owner or audience. Split only when people or lifecycle differ (shared business, read-only archive). Areas of one person's life stay as folders in one vault.
- Top-level folders by area. Every top-level folder has a `README.md` saying what it holds.
- Root files: `README.md` (what and where), `home.md` (day-to-day guide with links), `AGENTS.md` (rules for people and AI), `fields.md` (every property, its type, values and where it's read), `.gitignore`.

## Naming
- File and folder names lowercase, except `README.md`, `AGENTS.md`, `SKILL.md`.
- Note names unique across the vault, because links resolve by file name. Put the distinguishing word in the name (`2nd edition menu`), not a folder prefix.
- Images and attachments in an `attachments/` folder inside their area.

## Fields
- Property names are vault-wide: one name, one meaning. When two areas need the same word, prefix the smaller one (`post_type` vs `type`).
- Values lowercase from a fixed list in `fields.md`. Dates `YYYY-MM-DD`, datetimes `YYYY-MM-DDTHH:mm:ss`, amounts positive numbers with direction in another field.
- Links in frontmatter are quoted wikilinks: `edition: "[[3rd edition]]"`.
- Declare types in `.obsidian/types.json` (date, datetime, number, multitext).

## Settings
- Copy `app.json`, `appearance.json`, `core-plugins.json`, the theme folder and theme plugins from a reference vault so every vault looks and behaves the same. Don't copy `workspace*.json`.
- Install plugins with `plugins-and-themes`.
- Set Homepage to open `home.md` (or `README.md`).

## Not using Obsidian
The habits matter more than the app. Keep the ideas, and translate the names:
- A vault is one spreadsheet file or notebook for one owner or audience. A top-level folder becomes a tab (spreadsheet) or folder (notes app), with a short README tab or note saying what it holds.
- One tab per kind of record, one row per record, and the same column name meaning the same thing everywhere.
- `fields.md` becomes a `fields` tab: each column, its type, its allowed values. Turn the lists into drop-downs.
- Keep the naming rules (lowercase, unique names), ISO dates, and raw values with totals in formulas.
- Skip what has no equivalent (`types.json`, themes, Homepage) and say so.

## Example
My recipe notes. Proposed: a `recipes` folder with a `README.md`, names like `lentil soup`, fields `cuisine` and `time_minutes`. I answer yes to that exact list before anything is created.

## Done when
No uppercase names outside the exceptions, no duplicate note names, no broken links, every frontmatter parses, every top-level folder has a README, `fields.md` matches the notes.

## Avoid
Creating, moving or renaming before I approve, copying habits that don't exist in my tool, a deep folder tree, and field names that mean two things.
