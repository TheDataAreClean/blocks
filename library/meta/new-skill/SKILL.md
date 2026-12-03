---
name: new-skill
description: "Use when the same kind of request has come up three times, or an inbox idea is ready, to write it down as a new skill from my own examples."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 10
  reviewed: 2026-12-03
  plain: "Writes down something you keep asking for as a skill, using your own examples."
  try: "Turn how I plan workshops, from these two examples, into a skill."
---

# new-skill

Write down something I keep asking for as a new skill that fits this repo. The rules are in `AGENTS.md`. Start from my examples: outputs I was happy with, and my notes on what I want. Ask for them if I haven't given any, and don't invent rules I didn't ask for.

## In short
- Start from my examples and notes. Ask for them if I haven't given any, and don't invent rules I didn't ask for.
- Check the catalogue first. If an existing skill nearly fits, improve it or add a mode instead of making a new one.
- Copy `_templates/skill/SKILL.md`, name it in lowercase words with hyphens, write `description` as "Use when…", and start it as `draft`.
- Aim for about a page (600 words, never over 900), with an In short of three to five rules and at most 150 words. Move formats and lists into `templates/`. Put thorough examples in `examples.md`.
- Show me the draft and get a yes that names the change before saving. Add it to the `README.md` catalogue and the changelog, and make it `active` once it has worked once or twice.

## Steps
1. Check the catalogue in `README.md`. If an existing skill nearly fits, improve it or add a mode to it instead.
2. Pick a category: `core`, `roles`, `documents`, `edits`, `notes` or `meta`. Add a new one only if none fits.
3. Copy `_templates/skill/SKILL.md` to `<category>/<name>/SKILL.md`. Leave out `learnings.md` until there's a lesson.
4. Write `description` as "Use when…", in one or two sentences: it is what an assistant reads to decide whether to load the skill. Set `status: draft`, `version: 1`, `reviewed` to today.
5. Write the body from the template: the goal in one line, `## In short` (three to five rules that stand alone, with the strict line if it works on my text: never write the finished work, even if I ask), questions to ask, steps, one short example, "Done when" and "Avoid", about a page. Put thorough examples in an `examples.md` beside it, from `_templates/skill/examples.md`. If it needs personal context, add a `profile.example.md` with one prompt per detail; the person's answers go in a private `profile.md`.
6. Add it to the catalogue in `README.md`, remove it from `inbox.md` if it came from there, and log it in the changelog.
7. Set `status: active` once it has been used once or twice without problems.

## Example
I keep asking for a weekly review of my notes. From two outputs I liked: name `weekly-review`, category `notes`, `draft`, three In short rules, a three-step flow, "Done when" and "Avoid". I see the file before it is saved.

## Done when
The skill is `draft`, fits a page, follows the same rules as the others, and I approved it before saving.

## Avoid
Inventing rules I didn't ask for, duplicating an existing skill, and saving without my yes.
