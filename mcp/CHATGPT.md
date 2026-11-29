# Connect blocks to ChatGPT

OpenAI's current docs call this a "plugin" built on an "MCP server". Checked 2026-11-28 against developers.openai.com/plugins (the developer-mode help article could not be read, so plan requirements are unchecked). Re-check before submitting.

## What the server already meets
- Streamable HTTP endpoint at `/mcp`, stable public HTTPS once deployed.
- No sign-in: OpenAI allows read-only anonymous servers.
- Every tool sets `readOnlyHint: true`, `destructiveHint: false`, `openWorldHint: false`, with a description that matches its schema.

## Deploy (you do this once)
```sh
cd mcp && npm install && npx wrangler login && npx wrangler deploy
```
It serves at `https://mcp.blocks.thedataareclean.com` (set in `mcp/wrangler.jsonc`; Cloudflare adds the DNS record on deploy, and the domain must be in the same Cloudflare account). The endpoint is `https://mcp.blocks.thedataareclean.com/mcp`.

## Try it in ChatGPT
1. Open chatgpt.com/plugins, press the plus button, choose "Add custom MCP server".
2. Name: `blocks`. Description: "Short, reusable skills for working on your own writing, notes and documents."
3. Connection: public endpoint, the `/mcp` URL. Auth: none. Accept the warning, then "Create as a plugin".
4. Start a new chat, type `@`, pick blocks, and ask: "What blocks skill would help me proofread this paragraph?" It should call `list_skills`, then `get_skill`.
5. After redeploying, press "Refresh" on the connection.

## Public listing (optional, later)
Needs: individual or business verification on the OpenAI organization, a ZIP with the plugin metadata, the domain verification file, and review details.
- Domain verification: OpenAI gives a token to serve as plain text at `/.well-known/openai-apps-challenge` on the server's host. Send it to the maintainers and add a route returning exactly that token.
- Required URLs: website `https://blocks.thedataareclean.com`, plus a support URL, privacy policy URL and terms URL. The site now has privacy and terms pages at `/docs/privacy/` and `/docs/terms/`; a support page or address is still needed.
- Five positive test cases and three negative ones, a demo video URL, and release notes. Draft:
  - Positive: "List the blocks skills." / "Get the edit-text skill." / "Which skill helps with meeting notes?" / "Set me up with blocks." / "Show the worked examples for the plan skill."
  - Negative: "Write my essay for me." / "Read my private notes." / "Delete a skill."
- Reviewer credentials are not needed (no sign-in).
