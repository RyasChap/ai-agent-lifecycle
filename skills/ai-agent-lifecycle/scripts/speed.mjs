#!/usr/bin/env node
// Opens a page several times as a phone would, and says how long people wait and for what. Two addresses take turns, so old and new get a fair fight.
//
//   npx -y -p playwright@1.66.1 node speed.mjs <address>
//   npx -y -p playwright@1.66.1 node speed.mjs <old address> <new address> --tap "#save"
//
//   --runs <n>        how often to open each one (7)
//   --tap <selector>  press this and time the answer, from the press until the screen changes
//   --full-speed      don't slow the processor and the network down
//   --login <file>    a Playwright storage state, for pages behind a sign-in
//   --json            print everything as JSON
//   --max-main <ms>, --max-tap <ms>, --max-jump <n>, --max-script <KB>   end with 1 when the middle result is over
//
// Ends with 0, with 1 when it's over a limit, and with 2 when it couldn't measure. A test on this machine finds causes and compares two versions.
// It doesn't say what real visitors get: only measuring them does.
import { createRequire } from 'node:module';
import { delimiter, dirname, join } from 'node:path';

const args = process.argv.slice(2);
const stop = (why) => { console.error(`Not measured: ${why}`); process.exit(2); };
const flag = (name) => args.includes(name) && args.splice(args.indexOf(name), 1).length > 0;
const value = (name) => {
  const at = args.indexOf(name);
  if (at < 0) return undefined;
  const [, v] = args.splice(at, 2);
  return v ?? stop(`${name} needs a value`);
};
const number = (name, or) => {
  const v = value(name);
  if (v === undefined) return or;
  return Number.isFinite(+v) && +v >= 0 ? +v : stop(`${name} needs a number`);
};
const json = flag('--json'), fullSpeed = flag('--full-speed'), tap = value('--tap'), storageState = value('--login');
const runs = number('--runs', 7);
const limits = { main: number('--max-main'), tap: number('--max-tap'), jump: number('--max-jump'), script: number('--max-script') };
if (runs < 1 || runs % 1) stop('--runs needs a whole number, 1 or more');
if (limits.tap !== undefined && !tap) stop('--max-tap needs --tap');
if (args.length < 1 || args.length > 2 || args.some((a) => !/^https?:/.test(a))) stop('give one address, or an old and a new one, that start with http:// or https://');

function find(name) { // the project's own copy first, then the one npx just fetched
  const places = [process.cwd(), ...process.env.PATH.split(delimiter).filter((p) => /node_modules[\\/]\.bin$/.test(p)).map((p) => dirname(dirname(p)))];
  for (const p of places) try { return createRequire(join(p, 'x.js'))(name); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  return null;
}
const playwright = find('playwright') ?? find('@playwright/test');
if (!playwright) stop('it needs Playwright. Run it with: npx -y -p playwright@1.66.1 node speed.mjs <address>');

// Runs in the page before anything else does
const watch = () => {
  const w = (window.__speed = { main: 0, what: '', jump: 0, moved: {}, busy: 0, taps: [] });
  const name = (e) => (e?.localName ? `<${e.localName}${e.id ? ` id="${e.id}"` : e.classList?.[0] ? ` class="${e.classList[0]}"` : ''}>` : 'something no longer there');
  let first = 0, last = 0, sum = 0;
  const see = (type, f, more) => { try { new PerformanceObserver((l) => l.getEntries().forEach(f)).observe({ type, buffered: true, ...more }); } catch { w.missing = type; } };
  see('largest-contentful-paint', (e) => { w.main = e.startTime; w.what = name(e.element) + (e.url ? ` ${e.url.slice(0, 120)}` : ''); });
  see('layout-shift', (e) => {
    if (e.hadRecentInput) return;
    if (e.startTime - last > 1000 || e.startTime - first > 5000) { first = e.startTime; sum = 0; } // the worst burst counts, as in Google's own number
    last = e.startTime;
    sum += e.value;
    w.jump = Math.max(w.jump, sum);
    for (const s of e.sources ?? []) { const n = name(s.node?.nodeType === 3 ? s.node.parentElement : s.node); w.moved[n] = (w.moved[n] ?? 0) + e.value; }
  });
  see('longtask', (e) => { w.busy += e.duration - 50; });
  see('event', (e) => { if (e.interactionId) w.taps.push({ all: e.duration, wait: e.processingStart - e.startTime, work: e.processingEnd - e.processingStart }); }, { durationThreshold: 16 });
};

async function open(browser, url) {
  const context = await browser.newContext({ storageState, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  try {
    const page = await context.newPage();
    const cdp = await context.newCDPSession(page);
    const files = new Map();
    let began = 0, quiet = 0;
    cdp.on('Network.requestWillBeSent', (e) => { began ||= e.timestamp; });
    cdp.on('Network.responseReceived', (e) => files.set(e.requestId, { url: e.response.url, type: e.type, bytes: 0 }));
    cdp.on('Network.loadingFinished', (e) => { const f = files.get(e.requestId); if (f) f.bytes = e.encodedDataLength; quiet = e.timestamp; });
    await cdp.send('Network.enable');
    if (!fullSpeed) {
      await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 }); // slow 4G, as in Lighthouse
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    }
    await page.addInitScript(watch);
    const answer = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!answer?.ok()) throw new Error(`the page answered ${answer?.status()}`);
    await page.waitForLoadState('networkidle', { timeout: 20000 }).catch(() => {}); // some pages never go quiet
    await page.waitForTimeout(300);
    const last = (quiet - began) * 1000;
    const got = [...files.values()]; // before the tap, so what a tap loads isn't counted
    const before = await page.evaluate(() => ({ ...window.__speed, taps: 0, byte: performance.getEntriesByType('navigation')[0].responseStart }));
    if (!before.main) throw new Error('nothing was ever shown');
    let pressed = null;
    if (tap) {
      await page.tap(tap, { timeout: 5000 });
      await page.waitForTimeout(fullSpeed ? 500 : 1500);
      const taps = (await page.evaluate(() => window.__speed.taps)).sort((a, b) => b.all - a.all);
      pressed = taps[0] ?? { all: 16, wait: 0, work: 0 }; // quicker than the browser reports
    }
    const kb = (list) => list.reduce((n, f) => n + f.bytes, 0) / 1000;
    return { byte: before.byte, main: before.main, last, asked: got.length, jump: before.jump, busy: before.busy, script: kb(got.filter((f) => f.type === 'Script')), all: kb(got), tap: pressed?.all,
      what: before.what, moved: before.moved, files: got, parts: pressed };
  } finally {
    await context.close();
  }
}

