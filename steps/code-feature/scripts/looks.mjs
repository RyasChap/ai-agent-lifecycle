#!/usr/bin/env node
// Points out the habits that make a page look like every other page an agent made, small layout faults, and controls that aren't one set.
//
//   npx -y -p playwright@1.66.1 node looks.mjs <address> [more addresses]      add --json for JSON
//
// Every page is opened at 1280 and 390 pixels wide. These are hints, not rules: keep one the owner asked for, or the subject calls for.
// Ends with 0 when every page was looked at, whatever it found, and 2 when one wasn't. Contrast and the keyboard: accessibility.mjs.
import { createRequire } from 'node:module';
import { delimiter, dirname, join } from 'node:path';

const args = process.argv.slice(2);
const json = args.includes('--json') && args.splice(args.indexOf('--json'), 1).length > 0;
const stop = (why) => { console.error(`Not checked: ${why}`); process.exit(2); };
if (!args.length || args.some((a) => !/^(https?|file):/.test(a))) stop('give one or more addresses that start with http://, https:// or file://');
function find(name) {
  const places = [process.cwd(), ...process.env.PATH.split(delimiter).filter((p) => /node_modules[\\/]\.bin$/.test(p)).map((p) => dirname(dirname(p)))];
  for (const p of places) try { return createRequire(join(p, 'x.js'))(name); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  return null;
}
const playwright = find('playwright') ?? find('@playwright/test');
if (!playwright) stop('it needs Playwright. Run it with: npx -y -p playwright@1.66.1 node looks.mjs <address>');

// Runs in the page
const look = () => {
  const out = [], px = parseFloat;
  const say = (what, e) => out.push({ what, where: `<${e.localName}> "${(e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 50)}"` });
  const shown = (e) => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }); };
  const words = (e) => [...e.childNodes].filter((n) => n.nodeType === 3).map((n) => n.data).join('').trim();
  const clear = (c) => /rgba?\([^)]*[,/]\s*0\)|transparent/.test(c);
  const purple = (s) => [...s.matchAll(/rgba?\((\d+), (\d+), (\d+)/g)].some(([, r, g, b]) => +b > 150 && +r > 80 && +r < 200 && +g < 110 && b - g > 90);
  const boxed = (s) => px(s.borderTopLeftRadius) >= 6 && ((px(s.borderTopWidth) > 0 && !clear(s.borderTopColor)) || s.boxShadow !== 'none');
  const all = [...document.body.querySelectorAll('*')].filter((e) => !e.closest('svg') && shown(e));
  for (const e of all) {
    const s = getComputedStyle(e), r = e.getBoundingClientRect(), own = words(e), size = px(s.fontSize);
    if ((s.backgroundClip === 'text' || s.webkitBackgroundClip === 'text') && /gradient/.test(s.backgroundImage)) say('Text filled with a gradient', e);
    else if (/gradient/.test(s.backgroundImage) && purple(s.backgroundImage)) say('A purple gradient', e);
    const [l, t] = [px(s.borderLeftWidth), px(s.borderTopWidth)];
    if (l >= 3 && l > t + 1 && px(s.borderRightWidth) < l && !clear(s.borderLeftColor) && s.borderLeftStyle === 'solid' && r.height > 40 && e.localName !== 'blockquote') say('A coloured bar down the left of a box', e);
    if (own.length > 1) {
      if (size < 12) say(`Very small text, ${Math.round(size * 10) / 10} pixels`, e);
      if (e.localName === 'p' && own.length > 120 && r.width / (size * 0.5) > 95) say('Lines too long to read comfortably', e);
      if (s.overflowX !== 'visible' && s.textOverflow !== 'ellipsis' && s.overflowX !== 'auto' && s.overflowX !== 'scroll' && e.scrollWidth > e.clientWidth + 2) say('Words cut off at the edge', e);
      if (/^\p{Extended_Pictographic}/u.test(own) && size >= 18) say('An emoji used as an icon', e);
    }
    if (/^h[1-3]$/.test(e.localName)) {
      const b = e.previousElementSibling, k = b && getComputedStyle(b);
      if (b?.innerText && shown(b) && b.innerText.length < 40 && px(k.fontSize) <= 14 && (k.textTransform === 'uppercase' || /^[^a-z]{4,}$/.test(b.innerText)) && px(k.letterSpacing) > 0.5) say('A tiny capital label over a heading', b);
    }
    if (boxed(s) && r.width > 120) {
      let n = 1;
      for (let p = e.parentElement; p; p = p.parentElement) if (boxed(getComputedStyle(p))) n++;
      if (n === 3) say('A box in a box in a box', e);
    }
  }
  for (const p of all) {
    const c = [...p.children].filter(shown);
    if (c.length !== 3 || !c.every((x) => boxed(getComputedStyle(x)) && x.querySelector('h2,h3,h4') && x.querySelector('svg,img,i'))) continue;
    const w = c.map((x) => Math.round(x.getBoundingClientRect().width));
    if (Math.max(...w) - Math.min(...w) < 3) say('Three matching cards, each an icon, a heading and a line', p);
  }
  const controls = [];
  for (const e of all) {
    const s = getComputedStyle(e), r = e.getBoundingClientRect(), role = e.getAttribute('role'), type = e.localName === 'input' ? e.type : e.localName;
    if (e.parentElement?.closest('button,[role=button],[role=combobox]')) continue;
    const kind = ['checkbox', 'radio', 'range', 'file', 'hidden', 'image', 'color'].includes(type) || role === 'switch' ? null
      : type === 'select' || role === 'combobox' || ['listbox', 'dialog', 'grid'].includes(e.getAttribute('aria-haspopup')) || ['date', 'time', 'datetime-local', 'month', 'week'].includes(type) ? 'picker'
        : type === 'input' || (e.localName === 'input' && !['submit', 'button', 'reset'].includes(type)) ? 'field'
          : type === 'button' || role === 'button' || ['submit', 'reset'].includes(type) ? 'button' : null;
    if (!kind) continue;
    const own = ['date', 'time', 'datetime-local', 'month', 'week'].includes(type) ? `the browser's own ${type} picker` : type === 'select' ? "the browser's own dropdown" : kind === 'picker' ? 'the project\'s own picker' : '';
    const name = (e.getAttribute('aria-label') || e.labels?.[0]?.innerText || e.innerText || e.placeholder || e.name || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    const edge = Math.min(px(s.borderTopLeftRadius) || 0, Math.round(r.height / 2));
    const seen = px(s.borderTopWidth) > 0 || !clear(s.backgroundColor); // a button that is only words or an icon has no corners to match
    controls.push({ kind, own, where: `<${e.localName}> "${name}"`, height: Math.round(r.height), corner: seen ? Math.round(edge) : null, text: px(s.fontSize) });
  }
  const over = document.documentElement.scrollWidth - innerWidth;
  if (over > 1) out.push({ what: `The page scrolls sideways by ${over} pixels`, where: 'the whole page' });
  return { out, controls };
};

const browser = await playwright.chromium.launch().catch(() => playwright.chromium.launch({ channel: 'chrome' })).catch((e) => stop(`no browser would start. ${String(e.message).split('\n')[0]}`));
const found = new Map(), failed = [], sets = { 1280: [], 390: [] };
for (const url of args) for (const width of [1280, 390]) {
  const page = await browser.newPage({ viewport: { width, height: 800 }, reducedMotion: 'reduce' });
  try {
    const answer = await page.goto(url, { waitUntil: 'load', timeout: 30000 });
    if (answer && !answer.ok()) throw new Error(`the page answered ${answer.status()}`);
    await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});  // some pages never go quiet
    const { out, controls } = await page.evaluate(look);
    for (const c of controls) sets[width].push({ ...c, page: url });
    for (const x of out) {
      const key = [url, x.what, x.where].join('\n'), old = found.get(key) ?? { page: url, ...x, widths: [] };
      if (!old.widths.includes(width)) old.widths.push(width);
      found.set(key, old);
    }
  } catch (e) { failed.push({ page: url, width, why: String(e.message).split('\n')[0] }); } finally { await page.close(); }
}
await browser.close();

