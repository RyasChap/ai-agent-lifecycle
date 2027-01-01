// The parts that need a browser: the accessibility guide's code, and speed.mjs on pages with planted problems.
//   npx -y -p playwright@1.66.1 -p @axe-core/playwright@4.14.1 node bench/pages.mjs      (Node 22.18 or later)
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { createRequire, stripTypeScriptTypes } from 'node:module';
import { delimiter, dirname, join } from 'node:path';

const find = (name) => {
  for (const p of [process.cwd(), ...process.env.PATH.split(delimiter).filter((x) => /node_modules[\\/]\.bin$/.test(x)).map((x) => dirname(dirname(x)))]) try { return createRequire(join(p, 'x.js'))(name); } catch { /* the next place */ }
  throw new Error(`${name} isn't here. Run it with the line at the top`);
};
const { chromium } = find('playwright'), { AxeBuilder } = find('@axe-core/playwright');
const skill = join(import.meta.dirname, '../skills/ai-agent-lifecycle');
const text = readFileSync(join(skill, 'references/accessibility-fixes.md'), 'utf8');
const code = [...text.matchAll(/```ts\n\/\/ [\w-]+\.ts\n([\s\S]*?)```/g)].map((m) => stripTypeScriptTypes(m[1]).replace(/^export /gm, '')).join('\n');
const css = text.match(/```css\n([\s\S]*?)```/)[1];

const big = 'x'.repeat(200_000);
const wait = 'const t = performance.now(); while (performance.now() - t < 60);';
const SET = (css, more = '') => `<!doctype html><html lang="en"><title>Form</title><style>input,select,button{box-sizing:border-box;height:36px;border:1px solid #777;border-radius:6px;font:14px sans-serif}${css}</style><h1>Form</h1>
  <label>Name <input></label><label>Email <input type="email"></label><button role="combobox" aria-haspopup="listbox" aria-expanded="false">Pick a list</button>${more}<button>Save</button>`;
const PAGES = {
  '/parts': `<!doctype html><html lang="en"><title>Parts</title><style>${css}</style><main><h1>Settings</h1><button id="before">Before</button>
    <div role="tablist" aria-label="Settings">${['One', 'Two', 'Three'].map((n, i) => `<button role="tab" id="t${i}" aria-controls="p${i}" aria-selected="${i === 1}">${n}</button>`).join('')}</div>
    ${['One', 'Two', 'Three'].map((n, i) => `<div role="tabpanel" id="p${i}" aria-labelledby="t${i}" tabindex="0">${n} text</div>`).join('')}</main>
    <script>${code}; tabs(document.querySelector('[role=tablist]')); announce();</script>`,
  '/good': '<!doctype html><html lang="en"><title>Good</title><h1>Hello</h1><button id="b" onclick="this.textContent=1">Go</button>',
  '/slow': `<!doctype html><html lang="en"><title>Slow</title><script src="/big.js"></script><div id="late"></div><h1>Hello</h1><button id="b" onclick="${wait}this.textContent=1">Go</button>
    <script>setTimeout(() => { late.style.height = '300px'; }, 100)</script>`,
  '/each': `<!doctype html><html lang="en"><title>Each</title><h1>Hello</h1><script>(async () => { for (let i = 0; i < 60; i++) await fetch('/item?' + i); })()</script>`,
  '/one': SET(''),
  '/mixed': SET('#day { height: 46px; border-radius: 10px }', '<label>Day <input type="date" id="day"></label><label>List <select><option>Home</select></label>'),
  '/big.js': `/*${big}*/`,
};
const server = createServer((q, a) => {
  const page = q.url.startsWith('/item') ? '{}' : PAGES[q.url];
  if (!page) return a.writeHead(q.url === '/favicon.ico' ? 204 : 404).end();
  a.writeHead(200, { 'Content-Type': q.url.endsWith('.js') ? 'text/javascript' : 'text/html' }).end(page);
});
await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
const at = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch();
const context = await browser.newContext();
const page = await context.newPage();
await page.goto(`${at}/parts`);
const now = () => page.evaluate(() => [document.activeElement.id, [...document.querySelectorAll('[role=tabpanel]')].filter((p) => !p.hidden).map((p) => p.id).join()].join(' '));
assert.equal(await now(), ' p1'); // starts on the chosen one and leaves the focus alone
await page.focus('#before');
for (const [key, want] of [['Tab', 't1 p1'], ['ArrowRight', 't2 p2'], ['ArrowRight', 't0 p0'], ['ArrowLeft', 't2 p2'], ['Home', 't0 p0'], ['End', 't2 p2'], ['x', 't2 p2'], ['Tab', 'p2 p2'], ['Shift+Tab', 't2 p2'], ['Shift+Tab', 'before p2']]) {
  await page.keyboard.press(key);
  assert.equal(await now(), want, key);
}
await page.click('#t0');
assert.equal(await now(), 't0 p0');
await page.evaluate(() => { document.querySelector('[role=tablist]').dir = 'rtl'; });
await page.keyboard.press('ArrowLeft');
assert.equal(await now(), 't1 p1');
const said = () => page.evaluate(() => [...document.querySelectorAll('[role=status]')].map((e) => e.textContent).join('|'));
assert.equal(await said(), ''); // the region is there before the words are
await page.evaluate(() => { announce('1 result'); announce('3 results'); });
assert.equal(await said(), '');
await page.waitForFunction(() => document.querySelector('[role=status]').textContent === '3 results');
await page.evaluate(() => arrived('Orders'));
assert.deepEqual(await page.evaluate(() => [document.title, document.activeElement.localName]), ['Orders', 'h1']);
assert.deepEqual((await new AxeBuilder({ page }).analyze()).violations.map((v) => v.id), []);
await browser.close();
console.log('accessibility code: works, and axe finds nothing');

