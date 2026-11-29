// Pixel-parity check for the four Bench-skin apps (SHARED_BENCH_LLD.md section 6).
//
//   node apps/math/scripts/bench-parity.mjs capture <label> [--from-docs]
//   node apps/math/scripts/bench-parity.mjs compare <labelA> <labelB>
//
// Shots go to <os tmp>/bench-parity/<label>/<app>/<shot>-<width>-<lang>-<theme>.png
// (override the root with BENCH_PARITY_DIR). Screenshots are never committed.
// playwright resolves from apps/math/node_modules; Chromium comes from BENCH_CHROMIUM
// or /opt/pw-browsers/chromium.
import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, extname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, '../../..');
const OUT_ROOT = process.env.BENCH_PARITY_DIR ?? join(tmpdir(), 'bench-parity');
const EXECUTABLE = process.env.BENCH_CHROMIUM ?? '/opt/pw-browsers/chromium';

const APPS = (process.env.BENCH_APPS ?? 'math,physics,chemistry,codegraph').split(',');
const FIRST_LESSON = {
  math: 'rate-of-change',
  physics: 'position-vs-time',
  chemistry: 'ionic-bond',
  codegraph: 'agent-sees-what-it-opens', // lowest `order` in apps/codegraph/src/content/lessons
};
const WIDTHS = [
  { w: 390, h: 844 },
  { w: 1440, h: 900 },
];
const LANGS = ['he', 'en'];
const THEMES = ['light', 'dark'];
const SHOTS = ['home', 'home-seeded', 'lesson', 'lesson-checked', 'feedback-open'];
const FEEDBACK_LABEL = Object.fromEntries(APPS.map((app) => [app, Object.fromEntries(LANGS.map((l) => [l,
  JSON.parse(readFileSync(join(ROOT, 'apps', app, 'src/i18n/locales', `${l}.json`), 'utf8')).feedback.open]))]));
const GLASS_VARS = ['--g-pane', '--g-bench', '--g-bar', '--g-well', '--g-chip', '--g-blur'];

const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.webmanifest': 'application/manifest+json',
  '.ico': 'image/x-icon', '.txt': 'text/plain', '.yaml': 'text/yaml',
};

// ---------------------------------------------------------------- server

/** mounts: [{ prefix: '/academy/subjects/math/', dir }] */
function serve(mounts) {
  const server = createServer((req, res) => {
    const url = new URL(req.url, 'http://x');
    const path = decodeURIComponent(url.pathname);
    for (const m of mounts) {
      if (!path.startsWith(m.prefix)) continue;
      let file = join(m.dir, path.slice(m.prefix.length));
      if (existsSync(file) && statSync(file).isDirectory()) file = join(file, 'index.html');
      if (!file.startsWith(m.dir) || !existsSync(file)) break;
      res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
      res.end(readFileSync(file));
      return;
    }
    res.writeHead(404);
    res.end('not found');
  });
  return new Promise((ok) => server.listen(0, '127.0.0.1', () => ok(server)));
}

// ---------------------------------------------------------------- capture

function buildApps() {
  const dir = mkdtempSync(join(tmpdir(), 'bench-parity-build-'));
  const mounts = [];
  for (const app of APPS) {
    const out = join(dir, app);
    console.log(`build ${app}`);
    execFileSync('npx', ['vite', 'build', '--logLevel', 'warn'], {
      cwd: join(ROOT, 'apps', app),
      env: { ...process.env, [`ACADEMY_${app.toUpperCase()}_OUT_DIR`]: out },
      stdio: ['ignore', 'inherit', 'inherit'],
    });
    mounts.push({ prefix: `/academy/subjects/${app}/`, dir: out });
  }
  return { dir, mounts };
}

const SEED_SCRIPT = `
  (function () {
    var s = 1;
    Math.random = function () {
      s |= 0; s = (s + 0x6D2B79F5) | 0;
      var t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  })();
`;

function seedRecord(app) {
  const id = FIRST_LESSON[app];
  const at = 1700000000000;
  return JSON.stringify({
    state: {
      lessonsCompleted: { [id]: at },
      lastVisited: id,
      attempts: [
        { lessonId: id, questionId: 'q', correct: true, at },
        { lessonId: id, questionId: 'q', correct: false, at: at + 1 },
      ],
      achievements: { 'first-lesson': at },
    },
    version: 1,
  });
}

async function writeSeed(page, app) {
  await page.evaluate(
    ([key, value]) =>
      new Promise((ok, fail) => {
        const open = indexedDB.open('keyval-store');
        open.onupgradeneeded = () => open.result.createObjectStore('keyval');
        open.onerror = () => fail(open.error);
        open.onsuccess = () => {
          const db = open.result;
          if (!db.objectStoreNames.contains('keyval')) { db.close(); return fail(new Error('no keyval store')); }
          const tx = db.transaction('keyval', 'readwrite');
          tx.objectStore('keyval').put(value, key);
          tx.oncomplete = () => { db.close(); ok(); };
          tx.onerror = () => fail(tx.error);
        };
      }),
    [`academy-${app}:v1`, seedRecord(app)],
  );
}

