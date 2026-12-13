# blocks

Use AI to organise your work, not to do it. Small skills that keep AI in a supporting role, so you stay the one doing the thinking.

If you're not technical, they make an assistant easier to talk to and its answers more useful. If you are, they're a simple system you can build on. Either way, you keep doing the thinking; the assistant helps with the work.

This is for your own work. You bring the ideas, notes and drafts; it helps you refine and organise them. It isn't meant to make things from nothing. Read the [principles](docs/principles.md), the [examples](docs/examples.md), or [how to start](docs/start.md).

Website: **[blocks.thedataareclean.com](https://blocks.thedataareclean.com)**

## What it is, and what it isn't
- A set of plain instructions I've found useful, written down so they can be reused.
- Not an app, a service or a course. There's nothing to sign up for.
- It won't do your thinking for you or invent things as if they were yours. It helps an assistant work the way you do, so you spend less time explaining.
- It works with whichever AI chat app you already use, and with whichever tool you keep your notes in. It runs best in Obsidian; elsewhere it needs some adapting ([other tools](docs/other-tools.md)).
- Free to copy, change and share.

## Start
**In any AI chat app, on your phone or computer.** Start a project if your app has one, and send:

```
Set me up using https://blocks.thedataareclean.com/start.md
```

It asks a few questions, one at a time, then gives you a block to paste into your instructions. Say "log that" when something misses, "update my instructions" now and then, and "export my setup" to take it elsewhere.

**Where to keep it.** I keep mine in [Obsidian](https://obsidian.md), a free notes app that stores plain text on your own device, and it's what I'd recommend. Open this folder as a vault to read and edit everything, and keep your exported profile and lessons there. Everything is plain text, so a spreadsheet or any other notes app works too, with some adapting on your side: see [other tools](docs/other-tools.md).

**If your assistant can work with folders,** point it at this folder and say "set me up". Your profile is saved beside each skill.

**Developers.** `./library/install.sh <skills folder>` links the skills into any agent that reads the open [Agent Skills](https://agentskills.io) format. Add categories to install only some: `./library/install.sh <folder> roles edits`. Add `--copy` first to copy the skills instead of linking them (the folder is gitignored). Agents that read `AGENTS.md` can work from this folder directly. To change the site or the skills, see [CONTRIBUTING.md](CONTRIBUTING.md) and [DESIGN.md](DESIGN.md).

## Skills
✎ asks for a short profile.

**Always on**

| Skill | What it does |
|---|---|
| [working-style](library/core/working-style/SKILL.md) ✎ | How your assistant answers, edits and reviews, shaped by who you are. |

**Roles.** Ways of working. Pick the ones that match what you do.

| Skill | What it does |
|---|---|
| [artist](library/roles/artist/SKILL.md) | Develop an idea you've started into directions, concepts and workshops. Opens options before picking one. |
| [researcher](library/roles/researcher/SKILL.md) | Look into something properly, with sources, and say how sure it is. |
| [writer](library/roles/writer/SKILL.md) ✎ | Sort your notes into an outline for a post, and mark edits so it still sounds like you. |
| [teacher](library/roles/teacher/SKILL.md) | Check your lesson or explanation from the learner's side. |
| [student](library/roles/student/SKILL.md) | Turn your study notes into questions and a revision plan, and get quizzed. You write the answers. |
| [designer](library/roles/designer/SKILL.md) | Check your design against your brief and audience, and mark gaps. You make the design. |
| [manager](library/roles/manager/SKILL.md) | Prepare a 1:1, decision or update from your notes, and list open loops. You write the message. |
| [analyst](library/roles/analyst/SKILL.md) | Read your data honestly: what it shows, what it doesn't, and what to check. |

**Tasks.** Jobs on your own text and thinking.

| Skill | What it does |
|---|---|
| [edit-text](library/edits/edit-text/SKILL.md) | Mark fixes to a piece of text: improve, proofread, simplify or tidy. |
| [explain](library/edits/explain/SKILL.md) | Explain a word or idea simply. |
| [summarise](library/edits/summarise/SKILL.md) | Find what matters in a long text, so you can write the summary. |
| [adapt](library/edits/adapt/SKILL.md) | Find what to change for another reader, tone or language, keeping your voice. |
| [feedback](library/edits/feedback/SKILL.md) | Review your own work against criteria you choose, with a reason for each rating. |
| [plan](library/edits/plan/SKILL.md) | Order your goal and notes into a plan you can commit to. |
| [decide](library/edits/decide/SKILL.md) | Lay out your options and trade-offs clearly, so you can decide. |

**Templates.** Give your own notes a fixed shape.

| Skill | What it does |
|---|---|
| [document-formats](library/documents/document-formats/SKILL.md) | Sort your notes under the headings of a brief, memo, recommendation, research summary or test case. |
| [meeting-notes](library/documents/meeting-notes/SKILL.md) | Sort your transcript or rough notes into clear notes, or tidy your own agenda. |
| [status-update](library/documents/status-update/SKILL.md) | Sort your notes on progress into the headings of a short update. |
| [agenda](library/documents/agenda/SKILL.md) | Sort your goals and topics into an agenda outline. |
| [reading-notes](library/documents/reading-notes/SKILL.md) | Organise your highlights and reactions into notes you can find again. |

**Notes.** Keep your notes and records in order. Obsidian is the example; most of these work in any tool.

| Skill | What it does |
|---|---|
| [notes-practice](library/notes/notes-practice/SKILL.md) | Good habits for keeping notes and records in any tool. |
| [vault-setup](library/notes/vault-setup/SKILL.md) ✎ | Organise your notes: layout, names and fields. Obsidian, or adapt it to a sheet. |
| [workspace-rules](library/notes/workspace-rules/SKILL.md) | Write down how your files, fields and folders are named, as rules you can read and change. |
| [data-and-views](library/notes/data-and-views/SKILL.md) | Keep your records as notes or rows, with tables and dashboards. Obsidian, or adapt it to a sheet. |
| [notes-maintenance](library/notes/notes-maintenance/SKILL.md) | Check and tidy your notes on a regular rhythm. Reports first, changes only what you approve. |
| [backup-and-sync](library/notes/backup-and-sync/SKILL.md) | Keep your notes safe: synced, backed up, and able to go back. |
| [move-notes](library/notes/move-notes/SKILL.md) | Move your own notes from one tool to another, one area at a time, without losing anything. |
| [plugins-and-themes](library/notes/plugins-and-themes/SKILL.md) ✎ | Choose and install Obsidian plugins and themes, and keep add-ons minimal anywhere. |

**Behind the scenes**

| Skill | What it does |
|---|---|
| [setup](library/meta/setup/SKILL.md) | Gets you set up, one question at a time. |
| [learn](library/meta/learn/SKILL.md) | Remembers what to do differently when you say "log that". |
| [improve-skill](library/meta/improve-skill/SKILL.md) | Folds what it learned back in. |
| [new-skill](library/meta/new-skill/SKILL.md) | Writes down something you keep asking for as a skill, using your own examples. |
| [tidy-docs](library/meta/tidy-docs/SKILL.md) | Trim and reorganise your written documentation so it's shorter and clearer, without losing anything that matters. |

## Where things live

| Folder | What is in it |
|---|---|
| `library/` | The skills, in `core/`, `roles/`, `documents/`, `edits/`, `meta/` and `notes/`. Each skill is a folder with a `SKILL.md`. |
| `docs/` | The written pages, as markdown, one file per page. |
| `plugin/`, `mcp/` | The installable plugin and the read-only connector, both generated from `library/`. See `mcp/README.md`. |
| `web/` | What builds and styles the website, with an editing guide in `web/README.md`. |
| `scripts/` | `preflight.sh`, which runs every check and test before you push, plus the scripts it calls. |
| `FUTURE.md`, `CHANGELOG.md`, `inbox.md` | The roadmap, the full change record, and loose ideas. |

Every page and skill has its raw markdown on the website at the same path: `docs/faq.md` is at `/docs/faq.md`, and a skill is at `/docs/skills/<name>.md`. Use whichever suits you, the web page or the file.

| You want to | On the web | In this repo |
|---|---|---|
| Use it | `/start/` | this file |
| Read the guide | `/docs/` | `docs/` |
| Copy or read a skill | `/docs/skills/<name>/` or `.md` | `library/` |
| Change the site | `/style/` and `/reference/` | `web/` and `web/README.md` |
| Point an assistant at it | `/start.md` and `/llms.txt` | `AGENTS.md` |

## Make it yours
Treat it as a starting point. `working-style` takes who you are and what you want from your profile. Roles are optional: keep the ones that fit, retire or rename the rest. If one is missing, describe how you'd want it to work and show an example of your own, and it writes that down as a role. Skills hold no personal details; your answers live in a private `profile.md` beside each skill, or in your chat project's instructions.

## Gets better with use
When an output misses, say "log that". The lesson goes into the skill's `learnings.md`, or into your chat instructions. After a few lessons, `improve-skill` folds them in. Requests that keep coming back become new skills, written from your own examples. The full loop is in [AGENTS.md](AGENTS.md).

## Licence
[CC BY 4.0](LICENSE). Use, adapt and share with credit; [how to credit](docs/terms.md#reusing-blocks). © 2026 TheDataAreClean.
