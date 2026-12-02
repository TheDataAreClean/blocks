---
title: Set it up yourself
description: Use the skills without the guided setup: copy what you want, fill in a profile, keep your own lessons.
cta: Prefer the guided chat? Setup asks the questions for you.
order: 2
---
# Set it up yourself

The guided setup is a shortcut. Everything it does you can do by hand, and nothing here needs it. It's all plain text.

## In a chat app

1. Open [working-style](skills/working-style.md) and copy it into your app's instructions, or into a project.
2. Add one or two skills that fit what you do. Copy each, and paste it under the working style.
3. Open each skill's profile prompts (a `profile.example.md` beside it, in the repository) and write a few honest lines of your own. Skip anything you'd rather not say. Paste your answers under the skill's name.
4. Add a heading, "My lessons", at the bottom. Leave it empty.
5. If the box is too small, keep the working-style rules short and the skills to the two or three you use.

**Not sure what to write in a profile?** Here is a sample. It is made up, so replace every line with your own or delete it. If a line still says (sample), it describes nobody, and your assistant will remind you.

```
SAMPLE. These lines only show the level of detail that helps.
Replace every one with your own, or delete it.
Until you do, none of this is about you.

Name: (sample) Alex
How you see yourself: (sample) Someone who does their own work and wants help organising it.
What you want help with: (sample) Tidying drafts, checking facts, planning my week.
What you do: (sample) A mix of writing, projects and admin.
Who reads your work: (sample) Colleagues, friends or customers.
Where your work lives: (sample) A notes app and a folder of documents.
Language: (sample) Plain English.
Always or never: (sample) Always ask before changing my text. Never invent facts.
```

## With files

1. Download the [folder](https://github.com/TheDataAreClean/blocks/archive/refs/heads/main.zip), or clone it.
2. Point your assistant at it. Agents that read `AGENTS.md` find their way from there.
3. To link the skills into an agent's skills folder, run `./library/install.sh <folder>`. Add category names to install only some.
4. Copy each `profile.example.md` to `profile.md` and fill it in. `profile.md` is ignored by git, so it stays yours.

## Keep it yours

- Roles are optional. Delete or retire the ones you don't use.
- Change any wording. A skill is a short text file.
- Add your own skill by copying `_templates/skill/SKILL.md`, or show an assistant two examples you liked and ask for a draft.
- Your profile and lessons never need to leave your device.

## What you give up

You lose the questions, the checks on what you pasted, and the reminder to fold lessons in. You keep full control. If you get stuck, the [guided setup](start.md) can pick up from what you have: say "continue setup".
