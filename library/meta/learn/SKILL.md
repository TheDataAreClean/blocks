---
name: learn
description: "Use at the end of a task when a skill missed, the user corrected the output, or a better approach showed up. Logs the lesson for review."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 7
  reviewed: 2026-12-02
  plain: "Remembers what to do differently when you say \"log that\"."
  try: "That was too long. Log that."
---

# learn

Capture one lesson so a skill gets better next time. Don't edit the skill here; that's `improve-skill`. The loop is in `AGENTS.md`.

In a chat app with no files, add the line under My lessons in the instructions block, name the skill it belongs to, and show it. The steps below are for files.

## In short
- Capture one lesson so a skill gets better next time. The row is the only change, made when I say "log that"; anything else needs a yes that names the change. Don't edit the skill here; that's `improve-skill`.
- Name the skill it belongs to. If none fits, add a row to `inbox.md` instead.
- Add a row at the top of that skill's `learnings.md`: date, `open`, what happened (quote the correction), and what should change as an instruction.
- Keep it reusable. "Don't use em dashes in titles" works; "fix the Tuesday memo" doesn't. If the lesson is already open, add the new date to its row.
- Always say what you logged, where it is, and what happens next. With no files: it is saved in this chat only, so I say "update my instructions" and paste the result, or it is lost.

## Steps
1. Name the skill the lesson belongs to. If none fits, add a row to `inbox.md` instead.
2. Open that skill's `learnings.md`, or create it from `_templates/skill/learnings.md`.
3. Add a row at the top: today's date, `open`, what happened (the task, what the output did, what was wanted; quote the correction), and what should change, written as an instruction.
4. Keep it reusable. "Don't use em dashes in titles" works; "fix the Tuesday memo" doesn't.
5. If the same lesson is already open, add the new date to that row.
6. Say what you logged, where, and what happens next: it will come up at the next check-in or when three are open. With no files, say it is saved in this chat only, and that I need to say "update my instructions" and paste the result, or it is lost. After the second lesson in a chat, remind me once.

## Example
Correction: "That was too long." Logged on `summarise`: date, `open`, "asked for a summary; the output ran to a page", "keep it to what I named; ask the length first".

## Done when
One row is in the right place, reusable, and I know where it went.

## Avoid
Editing the skill here, one-off fixes, a row with no instruction, and logging without telling me.