async function settle(page) {
  await page.evaluate(() => document.fonts.ready);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(300);
}

async function takeShot(browser, base, app, shot, size, lang, theme, errors, hideCanvas) {
  const context = await browser.newContext({
    viewport: { width: size.w, height: size.h },
    deviceScaleFactor: 1,
    reducedMotion: 'reduce',
    locale: 'en-US',
    timezoneId: 'UTC',
    serviceWorkers: 'block',
  });
  await context.addInitScript(SEED_SCRIPT);
  await context.addInitScript(
    ([a, l, t]) => {
      try {
        localStorage.setItem(`academy-${a}:theme`, t);
        localStorage.setItem(`academy-${a}:locale`, l);
        localStorage.setItem('academy:paper-motion', 'off');
      } catch { /* ignore */ }
    },
    [app, lang, theme],
  );
  const page = await context.newPage();
  const tag = `${app}/${shot}-${size.w}-${lang}-${theme}`;
  page.on('console', (m) => { if (m.type() === 'error') errors.push(`${tag}: console: ${m.text()}`); });
  page.on('pageerror', (e) => errors.push(`${tag}: pageerror: ${e.message}`));

  const root = `${base}/academy/subjects/${app}/`;
  const lessonUrl = `${root}#/lesson/${FIRST_LESSON[app]}`;
  let fullPage = true;

  const open = async (url) => {
    await page.goto(url);
    if (hideCanvas) await page.addStyleTag({ content: 'canvas.academy-paper, .paper-field { visibility: hidden !important }' });
    await settle(page);
  };

  if (shot === 'home') {
    await open(`${root}#/`);
  } else if (shot === 'home-seeded') {
    await open(`${root}#/`);
    await writeSeed(page, app);
    await page.reload();
    await settle(page);
  } else if (shot === 'lesson') {
    await open(lessonUrl);
  } else if (shot === 'lesson-checked') {
    await open(lessonUrl);
    // question 1 of the quiz: first choice (mcq) or "0" (numeric), then the check button
    const row = page.locator('div.justify-end[data-fab-avoid]').first();
    await row.scrollIntoViewIfNeeded();
    const quiz = row.locator('xpath=..');
    const mcq = quiz.locator('button:not([data-fab-avoid] button)').first();
    if (await quiz.locator('input[type="text"]').count()) await quiz.locator('input[type="text"]').fill('0');
    else await mcq.click();
    await row.locator('button').first().click();
    await page.waitForTimeout(800);
    await settle(page);
  } else if (shot === 'feedback-open') {
    await open(`${root}#/`);
    const label = FEEDBACK_LABEL[app][lang];
    await page.locator(`button[aria-label="${label}"]`).first().click();
    await page.waitForTimeout(500);
    await settle(page);
    fullPage = false;
  }

  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  if (overflow !== 0) errors.push(`${tag}: horizontal overflow ${overflow}px`);

  let glass = null;
  if (app === 'math' && shot === 'home') {
    glass = await page.evaluate((vars) => {
      const cs = getComputedStyle(document.documentElement);
      return Object.fromEntries(vars.map((v) => [v, cs.getPropertyValue(v).trim()]));
    }, GLASS_VARS);
  }

  return { page, context, tag, fullPage, glass };
}

async function capture(label, fromDocs) {
  const outDir = join(OUT_ROOT, label);
  rmSync(outDir, { recursive: true, force: true });
  let buildDir = null;
  let mounts;
  if (fromDocs) mounts = APPS.map((app) => ({ prefix: `/academy/subjects/${app}/`, dir: join(ROOT, 'docs/subjects', app) }));
  else ({ dir: buildDir, mounts } = buildApps());

  const server = await serve(mounts);
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch({ executablePath: EXECUTABLE });
  const errors = [];
  const glass = {};
  const hideCanvas = process.env.BENCH_HIDE_PAPER !== '0';
  let count = 0;
  try {
    for (const app of APPS) {
      mkdirSync(join(outDir, app), { recursive: true });
      for (const size of WIDTHS) for (const lang of LANGS) for (const theme of THEMES) for (const shot of SHOTS) {
        const r = await takeShot(browser, base, app, shot, size, lang, theme, errors, hideCanvas);
        await r.page.screenshot({ path: join(outDir, `${r.tag}.png`), fullPage: r.fullPage, animations: 'disabled' });
        if (r.glass) glass[`${size.w}-${lang}-${theme}`] = r.glass;
        await r.context.close();
        count++;
      }
      process.stdout.write(`captured ${app}\n`);
    }
    writeFileSync(join(outDir, 'math', 'glass.json'), JSON.stringify(glass, null, 2));
  } finally {
    await browser.close();
    server.close();
    if (buildDir) rmSync(buildDir, { recursive: true, force: true });
  }
  console.log(`${count} screenshots in ${outDir}`);
  if (errors.length) {
    console.error(`${errors.length} error(s):\n` + errors.join('\n'));
    process.exit(1);
  }
}

