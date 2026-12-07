// The setup for the release review in web/presentation.md: builds the site, takes Home, How to start, Principles,
// Skills and Examples at 1200 and 375 px, and prints the countable rules (group sizes, balanced pairs, the closing bar).
// Whether each box makes sense to a newcomer is still a person's call: look at the images and record the answers in the PR.
// Usage: node scripts/screenshots.js [output folder]    (default /tmp/blocks-review; needs Playwright with a browser)
const fs = require("fs"), path = require("path"), http = require("http"), { execFileSync } = require("child_process");
const { chromium } = require("playwright");
const repo = path.join(__dirname, "..");
const out = path.resolve(process.argv[2] || "/tmp/blocks-review");
execFileSync("python3", [path.join(repo, "web", "build.py")], { cwd: repo, stdio: "ignore" });
fs.mkdirSync(out, { recursive: true });
const root = path.join(repo, "site");
const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".json": "application/json", ".png": "image/png" };
const server = http.createServer((q, r) => {
  let p = path.join(root, decodeURIComponent(q.url.split("?")[0]));
  if (p.endsWith("/") || (fs.existsSync(p) && fs.statSync(p).isDirectory())) p = path.join(p, "index.html");
  if (!p.startsWith(root) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { "Content-Type": types[path.extname(p)] || "application/octet-stream" }); fs.createReadStream(p).pipe(r);
});
const PAGES = { home: "", start: "start/", principles: "principles/", skills: "skills/", examples: "examples/" };
(async () => {
  const browser = await chromium.launch();
  await new Promise(ok => server.listen(0, ok));
  const base = "http://localhost:" + server.address().port;
  let notes = 0;
  const note = (page, msg) => { notes++; console.log(`  check ${page}: ${msg}`); };
  for (const [name, url] of Object.entries(PAGES)) {
    for (const width of [1200, 375]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 1 });
      await page.goto(base + "/" + url);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(500);
      await page.screenshot({ path: path.join(out, `${name}-${width}.png`), fullPage: true });
      if (width === 1200) {
        const r = await page.evaluate(() => {
          const lists = [...document.querySelectorAll("ul.facts, ol.steps, ul.yes, ul.no, ul.warn, .wall, .tiles")].map(e => ({ cls: e.className, n: e.classList.contains("wall") ? e.children.length : e.classList.contains("tiles") ? e.querySelectorAll(":scope > .tile").length : e.querySelectorAll(":scope > li").length, head: (e.previousElementSibling && e.previousElementSibling.textContent || "").slice(0, 40) }));
          return { lists, bar: !!document.querySelector(".cta-band, .cta"), h1: (document.querySelector("h1") || {}).textContent || "" };
        });
        const yes = r.lists.filter(l => l.cls.includes("yes")), no = r.lists.filter(l => l.cls.includes("no"));
        if (yes.length && no.length && yes.length === no.length) yes.forEach((y, i) => y.n !== no[i].n && note(name, `a does/won't pair is unbalanced (${y.n} vs ${no[i].n})`));
        const stepsTotal = r.lists.filter(l => l.cls.includes("steps")).reduce((s, l) => s + l.n, 0);  // a message box can split one numbered list in two
        r.lists = r.lists.filter(l => !l.cls.includes("steps")).concat(stepsTotal ? [{ cls: "steps", n: stepsTotal }] : []);
        r.lists.filter(l => /facts|steps|tiles/.test(l.cls)).forEach(l => { if (l.n === 1 || l.n > 6) note(name, `a group of ${l.n} (${l.cls}) - expected 2 to 6, never one alone`); });
        if (!r.bar && name !== "start") note(name, "no closing bar found");
      }
      await page.close();
    }
  }
  await browser.close(); server.close();
  console.log(`wrote ${Object.keys(PAGES).length * 2} screenshots to ${out}` + (notes ? `; ${notes} thing(s) to look at above` : "; the countable rules pass"));
})();
