# Contributing

This is a small toolkit, shared as is. Changes that keep it small, plain and honest are welcome.

## Where things live

| Folder | What is in it |
|---|---|
| `library/` | The skills: `core/`, `roles/`, `documents/`, `edits/`, `meta/`, `notes/`. Each is a folder with a `SKILL.md`. |
| `docs/` | The written pages, as markdown. One file per page. |
| `web/` | What builds and styles the site: `build.py`, `assets/`, `icons/`, and an editing guide in `web/README.md`. |
| `scripts/` | `check.sh`, which looks for anything private or tool-specific. |
| `site/` | The built site. Never edited and never committed. |

## Changing a skill

1. Edit its `SKILL.md`.
2. Bump `version` and set `reviewed` in its frontmatter.
3. Add a line to `CHANGELOG.md`.

Rules for skills (original work only, no app or model names, one named recommendation) are in `AGENTS.md`.

## Changing a page or the look

Page words are in `docs/`. Colours, type and spacing are tokens in `web/assets/tokens.css`. How to write each part is on the Reference page, and what each looks like is on the Style page. The full guide is `web/README.md`.

## Before you open a pull request

```
python3 web/build.py     # stops on broken links and low contrast
sh scripts/check.sh      # nothing private, no app names
```

Both also run on every push.
