# Presentation rules for the website

How the main pages look and read, so a new person understands each box at a glance. Read this before changing the words, order or layout of the Home, How to start, Principles, Skills and Examples pages. Review those pages against it whenever a feature adds to them, and before every release.

**Reorganise, don't redesign.** The look is decided: the brick cards, the house of four parts, the numbered "Where to go" cards, the tick and cross lists, the pink bar. Fix a page by changing what goes in the pattern, how many items it holds, or their order. Do not invent a new style. A new pattern needs an entry on the Design system page first.

## The rules

1. **Pairs are balanced.** Does and won't, good for and not for: the same number of items, one short sentence each.
2. **Groups fill the grid.** 3, 6 (3 x 2) or 4 (2 x 2) cards. An odd group of five is a pyramid: two bricks on top, three below. Five warning cards: two wide on top, three below. Never one card alone on a row. At most six in a group.
3. **Colour means something.** Green is what it does or is for. Red is what it won't do or isn't for. Do not use them to decorate something neutral when a pair of green and red is on the same page.
4. **One pattern per job.** Coloured brick: a statement. Outlined card: a link. Tick and cross list: does and won't. Warning card: where it falls short. Do not mix them.
5. **Short and plain.** A verb-first or plain-noun title and at most two short lines. Say what the thing is or does, with an example where it helps. No empty marketing words ("powerful", "seamless", "unlock"). A new person with no context must understand every box.
6. **Nothing clipped.** No text cut off or running past its box at 1200, 375 or 320 px.
7. **Order is reading order.** Number a list only when there is a real sequence.
8. **Each page answers first.** What it is and what to do next are in the first screen, and the pink bar closes the page.

## Examples

Each example has three lines. **You say:** one short sentence a person would really type, under about 12 words, with no rules inside it (the skill supplies them). **It does:** one or two short sentences about what happens to their material. **It won't:** the one thing the request tempts someone to expect, so it answers the "You say" line directly instead of repeating a rule.

## Review for every release and every new feature

Run `node scripts/screenshots.js` (it builds the site, saves the ten screenshots to `/tmp/blocks-review` and prints the countable rules: group sizes, balanced pairs, the closing bar). Look at the images, then answer for each section: what is this box for, does it follow rules 1 to 8, does a person who has never seen *blocks* understand it? Record the answers in the pull request.

## Main pages, last reviewed

| Page | Reviewed | Notes |
|---|---|---|
| Home | 0.6.0 | Rechecked after the contrast change; nothing clipped at 1200 or 375px. Three bricks under What it's for; Where to go is a 2 + 3 grid. The "Style" part is now "Working style", matching the wall bricks and the skill name. |
| Principles | 0.6.0 | Does and won't five each; The rule is three bricks; How it's built is a 2 + 3 pyramid. No change needed. |
| How to start | 0.6.0 | Three steps, each with what you should see; step 1 is now a brick like the others. The install bricks had trailing commas in their titles (fixed). Fine at 1200 and 375px. Watch step 3 in tester sessions. |
| Skills | 0.6.0 | Role table above the list; fine at 1200 and 375px. |
| Examples | 0.6.0 | 16 examples on the three-line rule. The blank strip under "Try these" was closed: the list now shares the heading's band. |
