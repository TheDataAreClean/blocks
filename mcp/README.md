# blocks MCP server

A read-only, stateless MCP server (Streamable HTTP, JSON responses, no dependencies) that serves the public skills in `library/`. It never serves `profile.md` or `learnings.md`.

Tools: `list_skills`, `get_skill`, `get_setup`. Endpoint: `/mcp` (POST). All tools carry `readOnlyHint: true`. No sign-in.

## Run and test locally
```sh
python3 scripts/build-packs.py   # refresh src/data.json from library/
cd mcp && npm install && npx wrangler dev
curl -s localhost:8787/mcp -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```
Or point MCP Inspector (`npx @modelcontextprotocol/inspector`) at `http://localhost:8787/mcp`.

## Test
```sh
node --test mcp/test.mjs        # the server: tools, bad input, notifications, CORS, no private files
python3 scripts/test-packs.py   # the packs and the docs navigation
```
Both run in CI on every push.

## Deploy
`npx wrangler deploy` publishes a separate Worker, `blocks-mcp`, at `mcp.blocks.thedataareclean.com`. It does not touch the site Worker.
Serving it from the site's own host (for example `blocks.thedataareclean.com/mcp`) means changing the root `wrangler.jsonc`, so that is a separate decision.

## Connect it
- Claude: Settings, Connectors, add a custom connector with the `/mcp` URL. Or install the plugin instead (see `plugin/blocks/README.md`).
- ChatGPT: add it as a custom MCP server in the plugin settings (developer mode where required), with the `/mcp` URL and no auth.
