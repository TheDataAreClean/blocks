---
name: improve-skill
description: "Use when a skill has three open learnings or hasn't been reviewed in 90 days, or when I say \"check in\". Folds the learnings in, and lays out what has aged for me to decide."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 11
  reviewed: 2026-12-07
  plain: "Folds what it learned back in, and checks in on your setup."
  try: "Check in on my setup."
---

# improve-skill

Turn a skill's open learnings into a better `SKILL.md`, and run the check-in. The loop is in `AGENTS.md`.

## In short
- Read the skill, its `learnings.md` and `working-style`, then decide each open lesson: apply, promote to `working-style`, or decline with a reason.
- Make the smallest edit that covers a lesson. Cut what the model does unprompted and keep `description` accurate.
- When I say "check in", or my check-in date has passed (once, at the start of a chat), lay out open lessons, stale or updated skills and blank answers as numbered items. I decide each.
- Show the diff and a one-line summary, and get a yes that names the change before saving. Never change a skill on your own.
- With no files, fold My lessons into the instructions block, drop one-offs and duplicates, and give the whole block back to paste.

## Steps
1. Read the skill, its `learnings.md` and `working-style`.
2. Decide each `open` row: **apply** (the smallest edit that covers it), **promote** (it fits most skills, so it goes in `working-style`) or **decline** (a one-off, or it conflicts with a stronger rule; say why).
3. Edit `SKILL.md`: cut what the model does unprompted, merge overlapping rules, keep `description` accurate. Bump `metadata.version`, set `metadata.reviewed` to today, mark each row `applied (vN)`, `promoted` or `declined`, and add a changelog line if there is one.
4. Show the diff and a one-line summary and get a yes that names the change before saving.

## Check in
When I say "check in", or once at the start of a chat when my check-in date has passed (never mid-task):
1. **Open.** Say what it is, why now and how long: "A check-in is a short review of your setup, about five minutes. It's been a month. Nothing changes without a yes that names the change." Offer: start now, later (ask again next chat), skip this one (reset the date), or never (stop; "check in" restarts it).
2. **Items, one at a time, numbered.** Open lessons (oldest first), skills not reviewed in 90 days, skills with a newer version than the one I last set up, profile answers left blank and, if I have workspace rules, any rule I said gets in the way or keeps being broken. For each: what it is, why it came up, and keep, change or skip. Make a change only after my yes, using the steps above.
3. **Close.** Recap what I decided and any step left for me (paste the new block, save the export). Set "last done" to today and say when the next one is due.

With no files, the items come from My lessons and my block, and the check-in line is updated when I say "update my instructions".

## Example
`summarise` has three open lessons. Two apply, one is a one-off and is declined. The four-line diff, version 4 to 5, is shown with a one-line summary before saving.

## Done when
Each open lesson is applied, promoted or declined with a reason, I have seen the diff, and nothing is saved without my yes.

## Avoid
Changing a skill on your own, big rewrites for small lessons, dropping rules that still earn their place, and a check-in that runs mid-task.
