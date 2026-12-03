---
name: plugins-and-themes
description: "Use when choosing, installing, configuring or copying Obsidian plugins and themes, with or without the app, or deciding which add-ons are worth having in another tool."
license: CC-BY-4.0
metadata:
  category: notes
  status: active
  level: 3
  version: 9
  reviewed: 2026-12-02
  plain: "Choose and install Obsidian plugins and themes, and keep add-ons minimal anywhere."
  try: "Which Obsidian plugins are worth installing for my notes?"
---

# plugins and themes

Builds on `working-style` and `notes-practice`. Recommend, don't install: list what you suggest and why, and ask before adding, removing or changing anything. If a `profile.md` sits next to this file, it lists my standard set and settings.

## In short
- Recommend, don't install. List what you suggest and why, and add, remove or change nothing without a yes that names the change.
- Prefer built-in features. Add a community plugin only for a real, repeated need, one per job, and check it is maintained and works on mobile.
- Keep keys out of anything shared: plugins that can hold API keys keep their `data.json` out of git.
- New plugins start with risky features off, until I choose them.
- In another tool the same judgement applies to its add-ons. Log every plugin or theme change in the changelog.

## Questions
Ask only what is missing: What job do you need done? Do you use mobile? Is anything private in these notes? Which tool are you in?

## Choosing
- Prefer core plugins (Bases, Properties, Templates, Page preview) over community ones.
- Add a community plugin only for a real, repeated need. Check downloads, last release and whether it works on mobile.
- One plugin per job. Remove plugins that duplicate a core feature (Dataview once Bases covers the queries).
- Keep area-specific plugins (dashboards, capture commands) only in the vault that uses them.

## Installing without the app
1. Get `main.js`, `manifest.json` and `styles.css` (if any) from the plugin's latest GitHub release: `https://github.com/<repo>/releases/latest/download/<file>`. The repo is listed in `obsidian-releases/community-plugins.json`.
2. Put them in `.obsidian/plugins/<id>/`, where `<id>` is the `id` in `manifest.json`.
3. Add `<id>` to `.obsidian/community-plugins.json` to enable it.
4. Restart Obsidian and trust the plugins when asked.

Themes go in `.obsidian/themes/<Name>/` (`theme.css`, `manifest.json`) and are chosen in `appearance.json` → `cssTheme`.

## Configuring and saving
- Each plugin's settings live in `.obsidian/plugins/<id>/data.json`. To give another vault the same setup, copy that file.
- Theme look lives in `appearance.json` (theme, fonts, accent) plus the theme plugin's `data.json` (Minimal Theme Settings) and Style Settings' `data.json`.
- New plugins start with risky features off: no lint-on-save rules, no auto-commit, no auto-rename of pasted files, until I choose them.
- Plugins that can hold API keys (QuickAdd AI, text generators) keep their `data.json` out of git.

## In another tool
The plugin and theme steps are specific to Obsidian. The judgement applies anywhere: use built-in features first, add an add-on only for a repeated need, one per job, check it is maintained and works on my phone, and keep keys out of anything shared. In a spreadsheet or notes app, the same questions apply to its add-ons or extensions. If the tool can't export its settings, write them down in a note.

## In git
Ignore `plugins/*/main.js`, `plugins/*/styles.css` and `workspace*.json`. Track `manifest.json` and `data.json`, so a fresh clone knows what to reinstall and how it was set.

Log every plugin or theme change in the changelog.

## Example
I want a calendar view of my daily notes.
- **Built in first:** the daily notes core feature and a Bases table by date.
- **If that isn't enough:** one maintained community plugin for calendars, checked for mobile support. Say why, and ask before installing.
- **Keys:** none involved, nothing to keep out of git.

## Done when
Each suggestion has a reason, nothing is installed without my yes, and every change is logged.

## Avoid
Installing for me, stacking plugins that do the same job, plugins with unclear upkeep, and leaving keys in anything shared.
