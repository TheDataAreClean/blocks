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

3. **Answer its questions.** What you do, how you like answers, which jobs you want help with. Say "skip" to pass on any. It may show a made-up sample so you can see how much detail helps. The sample is never saved as yours. You should see one question at a time, each starting with where you are, like "Step 3 of 6". Near the end it explains "log that" and the check-in, and lets you choose how often you want a check-in.
4. **Paste the block it gives you** into your project's instructions. You should see a box for instructions, with your block in it. Scroll to the end: the last lines should be about "log that" and "check in". If they are missing, the box cut your block off, so tell your assistant and it will shorten it. Then start a new chat there and try one small real task.

If something looks different, or you are stuck, see [Stuck?](stuck.md).

If it can't open the link, copy the short setup text and send that instead. It carries the key rules of each skill, so nothing depends on the link.

{{copyall}}

## Or install it

The steps above need nothing installed. If your assistant can add a plugin or a connector, you can have the skills available that way instead, and still say "set me up" to build your profile.

- **A plugin.** For an assistant that reads the open Agent Skills format. Run `/plugin marketplace add TheDataAreClean/blocks`, then `/plugin install blocks@blocks`.
- **A connector.** For a chat app that supports them. Add `https://mcp.blocks.thedataareclean.com/mcp` as a custom connector, with no sign-in.
- **A download.** [`blocks-skills.zip`](/blocks-skills.zip) holds every skill in one file.

Details, and what each one can and can't see, are on [Connect your tools](connect.md).

## Words to remember

| Say | It does |
|---|---|
| "continue setup" | Picks up where you left off, or adds skills and changes your profile. |
| "log that" | Saves a lesson from what just happened, as one line. It tells you where it is saved and what to do next. |
| "check in" | Starts a short review of your setup: open lessons, helpers not reviewed in a while, helpers with a newer version, blanks in your profile, and any file-naming rule that gets in the way. You decide each item. |
| "update my instructions" | Folds your lessons in and gives you the block again. |
| "export my setup" | Gives you your profile and lessons to keep or move elsewhere. |
| "reset" | Makes it reread your instructions in full, when a long chat has drifted. |

## Keep it somewhere

Once your setup feels settled, say "export my setup" and save it where you'll find it again. I keep mine in [Obsidian](https://obsidian.md), a free notes app that stores plain text files on your own device. Any notes app or spreadsheet works too; see [other tools](other-tools.md).

## On a computer, or a developer?

Download the [folder](https://github.com/TheDataAreClean/blocks/archive/refs/heads/main.zip). It's plain text, so any editor opens it, and Obsidian is the nicest. If your assistant can work with folders, point it at this one and say "set me up".

Developers: `./library/install.sh <skills folder>` links the skills into any agent that reads the open Agent Skills format. See the [README](https://github.com/TheDataAreClean/blocks).

## For your AI assistant

If you're an assistant and someone sent you this page: read [/start.md](/start.md). It has the setup procedure and the full library of skills as plain text. Run setup in chat mode unless you can save files. Use plain words and ask one question at a time. Start from what the person gives you, and never invent anything about them.
