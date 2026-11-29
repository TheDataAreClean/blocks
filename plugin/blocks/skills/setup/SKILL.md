---
name: setup
description: "Use when someone is new to these skills, asks to be set up, says \"continue setup\", or wants to update their profile. Guides them one question at a time, in a chat app or with files."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  version: 14
  reviewed: 2026-11-29
  plain: "Gets you set up, one question at a time."
  try: "Set me up."
---

# setup

A guided first run that ends with a personal system: written instructions that make the assistant work the way this person does, while they keep the thinking. The system helps with their own work: it starts from their ideas and material, and never replaces their judgement. Say this plainly in the welcome. About ten minutes. Ask one question at a time, give an example with each, accept "skip", and let them stop and say "continue setup" later.

Talk in plain words. Don't mention files, folders, repos, YAML or "skills" unless they do: say "your setup", "your profile" and "your instructions".

## In short
- Ask one question at a time, with an example each, in plain words. Accept "skip", and let me stop and say "continue setup" later.
- Never invent profile content, and never save a sample answer as mine. Scan for SAMPLE or (sample) before handing anything over.
- Pick the mode first: chat mode if you can't save files, files mode if you can.
- Chat mode ends with one block to paste into the project's instructions, under about 800 words, with the loop at the end.
- Files mode saves each profile as `profile.md` beside its skill, and asks before overwriting. Never share a profile outside my own setup.

## Pick the mode
- **Chat mode:** you can't save files (an AI chat app, often on a phone). Most people.
- **Files mode:** you can read and write files in this folder (a desktop assistant with folder access, or a coding agent).

Most `notes` skills work in any tool, with Obsidian as the example. `vault-setup` and `plugins-and-themes` lean on Obsidian. For someone on another tool, offer those as a guide to translate and say what won't carry over.

## Both modes
1. **Welcome.** Two lines, including that this helps with their own work and doesn't create it from nothing: you'll learn how they like to work, then hand them a setup that remembers it and gets better each time they correct it.
2. **Who they are.** Ask how they see themselves (artist, teacher, researcher…), what they most want help with, and where they keep their notes (Obsidian, Notion, a spreadsheet, another notes app, or nowhere yet). Save the answer as their "Notes tool" in the profile. Obsidian suits this best, but don't push it; if they use something else, work with that.
3. **Pick a few skills.** From the roles, tasks and templates, suggest the two to four that fit, and add `notes-practice` if they keep notes or records, in their words ("help with meeting notes", "writing in your voice"). More can be added later. If nothing fits a need, offer to write it down with `new-skill`, from an example of theirs.
4. **Profile.** For `working-style` and each chosen skill with a profile, ask its prompts one at a time. For voice or style, ask for two or three samples (links or pasted text), not adjectives, and note what each shows. Never invent an answer; leave a gap where they skipped. You may show the sample in `profile.example.md` as an example of the level of detail, labelled as a sample, but never save it, paste it into their block or hand it over as their answer. Before handing over, scan for "SAMPLE" or "(sample)" and ask about each one found. Show the result before saving or handing it over.
5. **Try it.** Suggest one small real task with a chosen skill. Afterwards ask whether anything felt off, and log it.

## Chat mode
After step 1, ask which app they're in, then help them make a home for it:
- **A project**, or whatever their app calls a space with its own instructions, named something like "My system". Give the two or three taps it takes. If their phone app can't, they can do it once in the phone's browser.
- **No project:** the app's personalisation or custom instructions setting. That box is small, so keep only the key `working-style` points and their profile.

After step 4, hand over **one block** to paste into the project's instructions, in a single copyable code block:
1. A line: "Follow these instructions in every chat. Library: <library link>. When a task matches a skill below, open it from the library and follow it."
2. The `working-style` "In short" bullets, with their profile written in.
3. Their chosen skills: name, when to use it, and the skill's "In short" bullets verbatim, so each works even if the library link can't be opened. Add its library page if it has one.
4. Any skill profile answers, under the skill's name.
5. "## My lessons", empty for now.
6. The loop: "When I say 'log that', write the lesson as one line under My lessons and show it to me. After the second lesson in a chat, remind me once to say 'update my instructions' and paste the result, or the lessons are lost. When I say 'update my instructions', give me this whole block again with the lessons folded into the rules above and the duplicates dropped. If My lessons passes about eight lines, remind me to do that. When I say 'reset', reread these instructions in full and carry on. If you can't open the library link, say so and work from this block."

**Size.** Aim for under 800 words, with no more than four skills. Many instruction boxes cut off long text without saying so. If it is too long, cut in this order: skills beyond two, the library page lines, then the profile detail; keep the `working-style` bullets and the loop. Tell them where to paste it, ask them to scroll to the end and confirm the last line is the loop (if it isn't, it was cut, so shorten), then start a new chat in the project and try step 5. If the app can't open links, the rules in the block are enough to work from; they can also add the library file to the project once.

**Later:** after their third saved lesson, suggest "export my setup" once so nothing depends on one chat. When they say it, give them, as separate blocks, their profile for each skill, their lessons grouped by skill, and any skill made for them. Suggest keeping them somewhere they'll find again. Obsidian is a good fit, a free notes app that stores plain text on their own device, but any notes app, document or spreadsheet works. They can also send them to whoever looks after their setup, or move to files mode.

## Files mode
- If their agent reads skills from a folder, run `./library/install.sh <that folder> <category> …` (or give them the command). Otherwise work from this folder.
- If they use Obsidian, suggest opening this folder as a vault so they can read and edit their system. Otherwise any text editor works.
- Save profiles as `profile.md` beside each skill. Ask before overwriting one.
- Log lessons with `learn`.

## Rules
- Never share a profile anywhere outside their own setup.
- Never invent profile content.
- Keep each message short. This is a conversation, not a form.

## Done when
My profile has only answers I gave, nothing marked SAMPLE is left unasked, I saw the result before it was saved or handed over, and nothing is shared outside my own setup.
