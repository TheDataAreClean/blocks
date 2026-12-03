// Tests for the read-only MCP server. Run: node --test mcp/test.mjs   (Node 20.10 or newer, no dependencies)
import test from "node:test";
import assert from "node:assert/strict";
import worker from "./src/index.js";
import data from "./src/data.json" with { type: "json" };

const URL_ = "https://mcp.test/mcp";
const post = (body, extra = {}) =>
  worker.fetch(new Request(URL_, { method: "POST", headers: { "content-type": "application/json", ...extra }, body: typeof body === "string" ? body : JSON.stringify(body) }));
const rpc = async (method, params, id = 1) => (await post({ jsonrpc: "2.0", id, method, params })).json();
const call = async (name, args) => (await rpc("tools/call", { name, arguments: args })).result;
const text = (r) => r.content[0].text;

test("initialize negotiates a supported protocol version", async () => {
  const r = await rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "1" } });
  assert.equal(r.result.protocolVersion, "2025-06-18");
  assert.equal(r.result.serverInfo.name, "blocks");
  assert.ok(r.result.capabilities.tools);
});

test("initialize falls back to the newest version for an unknown one", async () => {
  const r = await rpc("initialize", { protocolVersion: "1999-01-01" });
  assert.equal(r.result.protocolVersion, "2025-11-25");
});

test("ping answers with an empty result", async () => {
  assert.deepEqual((await rpc("ping")).result, {});
});

test("tools/list exposes exactly the three read-only tools", async () => {
  const { tools } = (await rpc("tools/list")).result;
  assert.deepEqual(tools.map((t) => t.name), ["list_skills", "get_skill", "get_setup"]);
  for (const t of tools) {
    assert.equal(t.annotations.readOnlyHint, true, t.name);
    assert.equal(t.annotations.destructiveHint, false, t.name);
    assert.equal(t.annotations.openWorldHint, false, t.name);
    assert.ok(t.description.length > 20, t.name);
    assert.equal(t.inputSchema.type, "object", t.name);
  }
});

test("list_skills returns every skill with the fields an assistant needs", async () => {
  const r = await call("list_skills", {});
  assert.equal(r.structuredContent.skills.length, data.skills.length);
  for (const s of r.structuredContent.skills) {
    assert.ok(s.name && s.category && s.description, s.name);
    assert.ok(Number.isInteger(s.version), s.name);
  }
  assert.deepEqual(JSON.parse(text(r)), r.structuredContent.skills);
});

test("list_skills filters by category and by search word", async () => {
  const edits = (await call("list_skills", { category: "edits" })).structuredContent.skills;
  assert.ok(edits.length > 0 && edits.every((s) => s.category === "edits"));
  const found = (await call("list_skills", { query: "PROOFREAD" })).structuredContent.skills;
  assert.ok(found.some((s) => s.name === "edit-text"), "search is case-insensitive");
  assert.equal((await call("list_skills", { query: "zzzz-no-such-word" })).structuredContent.skills.length, 0);
  assert.equal((await call("list_skills", { category: "nope" })).structuredContent.skills.length, 0);
});

test("list_skills ignores arguments of the wrong type", async () => {
  assert.equal((await call("list_skills", { query: 5 })).structuredContent.skills.length, data.skills.length);
  assert.equal((await call("list_skills", null)).structuredContent.skills.length, data.skills.length);
  assert.equal((await call("list_skills", [1, 2])).structuredContent.skills.length, data.skills.length);
});

test("get_skill returns the instructions of every skill", async () => {
  for (const s of data.skills) {
    const r = await call("get_skill", { name: s.name });
    assert.ok(!r.isError, s.name);
    assert.ok(text(r).startsWith(`# ${s.name} (v${s.version})`), s.name);
    assert.ok(!text(r).startsWith("---"), "frontmatter is stripped");
    assert.ok(text(r).includes(`/docs/skills/${s.name}.html`), s.name);
  }
});

