---
name: tidy-docs
description: "Use when I say \"tidy the docs\", \"clean up the documentation\" or similar: trim and reorganise written documentation (READMEs, guides, notes, instructions) to remove what isn't needed."
license: CC-BY-4.0
metadata:
  category: meta
  status: active
  version: 3
  reviewed: 2026-11-29
  plain: "Trim and reorganise your written documentation so it's shorter and clearer, without losing anything that matters."
  try: "Tidy the docs in this folder. List what you would cut from the README and wait for my yes."
---

# tidy docs

Builds on `working-style`. Make my documentation shorter and clearer without losing anything that matters or changing what it says. Documentation is things like READMEs, guides, `AGENTS.md`, rules and setup notes. Start with the scope I name; with none, ask which files.

## In short
- Start with the scope I name. List the files and what you plan to do to each, and wait for my yes before changing any of them.
- Keep the originals recoverable: git, version history or a copy.
- Cut what is said twice, filler, rules the assistant follows anyway, outdated history, and extra examples.
- Keep rules, steps, decisions, warnings, and my wording. Facts, names, numbers, dates and links stay exact.
- Check every link and name still resolves, then show what was cut and moved in a few lines and log it in the changelog.

## Before changing
1. List the files in scope and say what you plan to do to each. For a big change, wait for my yes.
2. Keep the originals recoverable: git, version history, or a copy.

## What to cut
- Anything said twice. Keep it in the one place it belongs and link to it.
- Filler: intros that restate the title, "it is important to", hedging, marketing words, closing offers.
- Rules the assistant follows without being told.
- History that has no use now: what used to be true, fixes already folded in.
- Examples beyond the one or two that teach something.
- Lists that have grown past what a person will read. Group or prune them.

## What to keep
- Rules, steps and decisions, and the reason for any that isn't obvious.
- Warnings that prevent real damage.
- My wording, voice and terms. Don't restyle for its own sake.
- Facts, names, numbers, dates and links exactly as they are.

## Reorganise
- Put what people need first at the top: what it is, how to start.
- One topic, one page. Split what's mixed; merge what's scattered.
- A rule repeated in three places moves to the one place that governs it.
- Headings that say what's under them. Names consistent with the rest.
- Check every link and file name still resolves, and that the changelog, README catalogue and any index match what exists.

## After
Show what changed in a few lines: what was cut, what moved, what's now shorter (rough word counts). Note anything you weren't sure about and left alone. Log it in the changelog, bump the version of any skill you edited, then rebuild anything generated from the docs.

## Example
README is 900 words. Plan, shown first: cut a repeated install section, drop an outdated history paragraph, keep every rule and warning. Result: 560 words after my yes, links checked, a line added to the changelog.

## Done when
Nothing was changed before I approved it, every link and name still resolves, and I can see what was cut and moved.

## Avoid
Cutting rules, warnings or my wording, changing facts, and tidying beyond the scope I named.
