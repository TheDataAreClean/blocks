// Fails when any built page is wider than a phone screen (horizontal scroll or content running off the right edge).
// Needs Playwright with a browser; skips (exit 0) when none is installed. CI installs it, so it always runs there.
// Usage: node scripts/check-mobile.js   (after python3 web/build.py)
const fs = require("fs"), path = require("path"), http = require("http");
let chromium;
try { ({ chromium } = require("playwright")); } catch (e) { console.log("skipped: playwright is not installed (CI runs this check)"); process.exit(0); }
const root = path.join(__dirname, "..", "site");
const pages = [];
(function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : f === "index.html" && pages.push(path.relative(root, p).replace(/index\.html$/, "")); } })(root);
const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".json": "application/json", ".png": "image/png", ".xml": "application/xml" };
const server = http.createServer((q, r) => {
  let p = path.join(root, decodeURIComponent(q.url.split("?")[0]));
  if (p.endsWith("/") || (fs.existsSync(p) && fs.statSync(p).isDirectory())) p = path.join(p, "index.html");
  if (!p.startsWith(root) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { "Content-Type": types[path.extname(p)] || "application/octet-stream" }); fs.createReadStream(p).pipe(r);
});
(async () => {
  let browser;
  try { browser = await chromium.launch(); } catch (e) { console.log("skipped: no browser for playwright (" + String(e.message).split("\n")[0] + ")"); process.exit(0); }
  await new Promise(ok => server.listen(0, ok));
  const base = "http://localhost:" + server.address().port;
  let bad = 0;
  for (const width of [375, 320]) {
    const page = await browser.newPage({ viewport: { width, height: 800 } });
    for (const u of pages) {
      await page.goto(base + "/" + u);
      const r = await page.evaluate(() => {
        const W = document.documentElement.clientWidth, out = [];
        document.querySelectorAll("body *").forEach(e => {
          const b = e.getBoundingClientRect();
          // content in its own scroller (code blocks, tables, nav, sidebars) may be wider; everything else must fit
          if (b.width && b.right > W + 1 && !e.closest("pre,.table,.webnav,.side,.toc,.results,svg,[class*=yard]")) out.push(e.tagName.toLowerCase() + (e.className && typeof e.className === "string" ? "." + e.className.split(" ")[0] : ""));
        });
        return { wide: document.documentElement.scrollWidth > W, out: out.slice(0, 3) };
      });
      if (r.wide || r.out.length) { bad++; console.log(`FAIL ${width}px /${u}: ${r.wide ? "scrolls sideways; " : ""}${r.out.join(", ")}`); }
    }
    await page.close();
  }
  await browser.close(); server.close();
  if (bad) { console.log(`${bad} page/width combinations overflow. Long words or code need to wrap (overflow-wrap) or sit in a scroller.`); process.exit(1); }
  console.log(`ok: ${pages.length} pages fit at 375px and 320px`);
})();
