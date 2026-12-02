---
name: backup-and-sync
description: "Use when I want my own notes or files kept safe: synced across devices, backed up, with a way to go back. Covers cloud sync pitfalls, version history and git, for Obsidian, a spreadsheet or any folder of files."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 5
  reviewed: 2026-12-02
  plain: "Keep your notes safe: synced, backed up, and able to go back."
  try: "Check that my notes are backed up properly and tell me what's missing."
---

# backup and sync

Builds on `working-style` and `notes-practice`. Help me keep my own notes safe. Look first, report, and change nothing until I agree.

## In short
- Ask where my notes live and what copies exist. Sync is not backup.
- Check three layers: sync (same files on my devices), backup (a separate copy I can restore) and history (a way to go back).
- Before any bulk change take a copy, and keep keys and sensitive details out of anything shared or public.
- Test a restore once. A backup you haven't restored is a guess.
- Suggest, and change settings only after a yes that names the change. I run commits and pushes.

## Questions
Ask only what is missing: Where do your notes live? Which devices? What copies exist, and when did you last restore one?

## The three layers
| Layer | Answers | Examples |
|---|---|---|
| Sync | Are my devices showing the same thing? | iCloud, Dropbox, Google Drive, a notes app's own sync |
| Backup | Can I get everything back if this device is lost? | A second copy somewhere else: external drive, another cloud, a private repository |
| History | Can I undo a mistake from last week? | Version history in the tool, or git for a folder of text |

## Sync pitfalls
- Conflict copies appear when two devices edit at once, often named `<name> 2.<ext>` or "conflicted copy". After big moves, look for them, compare with the original, and remove the copy only if identical.
- A file that errors with "resource deadlock" or looks empty may still be syncing or not downloaded. Wait and retry; don't force it.
- Don't rename or recreate a tool's settings folder (such as `.obsidian`) while it's open on another device. Edit files inside it in place.
- Don't put a git history folder inside a synced folder. Keep it outside: `git init --separate-git-dir="$HOME/repos/<name>.git" .`.

## History
- **In a spreadsheet or notes app:** use its version history, and name a copy before a big restructure.
- **For a folder of text files (git):** one repository can hold several folders. Its ignore file lists what not to track (system files, caches, anything that holds keys). Mark images and PDFs as binary and set line endings. Keep a personal repository private.
- A changelog file at the root: structural changes only, newest first, one line each starting with a verb, written in the same commit, never edited later.

## Before pushing
Dry-run what git would track (`git add -n -A`), check nothing ignored slipped in, check file sizes, and show me the result. I run the commit and push, or tell you to.

## Example
My notes are a folder synced by one cloud service, with no other copy.
- **Sync:** yes. **Backup:** none; if the account locks, everything goes. **History:** the service keeps 30 days.
- **Suggest:** a second copy weekly to an external drive or a private repository; check for conflict copies now.
- **Check:** nothing private in what would be copied. Ask me before setting anything up.

## Done when
I know what each layer is doing, what's missing, and how to restore one file and the whole lot.

## Avoid
Treating sync as backup, deleting conflict copies without comparing, changing settings on my behalf, and publishing a repository without checking it for private details.
