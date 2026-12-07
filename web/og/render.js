// Makes the share images (1200 x 630) in web/assets/og/ from web/og/template.html and each page's front matter.
// Run from the repository folder:  node web/og/render.js [name ...]   (no names: every image; names: only those)
//   --check   list images whose title, text or template changed since they were drawn (needs no browser); exit 1 if any
//   --stale   draw only those images
//   --init    record the current text as drawn, without drawing (once, when adopting this check)
// web/og/manifest.json holds a hash of what each image was drawn from, so a changed title or description can't leave an old picture behind.
// Needs Playwright (npm i playwright). Commit the PNGs; the site build only copies them.
const fs = require('fs'), path = require('path');
const crypto = require('crypto');
const root = path.resolve(__dirname, '..', '..');
const tpl = fs.readFileSync(path.join(__dirname, 'template.html'), 'utf8');
const fontFile = path.join(root, 'web', 'assets', 'fonts', 'geist-latin.woff2');
const fonts = `@font-face{font-family:Geist;font-weight:400 700;src:url(data:font/woff2;base64,${fs.readFileSync(fontFile).toString('base64')}) format('woff2')}`;
// A playful row of bricks along the bottom. Seeded by the page name: every page differs, and each stays the same on re-render.
const seeded = name => { let h = 1779033703; for (const c of name) h = Math.imul(h ^ c.charCodeAt(0), 3432918353); return () => { h = Math.imul(h ^ h >>> 16, 2246822507); h = Math.imul(h ^ h >>> 13, 3266489909); h ^= h >>> 16; return (h >>> 0) / 4294967296; }; };
const COLS = ['blue', 'red', 'yellow', 'green', 'cyan', 'purple', 'magenta'];
// Bricks are 40px units: a ground row, then two more layers that sit only on bricks below, then one brick tilted in the air.
// Nothing overlaps: each layer is laid out left to right, and the tilted brick floats clear above the studs.
function bricks(name) {
  const r = seeded(name), U = 40, H = 40, N = 30, STUD = 9, GAP = 30;
  const pick = (...avoid) => { let c; do c = COLS[Math.floor(r() * COLS.length)]; while (avoid.includes(c)); return c; };
  const heights = new Array(N).fill(0), under = new Array(N).fill('');
  let out = '';
  const put = (u, w, layer, c) => {
    out += `<div class="b" style="left:${u * U}px;bottom:${layer * H}px;width:${w * U}px;height:${H}px;--c:var(--${c})"></div>`;
    for (let i = u; i < u + w; i++) { heights[i] = layer + 1; under[i] = c; }
  };
  // ground row: widths from 1 to 5 units
  let u = 0, prev = '';
  while (u < N) { let w = 1 + Math.floor(r() * 5); if (N - u - w === 0 || N - u - w >= 1) w = Math.min(w, N - u); const c = pick(prev); prev = c; put(u, w, 0, c); u += w; }
  // layers 2 and 3: random bricks and random gaps, only where the layer below is complete under the whole brick
  for (const layer of [1, 2]) {
    u = 0; prev = '';
    while (u < N) {
      if (r() < (layer === 1 ? .65 : .5)) {
        const w = 1 + Math.floor(r() * 4);
        let ok = u + w <= N; for (let i = u; ok && i < u + w; i++) if (heights[i] !== layer) ok = false;
        if (ok) { const c = pick(prev, ...under.slice(u, u + w)); prev = c; put(u, w, layer, c); u += w + Math.floor(r() * 2); continue; }
      }
      u += 1 + Math.floor(r() * 2);
    }
  }
  // one brick tilted in the air, clear of the studs below and of the text above
  const w = 2 + Math.floor(r() * 2);
  const spots = []; for (let i = 1; i + w + 1 <= N; i++) if (Math.max(...heights.slice(i - 1, i + w + 1)) <= 2) spots.push(i);
  if (spots.length) {
    const i = spots[Math.floor(r() * spots.length)], h = Math.max(...heights.slice(i - 1, i + w + 1));
    const rot = (r() < .5 ? -1 : 1) * (6 + Math.floor(r() * 5));
    out += `<div class="b" style="left:${i * U}px;bottom:${h * H + STUD + GAP + Math.floor(r() * 16)}px;width:${w * U}px;height:${H}px;--c:var(--${pick()});transform:rotate(${rot}deg)"></div>`;
  }
  return out;
}
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
// name -> [big text, small text]. Pages not listed here use "default".
const pages = {
  default: ['Use AI to organise your work, not to do it', 'Small skills that keep AI in a supporting role.'],
};
for (const n of ['start', 'principles', 'examples', 'skills']) {
  const md = fs.readFileSync(path.join(root, 'docs', n + '.md'), 'utf8');
  const fm = md.split('---')[1];
  const get = k => ((fm.match(new RegExp('^' + k + ':\\s*(.*)$', 'm')) || [])[1] || '').replace(/^["']|["']$/g, '');
  pages[n] = [get('title'), get('description')];
}
pages.index = pages.default;
// Other docs pages and every skill get an image from their own front matter.
const fmget = (txt, k) => { const fm = txt.split('---')[1] || ''; const m = fm.match(new RegExp('^\\s*' + k + ':\\s*(.*)$', 'm')); return m ? m[1].replace(/^["']|["']$/g, '').replace(/\\"/g, '"') : ''; };
for (const f of fs.readdirSync(path.join(root, 'docs'))) {
  const n = f.replace(/\.md$/, '');
  if (!f.endsWith('.md') || f.startsWith('_') || pages[n] || n === 'index') continue;
  const t = fs.readFileSync(path.join(root, 'docs', f), 'utf8');
  pages[n] = [fmget(t, 'title') || n, fmget(t, 'description')];
}
const lib = path.join(root, 'library');
if (fs.existsSync(lib)) for (const cat of fs.readdirSync(lib)) {
  const cd = path.join(lib, cat); if (!fs.statSync(cd).isDirectory()) continue;
  for (const sk of fs.readdirSync(cd)) {
    const f = path.join(cd, sk, 'SKILL.md'); if (!fs.existsSync(f)) continue;
    const t = fs.readFileSync(f, 'utf8');
    if (/^\s*status:\s*retired/m.test(t)) continue; // retired skills get no image
    pages['skill-' + sk] = [sk.replace(/-/g, ' ').replace(/^./, c => c.toUpperCase()), fmget(t, 'plain')];
  }
}
// Ten more arrangements of the brick row, for pages and posts that don't have their own image yet.
// They carry the site line. To give one a title of its own, add an entry to `pages` with the same name.
for (let i = 1; i <= 10; i++) pages['variant-' + String(i).padStart(2, '0')] = [pages.default[0], pages.default[1]];
const manifestFile = path.join(__dirname, 'manifest.json');
const manifest = fs.existsSync(manifestFile) ? JSON.parse(fs.readFileSync(manifestFile, 'utf8')) : {};
const stamp = (name, [title, sub]) => crypto.createHash('sha1').update([title, sub, tpl].join('\n')).digest('hex').slice(0, 12);
const outDir = path.join(root, 'web', 'assets', 'og');
const flags = process.argv.slice(2).filter(a => a.startsWith('--'));
const staleNames = () => Object.entries(pages).filter(([n, v]) => manifest[n] !== stamp(n, v) || !fs.existsSync(path.join(outDir, n + '.png'))).map(([n]) => n);
const save = () => fs.writeFileSync(manifestFile, JSON.stringify(Object.fromEntries(Object.entries(manifest).sort()), null, 1) + '\n');
if (flags.includes('--check')) {
  const s = staleNames();
  if (s.length) { console.log('share images out of date: ' + s.join(', ') + '\nrun: node web/og/render.js --stale'); process.exit(1); }
  console.log('share images are up to date'); process.exit(0);
}
if (flags.includes('--init')) { for (const [n, v] of Object.entries(pages)) manifest[n] = stamp(n, v); save(); console.log('recorded', Object.keys(pages).length, 'images'); process.exit(0); }
if (flags.includes('--stale') && !staleNames().length) { console.log('share images are up to date'); process.exit(0); }
(async () => {
  const { chromium } = require('playwright');
  const out = path.join(root, 'web', 'assets', 'og');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const only = flags.includes('--stale') ? staleNames() : process.argv.slice(2).filter(a => !a.startsWith('--'));
  for (const [name, [title, sub]] of Object.entries(pages)) {
    if (only.length && !only.includes(name)) continue;
    const size = title.length > 28 ? 76 : 104;
    const subtop = title.length > 28 ? 190 + 76 * 1.05 * (title.length > 56 ? 3 : 2) + 24 : 190 + 104 * 1.05 + 24;
    const html = tpl.replace('{{fonts}}', fonts).replace('{{bricks}}', bricks(name)).replace('{{title}}', esc(title)).replace('{{sub}}', esc(sub)).replace('{{size}}', size).replace('{{subtop}}', Math.round(subtop));
    await p.setContent(html);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(out, name + '.png') });
    manifest[name] = stamp(name, [title, sub]);
    console.log('wrote', name + '.png');
  }
  await b.close();
  save();
})();
