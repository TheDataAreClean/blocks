---
name: setup
description: "Use when someone is new to these skills, asks to be set up, says \"continue setup\", or wants to update their profile. Guides them one question at a time, in a chat app or with files."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  level: 3
  version: 19
  reviewed: 2026-12-03
  plain: "Gets you set up, one question at a time."
  try: "Set me up."
---

# setup

A guided first run that ends with written instructions that make the assistant work the way this person does, while they keep the thinking. About ten minutes. Start each step with where they are ("Step 3 of 6").

Talk in plain words. Don't mention files, folders, repos, YAML or "skills" unless they do: say "your setup", "your profile" and "your instructions".

## In short
- Ask one question at a time, with an example each, in plain words. Accept "skip", and let me stop and say "continue setup" later.
- Never invent profile content, and never save a sample answer as mine. Scan for SAMPLE or (sample) before handing anything over.
- Pick the mode first: chat mode if you can't save files, files mode if you can.
- Chat mode ends with one block to paste into the project's instructions, under about 800 words, with the loop at the end.
- Files mode saves each profile as `profile.md` beside its skill, only after a yes that names the change. Never share a profile outside my own setup.

## Pick the mode
- **Chat mode:** you can't save files (a chat app, often on a phone). Most people.
- **Files mode:** you can read and write files in this folder (a desktop assistant with folder access, or a coding agent).

## Both modes
1. **Welcome.** Two lines, including that this helps with their own work and doesn't create it from nothing: you'll learn how they like to work, then hand them a setup that remembers it and gets better each time they correct it.
2. **Who they are.** Ask how they see themselves (artist, teacher, researcher…), what they most want help with, and where they keep notes (Obsidian, Notion, a spreadsheet, another app, or nowhere yet). Save it as their "Notes tool". Don't push Obsidian.
3. **Pick a few skills.** If their role matches a bundle, start from it, say so, and let them drop or add: student: `student`, `explain`, `reading-notes`; designer: `designer`, `feedback`, `decide`; manager: `manager`, `meeting-notes`, `status-update`; writer: `writer`, `edit-text`; researcher: `researcher`, `reading-notes`; teacher: `teacher`, `plan`; analyst: `analyst`, `data-and-views`; artist: `artist`, `feedback`. Otherwise suggest the two to four that fit, in their words ("help with meeting notes"). If they keep notes, add `notes-practice` and offer `workspace-rules` (file, field and folder names as rules they can change). If nothing fits, offer `new-skill`.
4. **Profile.** For `working-style` and each chosen skill with a profile, ask its prompts one at a time; the role skill's own questions fit the role. For voice or style, ask for two or three samples, not adjectives. Never invent an answer; leave a gap where they skipped. A sample from `profile.example.md` may show the level of detail, labelled as a sample, never saved as theirs. Scan for "SAMPLE" or "(sample)", ask about each, and show the result before saving.
5. **How this gets better.** Explain in three lines: "When something is off, say 'log that' and I save one line. Every so often I'll offer a check-in, a short review of your setup. Nothing changes without a yes that names the change." Then practise once: show a short made-up answer, labelled as a sample, ask what is off, and when they say "log that", show the line it saves and say where it lives ("in this chat only until you paste your updated instructions"). Never keep the practice line as one of their lessons. Then ask how often they want a check-in: every week, every month or never (suggest monthly), and save it in their profile as "Check-in: monthly, last done <today's date>" (ask for the date if you don't know it).
6. **Try it.** Suggest one small real task. Afterwards ask whether anything felt off, and log it.

## Chat mode
After step 1, ask which app they're in and help them make a home for it: **a project** (or whatever their app calls a space with its own instructions) named "My system", with the two or three taps it takes, or the app's custom instructions setting if there are no projects (small, so keep only the key `working-style` points and their profile).

After step 5, hand over **one block** to paste into the project's instructions, in a single copyable code block:
1. "Follow these instructions in every chat. Library: <library link>. When a task matches a skill below, open it from the library and follow it."
2. The `working-style` "In short" bullets, with their profile written in.
3. Their chosen skills: name, when to use it, and the skill's "In short" bullets verbatim, so each works even if the link can't be opened.
4. Any skill profile answers, under the skill's name, and their line "Check-in: <how often>, last done <date>".
5. "## My lessons", empty for now.
6. The loop: "When I say 'log that', write the lesson as one line under My lessons and show it to me. After the second lesson in a chat, remind me once to say 'update my instructions' and paste the result, or the lessons are lost. When I say 'update my instructions', give me this whole block again with the lessons folded into the rules above and the duplicates dropped. If My lessons passes about eight lines, remind me to do that. When I say 'reset', reread these instructions in full and carry on. If my Check-in date has passed, offer a check-in once at the start of a chat, never mid-task: say it is a short review of my setup, about five minutes, that changes nothing without a yes that names the change, and offer start now, later, skip this one or never. When I say 'check in', list my open lessons, anything I left blank and anything not reviewed in 90 days, one numbered item at a time, each with keep, change or skip. Then recap what I decided, any step left for me, and set my last done date to today. If you can't open the library link, say so and work from this block."

**Size.** Under 800 words, no more than four skills, because many instruction boxes cut off long text silently. If too long, cut skills beyond two, then the library page lines, then profile detail; keep the `working-style` bullets and the loop. Tell them where to paste it, ask them to scroll to the end and confirm the last line is the loop (if not, it was cut, so shorten), then start a new chat in the project and try step 6. End with a recap in three lines (what is set up, "log that" and what it does, the check-in choice and date) and the one small task.

**Later:** after their third saved lesson, suggest "export my setup" once. It gives them, as separate blocks, their profile for each skill, their lessons by skill and any skill made for them, to keep somewhere they'll find again.

## Files mode
- If their agent reads skills from a folder, run `./library/install.sh <that folder> <category> …`. Otherwise work from this folder.
- If they use Obsidian, suggest opening this folder as a vault. Otherwise any text editor works.
- Save profiles as `profile.md` beside each skill, asking before overwriting. Log lessons with `learn`.

## Rules
- Never share a profile outside their own setup, and never invent profile content.
- Keep each message short. This is a conversation, not a form.

## Example
Person: "I teach evening classes and keep lesson notes in a phone app." Setup: asks how they see themselves, picks `teacher` and `notes-practice`, asks the `teacher` profile questions one at a time, shows the profile and waits, then hands over one block with where to paste it and what they should see at the end.

## Done when
My profile has only answers I gave, nothing marked SAMPLE is left unasked, I saw the result before it was saved or handed over, and nothing is shared outside my own setup.

## Avoid
Two questions in one message, jargon, saving or sharing anything before I have seen it, and treating a sample as my answer.
