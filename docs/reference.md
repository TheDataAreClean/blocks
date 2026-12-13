---
title: Reference
description: Every element a page on this site can use, and how to write it.
order: 14
---
# Reference

Every element the pages on this site can use, with how to write it. Pages are plain markdown files in `docs/`, turned into the site by `web/build.py`. How things look is on the [style](style.md) page.

This format is small on purpose. If something isn't here, it isn't supported, and the build will leave it as plain text.

## Frontmatter

Every page starts with three fields between `---` lines. `order` sets its place in the sidebar. Every page except How to start and the 404 page ends with the same pink bar: one line, "Set it up for your own work in ten minutes.", and a "Set me up" button.

```
---
title: Questions
description: Privacy, cost, which app, and what if it goes wrong.
order: 5
---
```

## Headings

`#` is the page title, and there is one per page. `##` makes a section, which is also a band on website pages. `###` and `####` make sub-sections. Sections get a link target and appear in "On this page".

```
# Page title
## Section
### Sub-section
#### Small heading, used sparingly
```

## Inline text

Bold with `**double asterisks**`, emphasis with `*single asterisks*`, and code with backticks. A single line break inside a paragraph is ignored, so write one paragraph per block.

**Bold**, *emphasis*, and `inline code`, in a sentence.

```
**Bold**, *emphasis*, and `inline code`, in a sentence.
```

## Lists

Use `-` for bullets and `1.` for steps. Indent by two spaces to nest. A list of full sentences ends each one with a full stop. A list of fragments doesn't. Don't mix the two in one list.

- A bullet
  - A nested bullet
- Another bullet

1. A first step
2. A second step

```
- A bullet
  - A nested bullet
- Another bullet

1. A first step
2. A second step
```

## Links

Link to another page by its file name, with `.md`. The build turns it into the right address and stops if the page doesn't exist. Link to a section with `#`.

```
[How to start](start.md)
[The skills](skills.md#roles)
[Obsidian](https://obsidian.md)
```

## Code blocks

Fence with three backticks. Blocks scroll sideways and do not wrap. Use them for anything the reader will copy, and for markup.

## Tables

Pipes and a separator row. Keep tables to short, genuinely tabular facts. If you need to merge cells, use a list.

| Say | It does |
|---|---|
| "log that" | Saves a lesson. |

```
| Say | It does |
|---|---|
| "log that" | Saves a lesson. |
```

## Buttons and prompts

These are placed by a token on a line of its own. Each one is made by the build, so it can't go out of date.

| Token | Gives |
|---|---|
| `{{cta}}` | The two buttons: How to start and Principles. |
| `{{prompt}}` | The setup message with a copy button. |
| `{{copyall}}` | The "can't open the link" fallback, with a button that copies the full setup text. |

## Try saying

The "Try saying" box on each skill page, and the phrase on its card, come from the skill's own file. Add two lines under `metadata` in its `SKILL.md`:

```
metadata:
  plain: "Shape your notes into blog posts and essays."
  try: "Here are my notes about Sunday mornings. Shape them into a post."
```

`plain` is the one-line description on the card, in plain words. `try` is the phrase to say. If `plain` is left out, the skill's `description` is used.

## Four parts and where to go

On website pages the build looks at two headings by name.

- A section called **Four parts** turns its list into four coloured blocks. Start each item with the title in bold.
- A section called **Where to go** turns its list of links into cards, and the first one is the main card. Write each item as a link, a colon and one sentence.

```
## Four parts

- **Working style.** Always on. How it answers.
- **Skills.** Short instructions for particular jobs.

## Where to go

- [How to start](start.md): about ten minutes.
- [Principles](principles.md): how it works.
```

## Details

A closed question that opens. Used for fallbacks, like the "can't open the link" box. It comes from `{{copyall}}` and the skills list, and isn't written in markdown.

## Tokens for the home page

`{{scene}}` draws the pile of bricks that drops in, and `{{wall}}` draws the four coloured bricks in the docs layout. Put each on its own line where it should appear. They only make sense on the home page.

## Which pages are website pages

Home, How to start, Principles, Examples, Skills, Style and Reference are shown as website pages, with a hero, sections and a footer, and again as docs pages under `/docs/`. Every other page is docs only. The list is `SITE_PAGES` in `web/build.py`, and the header and footer links are in `docs/_site.md`.

## Interactive pages

Two pages are built into something you can filter and copy from, using plain markdown.

**Skills.** Put `{{skills}}` in a section. On the website it becomes filter chips and a grid of skill cards, each with the skill's `plain` line, a phrase to try and a link to its guide. In the docs it is the plain list. `{{docs_cta}}` adds the link to the full documentation and shows only on website pages. Other pages link to the doc they need, like `[Other tools](other-tools.md)`.

**Examples.** Write each example as a `###` heading with a bullet list. The build turns it into a conversation card. Group them with `##` headings, and each group becomes a filter chip.

```
## Everyday

### Proofread

- **You bring:** a message or paragraph.
- **You say:** "Proofread this message to my landlord."
- **It does:** fixes typos and punctuation.
- **You do:** check names and dates.
- **Skill:** edit-text
```

Only `You say` is needed, and the others can be left out. `Skill` is the name of a skill; it adds a link to that skill's guide in the docs and isn't shown as text.

## Skill folders and site groups

Each folder in `library/` shows as one group on the Skills page and in the sidebar.

| Folder | Group on the site |
|---|---|
| `core` | Always on |
| `roles` | Roles |
| `edits` | Tasks |
| `documents` | Templates |
| `notes` | Notes |
| `meta` | Behind the scenes |

## Lists on website pages

On website pages the build looks at lists and treats them differently by section.

- A bullet list where every item starts with a bold title becomes tiles. A numbered list like that becomes numbered bricks.
- In a section called **What it does** the list gets check marks. In **What it won't do** it gets crosses. In **Where it falls short** it gets an orange edge.
