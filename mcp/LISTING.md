# Getting into the app directories

Checked 2026-11-29 against the official pages named below. Neither states a review turnaround time. Re-check before submitting; both processes change.

## Claude plugin directory (Anthropic)
Source: claude.com/docs/plugins/submit and claude.com/docs/plugins/pre-submission-checklist.

Submit at claude.ai/directory/manage, choose "Submit new", then "Plugin bundle". It needs a plan and role that can submit, the GitHub account connected on claude.ai with push access to this repo, and the repo public before publishing.

1. Run `claude plugin validate .` (the plugin folder is `plugin/blocks`).
2. Source step: repository `TheDataAreClean/blocks`, plugin path `plugin/blocks`, default branch. Validate; fix any blocking finding.
3. Listing details come from `plugin.json` and the plugin README.
4. Data handling: it reads and stores no personal data, sends nothing anywhere, keeps nothing, and is not aimed at under-18s.
5. Compliance: confirm a contact email and tick all four acknowledgements.
6. Submit for review. A security scan runs; a person may hold it. Raise `version` in `plugin.json` for each release (the build does this from `CHANGELOG.md`).

Checked against the pre-submission checklist: `.claude-plugin/plugin.json` present; lowercase name; README over 40 words (generated); `license` set; description, author and version set; no hooks, MCP servers, scripts, symlinks or secrets; only text files. Unchecked: file-size limits for the largest `SKILL.md` and `examples.md` (the checklist holds text files over 256 KiB for review; ours are far smaller).

The marketplace in this repo works without any of this: `/plugin marketplace add TheDataAreClean/blocks`.

## ChatGPT directory (OpenAI)
Source: developers.openai.com/plugins/deploy/submission and /plugins/deploy/app-review. Portal: platform.openai.com/plugins. The submission page was only read through a summary, so confirm each item there.

Prerequisites:
- Individual or business verification on the OpenAI organization (enforced; unverified names are rejected).
- A project without EU data residency (projects with it cannot submit MCP plugins).
- A remote MCP server on a public domain, one per plugin, included in the first ZIP. Ours is `https://mcp.blocks.thedataareclean.com/mcp`, no sign-in.
- Four public HTTPS URLs from the same publisher: website, support, privacy policy and terms. The site has no privacy, terms or support page yet. They are short, because the server stores nothing and logs no personal data.
- The domain token served as plain text at `/.well-known/openai-apps-challenge` on the MCP host. OpenAI issues the token; the server needs a route that returns exactly that text.

Steps: create a draft under the verified identity, enter the server URL and press "Scan Tools", resolve any findings, fill in name, logo, description and the URLs, add five positive and three negative test cases (drafts are in `CHATGPT.md`) and a demo video, then "Submit for review". They email the result; publish from the portal after approval.

Tool annotations are shown as the server sends them. All three tools set `readOnlyHint: true`, `destructiveHint: false`, `openWorldHint: false`, which fits: they only read bundled text. Public submissions are rejected if the server sets headers, and the server sets none.

Common rejections: cannot connect, test cases that fail, undisclosed user data in responses (ours returns none), and annotations that do not match behaviour. Changing the server's address later needs a new plugin.

## Still needed from the owner
Support, privacy and terms pages and a support address; the ChatGPT domain token once OpenAI issues it; a logo; a demo video; and the verified OpenAI identity.
