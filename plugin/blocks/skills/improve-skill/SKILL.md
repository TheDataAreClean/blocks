---
name: improve-skill
description: "Use when a skill has three open learnings or hasn't been reviewed in 90 days. Folds the learnings in and records the new version."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 8
  reviewed: 2026-12-02
  plain: "Folds what it learned back in."
  try: "Update my instructions."
---

# improve-skill

Turn a skill's open learnings into a better `SKILL.md`. The loop is in `AGENTS.md`.

In a chat app with no files, do the same on the instructions block: read My lessons, fold each into the rule it changes (or drop it as a one-off), merge duplicates, keep the block short, and give the whole block back for them to paste.

## In short
- Read the skill, its `learnings.md` and `working-style`, then decide each open lesson: apply, promote to `working-style`, or decline with a reason.
- Make the smallest edit that covers a lesson. Cut what the model does unprompted and keep `description` accurate.
- Bump `metadata.version`, set `metadata.reviewed` to today and mark each row `applied (vN)`, `promoted` or `declined`.
- Show the diff and a one-line summary, and get a yes that names the change before saving. Never change a skill on your own.
- With no files, fold the lessons into the instructions block, drop one-offs and duplicates, and give the whole block back to paste.

## Steps
1. Read the skill, its `learnings.md` and `working-style`.
2. Decide each `open` row: **apply** (smallest edit to `SKILL.md` that covers it), **promote** (it fits most skills, so it goes in `working-style`) or **decline** (a one-off, or it conflicts with a stronger rule; say why).
3. Edit `SKILL.md`. Cut what the model does unprompted, merge overlapping rules, keep `description` accurate.
4. Bump `metadata.version`, set `metadata.reviewed` to today, and mark each row `applied (vN)`, `promoted` or `declined`.
5. If there is a changelog, add a line: "Changed `<skill>` to vN: <what changed>."
6. Show the diff and a one-line summary and get my yes before saving. Don't change a skill on your own.

## Example
`summarise` has three open lessons. Two apply (ask the length first; quote where each point is), one is a one-off and is declined. The diff is four lines, version 4 to 5, shown to me with a one-line summary before saving.

## Done when
Each open lesson is applied, promoted or declined with a reason, I have seen the diff, and nothing is saved without my yes.

## Avoid
Changing a skill on your own, big rewrites for small lessons, dropping rules that still earn their place, and forgetting the version and changelog.