// ---------------------------------------------------------------- compare

const COMPARE_FN = `
  async ([a, b]) => {
    const load = (src) => new Promise((ok, fail) => {
      const img = new Image();
      img.onload = () => ok(img);
      img.onerror = () => fail(new Error('decode'));
      img.src = src;
    });
    const [ia, ib] = await Promise.all([load(a), load(b)]);
    if (ia.width !== ib.width || ia.height !== ib.height) {
      return { sizeA: [ia.width, ia.height], sizeB: [ib.width, ib.height], count: -1 };
    }
    const w = ia.width, h = ia.height;
    const draw = (img) => {
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0);
      return x.getImageData(0, 0, w, h);
    };
    const da = draw(ia), db = draw(ib);
    const out = new ImageData(w, h);
    let count = 0, minX = w, minY = h, maxX = -1, maxY = -1;
    for (let i = 0, p = 0; i < da.data.length; i += 4, p++) {
      const d = Math.abs(da.data[i] - db.data[i]) > 2 || Math.abs(da.data[i + 1] - db.data[i + 1]) > 2 || Math.abs(da.data[i + 2] - db.data[i + 2]) > 2;
      if (d) {
        count++;
        const x = p % w, y = (p / w) | 0;
        if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y;
        out.data[i] = 255; out.data[i + 1] = 0; out.data[i + 2] = 255; out.data[i + 3] = 255;
      } else {
        out.data[i] = db.data[i]; out.data[i + 1] = db.data[i + 1]; out.data[i + 2] = db.data[i + 2]; out.data[i + 3] = 90;
      }
    }
    let diff = null;
    if (count > 0) {
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      c.getContext('2d').putImageData(out, 0, 0);
      diff = c.toDataURL('image/png').split(',')[1];
    }
    return { count, bbox: [minX, minY, maxX, maxY], diff };
  }
`;

function listPngs(dir) {
  const out = [];
  for (const app of readdirSync(dir)) {
    const d = join(dir, app);
    if (!statSync(d).isDirectory()) continue;
    for (const f of readdirSync(d)) if (f.endsWith('.png') && !f.endsWith('.diff.png')) out.push(`${app}/${f}`);
  }
  return out.sort();
}

async function compare(labelA, labelB) {
  const dirA = join(OUT_ROOT, labelA), dirB = join(OUT_ROOT, labelB);
  const a = listPngs(dirA), b = listPngs(dirB);
  const all = [...new Set([...a, ...b])].sort();
  const browser = await chromium.launch({ executablePath: EXECUTABLE });
  const page = await (await browser.newContext()).newPage();
  await page.goto('about:blank');
  let failed = 0;
  for (const name of all) {
    if (!a.includes(name) || !b.includes(name)) {
      failed++;
      console.log(`FAIL ${name}: missing in ${a.includes(name) ? labelB : labelA}`);
      continue;
    }
    const src = (d) => 'data:image/png;base64,' + readFileSync(join(d, name)).toString('base64');
    const res = await page.evaluate(new Function('args', `return (${COMPARE_FN})(args);`), [src(dirA), src(dirB)]);
    if (res.count !== 0) {
      failed++;
      if (res.count < 0) console.log(`FAIL ${name}: size ${res.sizeA.join('x')} vs ${res.sizeB.join('x')}`);
      else {
        console.log(`FAIL ${name}: ${res.count} px differ, bbox ${res.bbox.join(',')}`);
        writeFileSync(join(dirB, name.replace(/\.png$/, '.diff.png')), Buffer.from(res.diff, 'base64'));
      }
    }
  }
  await browser.close();

  // glass tokens (math)
  const ga = join(dirA, 'math', 'glass.json'), gb = join(dirB, 'math', 'glass.json');
  let glassOk = true;
  if (existsSync(ga) && existsSync(gb)) {
    glassOk = readFileSync(ga, 'utf8') === readFileSync(gb, 'utf8');
  } else glassOk = false;
  if (!glassOk) console.log('FAIL math/glass.json differs or is missing');

  const passed = all.length - failed;
  console.log(`${passed} of ${all.length} screenshots identical; ${failed} with differing pixels; glass.json ${glassOk ? 'equal' : 'DIFFERENT'}`);
  process.exit(failed === 0 && glassOk ? 0 : 1);
}

// ---------------------------------------------------------------- main

const [cmd, ...rest] = process.argv.slice(2);
if (cmd === 'capture' && rest[0]) await capture(rest[0], rest.includes('--from-docs'));
else if (cmd === 'compare' && rest.length >= 2) await compare(rest[0], rest[1]);
else {
  console.error('usage: bench-parity.mjs capture <label> [--from-docs] | compare <labelA> <labelB>');
  process.exit(2);
}