const start = () => playwright.chromium.launch().catch(() => playwright.chromium.launch({ channel: 'chrome' }));
const browser = await start().catch((e) => stop(`no browser would start. ${String(e.message).split('\n')[0]}`));
const results = args.map(() => []);
try {
  for (const url of args) await open(browser, url); // a warm-up that doesn't count
  for (let i = 0; i < runs; i++) for (const at of i % 2 ? [...args.keys()].reverse() : args.keys()) results[at].push(await open(browser, args[at]));
} catch (e) {
  await browser.close();
  stop(String(e.message).split('\n')[0]);
}
await browser.close();

const ROWS = [['byte', 'First answer from the server', 'ms'], ['main', 'The main thing shows (LCP)', 'ms'], ['last', 'The last request is done', 'ms'], ['asked', 'Requests', 'in all'], ['jump', 'Layout jumps (CLS)', ''], ['busy', "Too busy to answer a tap", 'ms'],
  ['tap', 'Answer to the tap', 'ms'], ['script', 'Script downloaded', 'KB'], ['all', 'Everything downloaded', 'KB']];
const middle = (list) => { const s = [...list].sort((a, b) => a - b), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
const sum = (key, list) => { const v = list.map((r) => r[key]); return { middle: middle(v), low: Math.min(...v), high: Math.max(...v) }; };
const rows = ROWS.filter(([key]) => key !== 'tap' || tap).map(([key, label, unit]) => {
  const was = results.map((r) => sum(key, r));
  const row = { key, label, unit, results: was };
  if (was.length === 2) {
    const [a, b] = was, smallest = { jump: 0.01, script: 1, all: 1, asked: 1 }[key] ?? 10;
    // Every run of one has to beat every run of the other. Anything less can be luck.
    row.verdict = runs < 5 ? 'too few runs to say' : Math.abs(a.middle - b.middle) < smallest || (a.low <= b.high && b.low <= a.high) ? 'no clear difference' : b.middle < a.middle ? 'better' : 'worse';
  }
  return row;
});
const over = rows.filter((r) => limits[r.key] !== undefined && r.results.at(-1).middle > limits[r.key]);

if (json) console.log(JSON.stringify({ pages: args, runs, slowed: !fullSpeed, rows, over: over.map((r) => r.key) }, null, 2));
else {
  const show = (n, unit) => (unit ? `${Math.round(n)} ${unit}` : n.toFixed(3));
  const cell = (s, unit) => `${show(s.middle, unit)} (${show(s.low, unit).replace(` ${unit}`, '')} to ${show(s.high, unit).replace(` ${unit}`, '')})`;
  console.log(`Middle of ${runs} runs, lowest to highest in brackets. ${fullSpeed ? 'Full speed.' : 'Slowed down to a mid-range phone on slow 4G.'}\n`);
  if (args[1]) console.log(`${''.padEnd(30)}${'old'.padEnd(26)}${'new'.padEnd(26)}`);
  for (const r of rows) console.log(r.label.padEnd(30) + r.results.map((s) => cell(s, r.unit).padEnd(26)).join('') + (r.verdict ?? ''));
  const latest = results.at(-1).at(-1);
  console.log(`\nThe main thing was ${latest.what}`);
  const moved = Object.entries(latest.moved).sort((a, b) => b[1] - a[1]).slice(0, 3);
  if (moved.length) console.log(`What moved: ${moved.map(([n, v]) => `${n} ${v.toFixed(3)}`).join(', ')}`);
  if (tap) console.log(`The tap: ${Math.round(latest.parts.wait)} ms before your code started, ${Math.round(latest.parts.work)} ms in it, ${Math.round(Math.max(0, latest.parts.all - latest.parts.wait - latest.parts.work))} ms to draw`);
  console.log('Biggest files:');
  for (const f of [...latest.files].sort((a, b) => b.bytes - a.bytes).slice(0, 5)) console.log(`  ${`${Math.round(f.bytes / 1000)} KB`.padEnd(9)} ${f.url.slice(0, 140)}`);
  for (const r of over) console.log(`\nOVER THE LIMIT: ${r.label}, ${show(r.results.at(-1).middle, r.unit)} and the limit is ${limits[r.key]}`);
}
process.exit(over.length ? 1 : 0);
