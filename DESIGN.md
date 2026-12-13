# DESIGN.md

The rulebook for the site and every word in this repo. If something isn't here, it isn't used; add it here first.

## Positioning
- **Name:** blocks, at blocks.thedataareclean.com. The repo is still `skills`; each block is a skill, and you build your own set from them.
- **Writing the name:** in running text of the docs, write the brand in italics and lowercase, *blocks*. Leave it plain in headings, titles, code, links and addresses, and where it is an ordinary noun (a block is a skill).
- **What it is:** a small toolkit for working with AI. The instructions I use, shared in case they help others.
- **For:** non-technical people who want an assistant that's easier to talk to, and technical people who want a simple system to build on.
- **Stance:** honest and modest. It's a tool set I find useful, not a solution to anyone's problems. You keep doing the thinking.
- **Original work:** every skill starts from something the person made. Copy says "refine", "organise", "shape your notes into", never "write me" or "make something new".
- **Tool-agnostic:** Obsidian is recommended and where it runs best. Say plainly that the same system works in a spreadsheet or any notes app with some adapting, and don't promise more than that.

## Voice
- First person from the maintainer ("I use", "I keep mine"), "you" for the reader. Skills speak as the user ("I", "my").
- Honest and earnest. Say what it does and what it doesn't. No promises about results.
- Plain, warm, short sentences. Explain a term the first time it appears.
- No marketing: no taglines, slogans, "unlock", "supercharge", "seamless", "makes you better", "game-changer". No em dashes.
- **Tool rule:** never name an AI app or model. Say "your AI assistant" or "any AI chat app". The one named recommendation is Obsidian.

## Visual
Quiet, sharp, legible, and simple enough not to intimidate. It reads like online documentation. Colours, type and layout live in `web/assets/` (`tokens.css`, `site.css`, `skin.css`, `site.js`); `web/build.py` holds no styling. The build bundles them into one hashed stylesheet per layout and one hashed script (`docs.<hash>.css`, `web.<hash>.css`, `js.<hash>.js`), cached for a year; edit the sources, never the bundles.

| Element | Rule |
|---|---|
| Corners | 0 radius everywhere. |
| Lines | 1px `--ui3` borders for structure, `--ui` for quiet dividers. No shadows. |
| Colour | [Flexoki](https://stephango.com/flexoki) accents on neutral surfaces. Light: white #FFFFFF, surfaces #F5F5F4, lines #CFCFCC, text #100F0F, secondary text #53524D. Dark (Flexoki): #100F0F, #1C1B1A, #403E3C, #CECDC3, #A8A6A0. Accent is Flexoki magenta (#A02F6F light, #CE5D97 dark) for links, buttons and the current page. The other Flexoki colours are the bricks: core red, roles blue, documents yellow, edits green, meta purple, notes cyan. No yellow-tinted paper. |
| Contrast | Body and secondary text reach 7:1 on both backgrounds and both surfaces (checked at build). Links, buttons and accents pass AA, 4.5:1. blocks keeps its own brand and shares only the 7:1 floor with the atoms design system; the palette differs from atoms on purpose. | Buttons use paper text on the accent in light mode, ink text in dark. |
| Skin | Playful bricks. Everything is a brick on a 16px grid: studs 10x5 on a 16px pitch, a lit top edge and a shaded base for a little depth. Skill cards are solid colour bricks with studs; the home page has a pile of bricks that drop in, one leaning, one standing, one about to snap on. Motion: bricks drop in, cards lift and tilt on hover, the logo wobbles, all off when the visitor prefers reduced motion. Type, spacing and width are tokens in `tokens.css` (`--fs-*`, `--lh-*`, `--s*`, `--w-*`); no other sizes are used. Studs are never cut: strips tile whole studs, bricks use whole numbers of studs, and standard stud sizes are 10 on 16, 12 on 20 and 20 on 32. Shared interactive parts (chips, skill and example cards, tiles, steps) live in `parts.css`. Icons are Material Symbols (outlined, 400), inlined from `site-src/icons/` by `icon()` in `web/build.py`; no icon fonts, no text symbols. Lives in `skin.css`; the logo is six letter bricks drawn as inline SVG in `web/build.py`, with the "o" lifted and tilted as if about to snap in, and a blue brick favicon. |
| Spacing | One scale for every margin, padding and gap: 4, 8, 12, 16, 24, 32, 48, 64px (`--s1` to `--s8` in `tokens.css`). Nothing else. |
| Type | Geist for text, Geist Mono for prompts and code, self-hosted in `web/assets/fonts/` (SIL Open Font License, `ofl.txt`). Body 17px, line height 1.65, up to 68 characters a line. Weights 400, 600, 700. |
| Layout | Top bar (menu, brand, search, theme), left sidebar (Guide, then skills by group), content, "On this page" contents on wide screens. On a phone the sidebar is a full-screen menu. Previous and next links at the foot of each page. |
| Components | Button, card, try-saying box, prompt with copy, details, table, pager, search, and on the Examples page: the **will / won't rows** (two lines under each prompt: "It will" with a green tick and a grey edge, "It won't" with a red cross and a red edge; quiet small-caps labels, never colour alone), the **turn-down box** (a bordered list of requests it refuses), and the **More examples card**. Add a new one here before using it. |
| Motion | Only in the skin (above) and the menu sliding in. |
| Accessibility | Skip link, visible focus outline in the accent, tap targets at least 44px, theme follows the system until toggled, pages read without JavaScript (search and the menu need it). |

## Pages
Two layouts. The first four pages are website pages: a header with the logo and links, a full-width hero, then bands of content with tiles, and a footer (`web.css`). Everything else is the docs layout. The first four also exist as docs pages under `/docs/`, and every other page, skill and raw `.md` lives under `/docs/` too. Which pages are website pages is `SITE_PAGES` in `web/build.py`.

Home, How to start (for the person, with a short section for their assistant), Principles, Examples, Skills, Other tools, Questions, Style and Reference (this file, shown), then one page per skill. Each page also exists as plain `.md`; `/start.md` is the assistant version with the whole library.
