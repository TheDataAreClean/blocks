---
title: Changelog
description: What changed in each version of blocks.
order: 11
---
# Changelog

What is new in each version of *blocks*, newest first. This page lists changes you can see or use: new skills, new pages and new ways to start. Small fixes and behind-the-scenes work are left out. Versions use three numbers, like 0.2.0: the first for big changes, the second for new things, the third for fixes. While the first number is 0, *blocks* is still taking shape; 1.0.0 will be the first full release. You can follow along with the [feed](/changelog/rss.xml).

## 0.2.0 · 2026-11-29

*blocks* now connects to the tools you already use.

### Added

- A plugin for assistants that read the open Agent Skills format: add the library, install `blocks`, and every skill is available by name.
- A read-only connector for chat apps, at `https://mcp.blocks.thedataareclean.com/mcp`. It can list skills, return one in full and return the setup guide. No sign-in, and it never sees your files or profile.
- `blocks-skills.zip` and `skills.json`: every skill as one download, and a list with versions and review dates.
- A page on how to connect each of these: [Connect your tools](/docs/connect/).
- An "Or install it" section on How to start, with the plugin, connector and download.
- Privacy and terms pages, under Project in the sidebar, with a plain explanation of what the CC BY licence lets you do.
- Docs navigation: a breadcrumb on every page, related skills at the end of each skill, a "Skills by job" map, a folding sidebar grouped by topic, and a back-to-top button.

### Changed

- Release numbers now start from 0.1.0. What was called 2.0.0 is 0.2.0, and 1.0.0 is kept for the first full release.
- The Examples page shows what each example will and won't do, with a short list of requests it turns down. The website shows six examples; the docs list all of them.
- A clearer website footer, with the guide, project and legal links in three columns.
- Skills are strict by default: they mark fixes, gaps and questions, and you write the text. They never write a rewrite, summary or draft for you, even if you ask.
- Every skill now opens with a short "In short" list, so the key rules are easy to read and to paste into your own instructions.

### Fixed

- On phones, tapping a block no longer leaves white lines between the studs.
- The contents links on the Examples page now scroll to the right example.

## 0.1.0 · 2026-11-28

First public version.

### Added

- A guided setup that works in any AI chat app, from one link or a short text you can paste.
- Skills for notes, writing, research, editing, meetings and records, in groups: roles, tasks, templates, notes and behind the scenes.
- A working style that is always on. It organises, checks and asks first, and leaves the work to you.
- Lessons: say "log that" and it remembers, then "update my instructions" folds them in.
- A website with how to start, principles, examples and skills, and full documentation behind it.
- Plain-text copies of every page, and an `llms.txt` so any assistant can read the setup.
- This changelog, with its own feed.

### Changed

- The site follows your device's light or dark setting until you choose one.