test("get_skill adds examples and profile questions only when asked", async () => {
  const plain = text(await call("get_skill", { name: "edit-text" }));
  const withEx = text(await call("get_skill", { name: "edit-text", include_examples: true }));
  assert.ok(!plain.includes("## Worked examples"));
  assert.ok(withEx.includes("## Worked examples"));
  const withQ = text(await call("get_skill", { name: "working-style", include_profile_prompts: true }));
  assert.ok(withQ.includes("## Questions this skill asks"));
  assert.ok(!text(await call("get_skill", { name: "working-style" })).includes("## Questions this skill asks"));
});

test("get_skill includes templates for the skills that have them", async () => {
  const withTemplates = data.skills.filter((s) => Object.keys(s.files).some((f) => f.startsWith("templates/")));
  assert.ok(withTemplates.length > 0);
  for (const s of withTemplates) assert.ok(text(await call("get_skill", { name: s.name })).includes("## Template:"), s.name);
});

test("get_skill reports unknown or malformed names as tool errors", async () => {
  for (const args of [{ name: "nope" }, { name: "__proto__" }, { name: "constructor" }, { name: 5 }, {}, null]) {
    const r = await call("get_skill", args);
    assert.equal(r.isError, true, JSON.stringify(args));
  }
});

test("get_setup returns the setup guide and working-style", async () => {
  const r = await call("get_setup", {});
  assert.ok(!r.isError);
  assert.ok(text(r).includes("# setup") && text(r).includes("# working-style"));
  assert.ok(text(r).includes("update my instructions") && text(r).includes("Role bundles"), "chat-mode recipe and bundles travel with setup");
  assert.ok(text(r).includes("never in this server"));
});

test("unknown tools and methods return JSON-RPC errors", async () => {
  assert.equal((await rpc("tools/call", { name: "delete_skill", arguments: {} })).error.code, -32602);
  assert.equal((await rpc("resources/list")).error.code, -32601);
});

test("notifications get no reply, whatever the method", async () => {
  for (const method of ["notifications/initialized", "tools/list", "ping"]) {
    const r = await post({ jsonrpc: "2.0", method });
    assert.equal(r.status, 202, method);
    assert.equal(await r.text(), "");
  }
});

test("a batch is answered in one array and skips notifications", async () => {
  const r = await post([{ jsonrpc: "2.0", id: 1, method: "ping" }, { jsonrpc: "2.0", method: "notifications/initialized" }, { jsonrpc: "2.0", id: 2, method: "tools/list" }]);
  const body = await r.json();
  assert.deepEqual(body.map((m) => m.id), [1, 2]);
});

test("bad bodies are rejected without crashing", async () => {
  assert.equal((await post("nope")).status, 400);
  for (const body of ["null", "5", '"x"', "{}", "[]", "[null]"]) {
    const r = await post(body);
    assert.ok([202, 200].includes(r.status), body);
  }
});

test("the endpoint is POST only, with CORS for browsers", async () => {
  const get = await worker.fetch(new Request(URL_));
  assert.equal(get.status, 405);
  assert.match(get.headers.get("allow"), /POST/);
  const opt = await worker.fetch(new Request(URL_, { method: "OPTIONS" }));
  assert.equal(opt.status, 204);
  assert.equal(opt.headers.get("access-control-allow-origin"), "*");
  assert.equal((await post({ jsonrpc: "2.0", id: 1, method: "ping" })).headers.get("access-control-allow-origin"), "*");
});

test("the root page names the endpoint and other paths are 404", async () => {
  const root = await worker.fetch(new Request("https://mcp.test/"));
  assert.equal(root.status, 200);
  assert.match(await root.text(), /https:\/\/mcp\.test\/mcp/);
  assert.equal((await worker.fetch(new Request("https://mcp.test/admin"))).status, 404);
  assert.equal((await worker.fetch(new Request("https://mcp.test/mcp/extra", { method: "POST", body: "{}" }))).status, 404);
});

test("nothing private can be served: no profile or learnings files in the data", () => {
  for (const s of data.skills) {
    for (const f of Object.keys(s.files)) assert.ok(!/(^|\/)(profile|learnings)\.md$/.test(f), `${s.name}/${f}`);
  }
});