// One set of controls: things people fill in share a height, a corner and a text size, on every page. Buttons may come in three sizes, with one corner.
const apart = [];
for (const width of [1280, 390]) {
  const compare = (list, what, name, most) => {
    const by = new Map();
    for (const c of list) if (c[what] !== null) by.set(c[what], [...(by.get(c[what]) ?? []), c]);
    const near = [...by.keys()].sort((a, b) => a - b).filter((n, i, l) => !i || n - l[i - 1] > 1); // half a pixel isn't a difference
    if (near.length > most) apart.push({ what: `${name}: ${near.length} different ${{ height: 'heights', corner: 'corners', text: 'text sizes' }[what]}`, where: near.map((n) => `${n} ${by.get(n)[0].where}`).join(', '), width });
  };
  const fill = sets[width].filter((c) => c.kind !== 'button'), press = sets[width].filter((c) => c.kind === 'button');
  for (const [what, most] of [['height', 1], ['corner', 1], ['text', 1]]) compare(fill, what, 'Fields and pickers', most);
  for (const [what, most] of [['height', 3], ['corner', 2]]) compare(press, what, 'Buttons', most);
  const own = [...new Set(fill.map((c) => c.own).filter(Boolean))].sort();
  if (own.length > 1 && own.some((x) => x.startsWith('the browser'))) apart.push({ what: 'Pickers from different sets, and the browser draws its own differently on every device', where: own.join(', '), width });
}
for (const x of apart) {
  const old = found.get(x.what + x.where) ?? { page: 'all of them together', what: x.what, where: x.where, widths: [] };
  old.widths.push(x.width);
  found.set(x.what + x.where, old);
}
const all = [...found.values()];
if (json) console.log(JSON.stringify({ checked: args, notChecked: failed, hints: all }, null, 2));
else {
  const kinds = Map.groupBy ? Map.groupBy(all, (x) => x.what) : all.reduce((m, x) => m.set(x.what, [...(m.get(x.what) ?? []), x]), new Map());
  for (const [what, list] of kinds) {
    console.log(`${what} (${list.length})`);
    for (const x of list.slice(0, 5)) console.log(`    ${x.where}${x.widths.length === 1 ? `, ${x.widths[0]} wide` : ''}`);
  }
  for (const f of failed) console.log(`NOT CHECKED  ${f.page} (${f.width} wide): ${f.why}`);
  console.log(`\nhints: ${all.length}. Keep any the owner asked for, or the subject calls for.`);
}
process.exit(failed.length ? 2 : 0);
