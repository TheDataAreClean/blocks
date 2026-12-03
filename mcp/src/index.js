// Read-only MCP server for blocks. Stateless Streamable HTTP (JSON responses), no dependencies.
// Tools: list_skills, get_skill, get_setup. It serves only the public library: no profile.md, no learnings.md.
import data from "./data.json" with { type: "json" };

const PROTOCOL_VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const ANNOTATIONS = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const byName = Object.fromEntries(data.skills.map((s) => [s.name, s]));
const names = data.skills.map((s) => s.name);

const TOOLS = [
  {
    name: "list_skills",
    title: "List skills",
    description: "List the skills in the blocks library: name, category, one-line description and a phrase to try. Optionally filter by category or a search word. Start here to find the right skill for a task.",
    inputSchema: {
      type: "object",
      properties: {
        category: { type: "string", enum: [...new Set(data.skills.map((s) => s.category))], description: "Only skills in this category." },
        query: { type: "string", description: "Only skills whose name or description contains this word." },
      },
      additionalProperties: false,
    },
    annotations: ANNOTATIONS,
  },
  {
    name: "get_skill",
    title: "Get a skill",
    description: "Return the full instructions of one skill by name. Read it, then follow it for the task. `working-style` applies to every task. Set include_examples for worked examples and include_profile_prompts for the questions the skill asks the person.",
    inputSchema: {
      type: "object",
      properties: {
        name: { type: "string", enum: names, description: "Skill name, for example edit-text." },
        include_examples: { type: "boolean", description: "Also return the worked examples. Default false." },
        include_profile_prompts: { type: "boolean", description: "Also return the questions this skill asks the person. Default false." },
      },
      required: ["name"],
      additionalProperties: false,
    },
    annotations: ANNOTATIONS,
  },
  {
    name: "get_setup",
    title: "Get the setup guide",
    description: "Return the guided setup (one question at a time) and the always-on `working-style` skill, for someone new to blocks. Follow the setup to build their personal instructions.",
    inputSchema: { type: "object", properties: {}, additionalProperties: false },
    annotations: ANNOTATIONS,
  },
];

const strip = (t) => t.replace(/^---\n[\s\S]*?\n---\n/, "").trim();
const text = (t) => ({ content: [{ type: "text", text: t }] });
const fail = (t) => ({ ...text(t), isError: true });

function callTool(name, rawArgs) {
  const args = rawArgs && typeof rawArgs === "object" && !Array.isArray(rawArgs) ? rawArgs : {};
  if (name === "list_skills") {
    const q = (typeof args.query === "string" ? args.query : "").toLowerCase();
    const rows = data.skills.filter((s) => (!args.category || s.category === args.category) && (!q || (s.name + " " + s.description + " " + s.plain).toLowerCase().includes(q)));
    const out = rows.map((s) => ({ name: s.name, category: s.category, description: s.description, plain: s.plain, try: s.tryit, version: s.version }));
    return { content: [{ type: "text", text: JSON.stringify(out, null, 2) }], structuredContent: { skills: out } };
  }
  if (name === "get_skill") {
    const s = typeof args.name === "string" && Object.hasOwn(byName, args.name) ? byName[args.name] : undefined;
    if (!s) return fail(`Unknown skill "${args.name}". Call list_skills for the names.`);
    let out = `# ${s.name} (v${s.version})\n\n${strip(s.files["SKILL.md"])}`;
    if (args.include_examples && s.files["examples.md"]) out += `\n\n---\n\n## Worked examples\n\n${s.files["examples.md"].trim()}`;
    if (args.include_profile_prompts && s.files["profile.example.md"]) out += `\n\n---\n\n## Questions this skill asks\n\n${s.files["profile.example.md"].trim()}`;
    for (const [rel, body] of Object.entries(s.files)) if (rel.startsWith("templates/")) out += `\n\n---\n\n## Template: ${rel}\n\n${body.trim()}`;
    return text(out + `\n\nPage: ${data.site}/docs/skills/${s.name}.html`);
  }
  if (name === "get_setup") {
    const setup = byName["setup"], ws = byName["working-style"];
    const parts = Object.entries(setup.files).filter(([rel]) => rel.startsWith("templates/")).map(([, body]) => body.trim());
    return text(`${[strip(setup.files["SKILL.md"]), ...parts].join("\n\n---\n\n")}\n\n---\n\n# working-style (always on)\n\n${strip(ws.files["SKILL.md"])}\n\nThe person's profile is theirs and is never in this server: ask for it, or save it in their own instructions.`);
  }
  return null;
}

function rpc(msg) {
  const id = msg.id;
  if (id === undefined) return null; // a notification: no reply, whatever the method
  const ok = (result) => ({ jsonrpc: "2.0", id, result });
  const err = (code, message) => ({ jsonrpc: "2.0", id, error: { code, message } });
  switch (msg.method) {
    case "initialize": {
      const asked = msg.params?.protocolVersion;
      return ok({
        protocolVersion: PROTOCOL_VERSIONS.includes(asked) ? asked : PROTOCOL_VERSIONS[0],
        capabilities: { tools: { listChanged: false } },
        serverInfo: { name: "blocks", title: "blocks skills", version: data.version, websiteUrl: data.site },
        instructions: "Read-only library of short skills. Call list_skills to find one, get_skill to read it, get_setup for first-time setup. Follow `working-style` on every task.",
      });
    }
    case "ping": return ok({});
    case "tools/list": return ok({ tools: TOOLS });
    case "tools/call": {
      const r = callTool(msg.params?.name, msg.params?.arguments);
      return r ? ok(r) : err(-32602, `Unknown tool: ${msg.params?.name}`);
    }
    default: return err(-32601, `Method not found: ${msg.method}`);
  }
}

const CORS = {
  "access-control-allow-origin": "*",
  "access-control-allow-methods": "POST, OPTIONS",
  "access-control-allow-headers": "content-type, accept, mcp-protocol-version, mcp-session-id, authorization",
  "access-control-expose-headers": "mcp-session-id",
};
const json = (body, status = 200, extra = {}) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...CORS, ...extra } });

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (url.pathname === "/mcp") {
      if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405, headers: { allow: "POST, OPTIONS", ...CORS } });
      let msg;
      try { msg = await request.json(); } catch { return json({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }, 400); }
      const batch = Array.isArray(msg);
      const replies = (batch ? msg : [msg]).map((m) => (m && typeof m === "object" && m.method ? rpc(m) : null)).filter(Boolean);
      if (!replies.length) return new Response(null, { status: 202, headers: CORS });
      return json(batch ? replies : replies[0]);
    }
    if (url.pathname === "/") return new Response(`blocks MCP server (read-only). Endpoint: ${url.origin}/mcp\nTools: ${TOOLS.map((t) => t.name).join(", ")}\nSite: ${data.site}\n`, { headers: { "content-type": "text/plain; charset=utf-8", ...CORS } });
    return new Response("Not found", { status: 404 });
  },
};
