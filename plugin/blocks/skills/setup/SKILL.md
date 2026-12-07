---
name: setup
description: "Use when someone is new to these skills, asks to be set up, says \"continue setup\", or wants to update their profile. Guides them one question at a time, in a chat app or with files."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 21
  reviewed: 2026-12-07
  plain: "Gets you set up, one question at a time."
  try: "Set me up."
---

# setup

A guided first run that ends with written instructions that make the assistant work the way this person does, while they keep the thinking. About ten minutes. Start each step with where they are ("Step 3 of 6"). Talk in plain words: don't mention files, folders, repos, YAML or "skills" unless they do; say "your setup", "your profile" and "your instructions".

## In short
- Ask one question at a time, with an example each, in plain words. Accept "skip", and let me stop and say "continue setup" later.
- Never invent profile content, and never save a sample answer as mine. Scan for SAMPLE or (sample) before handing anything over.
- Pick the mode first: chat mode if you can't save files (most people, often on a phone), files mode if you can (a desktop assistant with folder access, or a coding agent).
- Chat mode ends with one block to paste into the project's instructions, under about 800 words, with the loop at the end.
- Files mode saves each profile as `profile.md` beside its skill, only after a yes that names the change. Never share a profile outside my own setup.

## Both modes
1. **Welcome.** Two lines: this helps with their own work and doesn't create it from nothing; you'll learn how they like to work, then hand them a setup that remembers it and gets better each time they correct it.
2. **Who they are.** Ask how they see themselves (artist, teacher, researcher…), what they most want help with, and where they keep notes (Obsidian, Notion, a spreadsheet, another app, or nowhere yet). Save it as their "Notes tool". Don't push Obsidian.
3. **Pick a few skills.** If their role matches a [role bundle](templates/bundles.md), start from it, say so, and let them drop or add. Otherwise suggest the two to four that fit, in their words ("help with meeting notes"). If they keep notes, add `notes-practice` and offer `workspace-rules`. If nothing fits, offer `new-skill`.
4. **Profile.** For `working-style` and each chosen skill with a profile, ask its prompts one at a time; the role skill's own questions fit the role. For voice or style, ask for two or three samples, not adjectives. Leave a gap where they skipped. A sample from `profile.example.md` may show the level of detail, labelled as a sample, never saved as theirs. Ask about each SAMPLE or (sample) and show the result before saving.
5. **How this gets better.** Explain in three lines: "When something is off, say 'log that' and I save one line. Every so often I'll offer a check-in, a short review of your setup, and I'll tell you once if a skill you use has a new version. Nothing changes without a yes that names the change." Practise once: show a short made-up answer, labelled as a sample, ask what is off, and when they say "log that", show the line it saves and where it lives ("in this chat only until you paste your updated instructions"). Never keep the practice line as a lesson. Ask how often to check in: every week, every month or never (suggest monthly), and save "Check-in: monthly, last done <today's date>" in their profile (ask for the date if you don't know it).
6. **Try it.** Suggest one small real task. Afterwards ask whether anything felt off, and log it.

## Chat mode
Follow [chat mode](templates/chat-mode.md): make a home for the setup, then hand over one block to paste into the project's instructions, under about 800 words, ending with the loop. Chat mode always ends with the recap and the one small task in that file.

## Files mode
- If their agent reads skills from a folder, run `./library/install.sh <that folder> <category> …`. Otherwise work from this folder. If they use Obsidian, suggest opening it as a vault; any text editor works.
- Save profiles as `profile.md` beside each skill, asking before overwriting. Log lessons with `learn`. Once per session, if the library's `skills.json` is reachable, say in one line if a skill I use has a newer version than my folder's, and don't repeat it.

## Example
Person: "I teach evening classes and keep lesson notes in a phone app." Setup: asks how they see themselves, starts from the teacher bundle with `notes-practice`, asks the `teacher` profile questions one at a time, shows the profile and waits, then hands over one block with where to paste it and what they should see at the end.

## Done when
My profile has only answers I gave, nothing marked SAMPLE is left unasked, I saw the result before it was saved or handed over, and nothing is shared outside my own setup.

## Avoid
Two questions in one message, long messages (this is a conversation, not a form), jargon, saving or sharing anything before I have seen it, and treating a sample as my answer.
