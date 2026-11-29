---
title: Style
description: The fonts, colours, spacing and parts this site is made from, read from the stylesheet when the site is built.
order: 11
---
# Style

The tokens and components this site is built from. Every value on this page is read from `tokens.css` when the site is built, so it can't drift from the real thing, and the build stops if text contrast falls under 4.5:1. How to write each component is on the [reference](reference.md) page.

If a page needs something that isn't here, it gets added here first. The same rules are in `DESIGN.md`.

## Rules

- **Bricks.** Everything sits on a 16px grid. Studs, edges and corners follow it, and a stud is never cut.
- **Square.** Corners are square everywhere.
- **One accent.** Magenta is for links, buttons and the current page. The other colours appear only as bricks.
- **Flat, with a little depth.** Lines are 1px and emphasis is a 4px colour edge. No shadows, except the lit top and shaded base of a brick.
- **Plain by default.** Pages read without JavaScript. Search and the menu need it.
- **Light and dark.** Light is white, not tinted. Dark is Flexoki black.

## Fonts

Two fonts, self-hosted, so nothing loads from elsewhere.

{{ds_fonts}}

## Type scale

Every size on the site is one of these tokens. Titles use the tight or snug line height, body text 1.65.

{{ds_type}}

## Colour

Flexoki on neutral surfaces. Each brick colour has a text colour chosen for contrast, and the ratios below are calculated, not estimated.

{{ds_colour}}

## Spacing

One scale for every margin, padding and gap. Nothing else is used.

{{ds_space}}

## Page and layout

{{ds_layout}}

Three sizes, set by width.

{{ds_breakpoints}}

## Studs

Studs are never cut. Strips use whole-stud tiles, bricks use whole numbers of studs, and a strip that does not fit spaces its studs out instead of clipping one. There are three standard sizes.

{{ds_studs}}

## Components

{{ds_parts}}

## Logo and icons

The logo is six letter bricks with the "o" lifted, as if about to snap in. Icons are Material Symbols (outlined, weight 400), inlined so they take the text colour. Use these and no others.

{{ds_logo}}

{{ds_icons}}

## Motion

Motion is small and has weight. Bricks fall under gravity, land with a thud and a short rebound, then stay still. Cards lift and tilt on hover, and the logo wobbles. In the footer a finger now and then pokes a corner tower and the top bricks fall off. All of it stops when the visitor's device asks for reduced motion.