const speed = (...args) => new Promise((ok) => {
  const p = spawn(process.execPath, [join(skill, 'scripts/speed.mjs'), ...args]);
  let out = '';
  for (const s of [p.stdout, p.stderr]) s.on('data', (d) => { out += d; });
  p.on('close', (status) => ok({ status, out }));
});
const compare = await speed(`${at}/good`, `${at}/slow`, '--tap', '#b', '--runs', '5', '--json');
const rows = Object.fromEntries(JSON.parse(compare.out).rows.map((r) => [r.key, r]));
for (const key of ['main', 'jump', 'tap', 'script', 'all']) assert.equal(rows[key].verdict, 'worse', `${key}: ${JSON.stringify(rows[key])}`);
assert.ok(rows.tap.results[1].middle >= 60, 'the 60 ms of work shows');
const same = JSON.parse((await speed(`${at}/good`, `${at}/good`, '--runs', '5', '--full-speed', '--json')).out);
assert.deepEqual(same.rows.map((r) => r.verdict).filter((v) => v !== 'no clear difference'), []);
// A page that asks again for every item shows its heading just as soon, so the other two rows have to say it.
const each = Object.fromEntries(JSON.parse((await speed(`${at}/good`, `${at}/each`, '--runs', '5', '--full-speed', '--json')).out).rows.map((r) => [r.key, r.verdict]));
assert.deepEqual([each.last, each.asked], ['worse', 'worse']);
const over = await speed(`${at}/slow`, '--runs', '1', '--max-jump', '0.1', '--max-script', '100');
assert.equal(over.status, 1, over.out);
assert.match(over.out, /What moved/);
assert.equal((await speed(`${at}/gone`, '--runs', '1')).status, 2);
assert.equal((await speed(`${at}/good`, '--tap', '#nope', '--runs', '1')).status, 2);
assert.equal((await speed(`${at}/good`, '--max-main', 'fast')).status, 2);
console.log(`speed.mjs: finds the planted problems, and none between a page and itself\n\n${over.out}`);
const looks = (...args) => new Promise((ok) => { let out = ''; const p = spawn(process.execPath, [join(skill, 'scripts/looks.mjs'), ...args]); p.stdout.on('data', (d) => { out += d; }); p.on('close', () => ok(out)); });
const apart = /Fields and pickers|Buttons:|different sets/;
assert.doesNotMatch(await looks(`${at}/one`), apart);
const mixed = await looks(`${at}/one`, `${at}/mixed`);
for (const x of [/2 different heights/, /2 different corners/, /different sets/]) assert.match(mixed, x);
console.log('looks.mjs: finds controls that are not one set, and none in a set');
server.close();
