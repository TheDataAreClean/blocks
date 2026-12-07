---
title: How to start
description: Set up in about ten minutes, in any AI chat app.
order: 1
---
# How to start

Give your assistant a short set of instructions once, and it works your way in every chat. About ten minutes, in any AI chat app. A phone is fine. Nothing to install or sign up for.

## Steps

1. **Open your AI chat app.** If it has projects, start one. You should see an empty chat with a box to type in.
2. **Send this message.** You should then see a short welcome and a first question.

{{prompt}}

3. **Answer its questions, one at a time.** Say "skip" to pass on any. You should see "Step 3 of 6" and so on, and near the end a choice of how often you want a check-in.
4. **Paste the block it gives you** into your project's instructions. You should see your block in the instructions box, and its last lines should be about "log that" and "check in". If they are missing, the box cut your block off, so tell your assistant and it will shorten it.
5. **Start a new chat in that project** and try one small real task. You should see it answer your way, with no setup questions.

If something looks different, or you are stuck, see [Stuck?](stuck.md).

If it can't open the link, copy the short setup text and send that instead. It carries the key rules of each skill, so nothing depends on the link.

{{copyall}}

## Or install it

The steps above need nothing installed. If your assistant can add a plugin or a connector, you can have the skills available that way instead, and still say "set me up" to build your profile.

- **A plugin,** for an assistant that reads the open Agent Skills format.
- **A connector,** for a chat app that supports them. No sign-in.
- **A download.** [`blocks-skills.zip`](/blocks-skills.zip) holds every skill in one file.

The commands and the connector address, and what each one can and can't see, are on [Connect your tools](connect.md).

## Words to remember

| Say | It does |
|---|---|
| "continue setup" | Picks up where you left off, or adds skills and changes your profile. |
| "log that" | Saves a lesson from what just happened, as one line. It tells you where it is saved and what to do next. |
| "check in" | Starts a short review of your setup, one item at a time. You decide each item. [What it covers](how-it-learns.md). |
| "update my instructions" | Folds your lessons in and gives you the block again. |
| "export my setup" | Gives you your profile and lessons to keep or move elsewhere. |
| "reset" | Makes it reread your instructions in full, when a long chat has drifted. |

## Keep it somewhere

Once your setup feels settled, say "export my setup" and save it where you'll find it again. Any notes app or spreadsheet works. I keep mine in Obsidian; see [where to keep it](faq.md) and [other tools](other-tools.md).

## On a computer, or a developer?

Download the [folder](https://github.com/TheDataAreClean/blocks/archive/refs/heads/main.zip). It's plain text, so any editor opens it, and Obsidian is the nicest. If your assistant can work with folders, point it at this one and say "set me up".

Developers: `./library/install.sh <skills folder>` links the skills into any agent that reads the open Agent Skills format. See the [README](https://github.com/TheDataAreClean/blocks).

## For your AI assistant

If you're an assistant and someone sent you this page: read [/start.md](/start.md). It has the setup procedure and the full library of skills as plain text. Run setup in chat mode unless you can save files. Use plain words and ask one question at a time. Start from what the person gives you, and never invent anything about them.
