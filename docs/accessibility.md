---
title: Accessibility
description: How readable this site is, the contrast rules it keeps, and what is not checked yet.
order: 19
---
# Accessibility

This is where the site stands, so you can tell what to expect. It is checked by the build, and by a person looking at the pages. It has not yet been tested with a screen reader.

## What is checked on every build

- **Body and secondary text reach 7:1 contrast** against the page and against the grey surfaces, in both light and dark. The build stops if either falls under it.
- **Links, buttons and brick labels reach 4.5:1**, the WCAG AA level. Links use the brand pink, which is a little under 7:1.
- **No page is wider than a phone screen**, and no text is cut off at 1200, 375 or 320 pixels.
- **Every page works as plain text.** Add `.md` to a docs page address, or use the "Copy as plain text" button at the foot of the page.

## What is not checked yet

- **A screen reader pass.** A VoiceOver pass over Home, How to start, Skills and Examples is needed before 1.0.0.
- **An automatic accessibility scan** on every build. It is planned for the next minor release, see [future ideas](roadmap.md).
- **Keyboard order on every page.** The menu, search and theme button work from the keyboard. Other pages have not been walked through one by one.

## Tell me what doesn't work

If something is hard to read or use, open an issue on [GitHub](https://github.com/TheDataAreClean/blocks) and say which page and what you use to read it. I'll fix it in the next release.
