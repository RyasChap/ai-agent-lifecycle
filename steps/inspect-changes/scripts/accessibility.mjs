#!/usr/bin/env node
// Checks real pages for people who can't see well, can't use a mouse, or zoom in a lot.
//
//   npx -y -p playwright@1.66.1 -p @axe-core/playwright@4.14.1 node accessibility.mjs <address> [more addresses]
//
// Every page is opened in light and dark, wide and at 320 pixels. axe looks at each one, then Tab is pressed from the top to
// find places the keyboard reaches that nobody can see. Needs Chrome, or: npx -y playwright@1.66.1 install chromium
//
//   --json            print everything as JSON
//   --strict          count moderate and minor problems too
//   --login <file>    a Playwright storage state, for pages behind a sign-in. By hand:
//                     {"cookies":[{"name":"session","value":"<it>","domain":"localhost","path":"/","expires":-1,"httpOnly":false,"secure":false,"sameSite":"Lax"}],"origins":[]}
//
// Ends with 0 when it found nothing, 1 when it found something, and 2 when a page couldn't be checked. It never calls a page clean
// that it couldn't check. Nothing found doesn't mean everyone can use it: a tool sees only part of the problems.
import { createRequire } from 'node:module';
import { delimiter, dirname, join } from 'node:path';

const args = process.argv.slice(2);
const flag = (name) => args.includes(name) && args.splice(args.indexOf(name), 1).length > 0;
const json = flag('--json'), strict = flag('--strict');
const at = args.indexOf('--login');
const storageState = at >= 0 ? args.splice(at, 2)[1] : undefined;
const stop = (why) => { console.error(`Not checked: ${why}`); process.exit(2); };
if (!args.length || args.some((a) => !/^(https?|file):/.test(a))) stop('give one or more addresses that start with http://, https:// or file://');

// Use the project's own copies first, then the ones npx just fetched
function find(name) {
  const places = [process.cwd(), ...process.env.PATH.split(delimiter).filter((p) => /node_modules[\\/]\.bin$/.test(p)).map((p) => dirname(dirname(p)))];
  for (const p of places) try { return createRequire(join(p, 'x.js'))(name); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  return null;
}
const playwright = find('playwright') ?? find('@playwright/test'), axe = find('@axe-core/playwright');
if (!playwright || !axe) stop('it needs Playwright and axe. Run it with: npx -y -p playwright@1.66.1 -p @axe-core/playwright@4.14.1 node accessibility.mjs <address>');
const Axe = axe.AxeBuilder ?? axe.default;

const SERIOUS = ['critical', 'serious'];
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];
const found = new Map(), failed = [];
const add = (page, how, rule, impact, what, where, help = '') => {
  const key = [page, rule, where].join('\n');
  const old = found.get(key) ?? { page, rule, impact, what, where, help, seen: [] };
  if (!old.seen.includes(how)) old.seen.push(how);
  found.set(key, old);
};

// Runs in the page: is the place the keyboard just reached one that a person could see?
const stopHere = () => {
  let e = document.activeElement;
  while (e?.shadowRoot?.activeElement) e = e.shadowRoot.activeElement;
  if (!e || e === document.body || e === document.documentElement) return null;
  const box = e.getBoundingClientRect(), css = getComputedStyle(e);
  let faded = false;
  for (let p = e; p; p = p.parentElement) if (+getComputedStyle(p).opacity < 0.05) faded = true;
  const off = box.right <= 0 || box.left >= innerWidth || box.bottom <= 0 || box.top >= innerHeight;
  const words = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('name') || '').trim().replace(/\s+/g, ' ').slice(0, 40);
  const n = [...document.querySelectorAll('*')].indexOf(e);
  return { n, name: `<${e.localName}${e.id ? ` id="${e.id}"` : ''}>${words ? ` "${words}"` : ''}`, frame: e.localName === 'iframe',
    hidden: faded || off || box.width < 2 || box.height < 2 || css.visibility === 'hidden',
    ring: [css.outlineStyle, css.outlineWidth, css.outlineColor, css.boxShadow, css.borderColor, css.backgroundColor, css.color, css.textDecorationLine].join('|') };
};
const ringAtRest = (n) => {
  const e = document.querySelectorAll('*')[n];
  if (!e || e === document.activeElement) return null;
  const css = getComputedStyle(e);
  return [css.outlineStyle, css.outlineWidth, css.outlineColor, css.boxShadow, css.borderColor, css.backgroundColor, css.color, css.textDecorationLine].join('|');
};

// Runs in the page: things a mouse can use and a keyboard can't, and fields named only by grey text that goes away
const mouseOnly = () => {
  const out = [], name = (e) => `<${e.localName}${e.id ? ` id="${e.id}"` : ''}>${(e.getAttribute('aria-label') || e.innerText || e.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 40).replace(/^(.+)$/, ' "$1"')}`;
  const focusable = 'a[href],button,input,select,textarea,summary,label,iframe,video,audio,[tabindex],[contenteditable]';
  for (const e of document.querySelectorAll('body *')) {
    const box = e.getBoundingClientRect(), pointer = getComputedStyle(e).cursor === 'pointer';
    if (box.width < 1 || box.height < 1) continue;
    // a pointer is inherited, so only the outermost one counts
    if ((e.hasAttribute('onclick') || (pointer && getComputedStyle(e.parentElement).cursor !== 'pointer')) && !e.closest(focusable) && !e.querySelector(focusable))
      out.push(['mouse-only', 'critical', "It answers to a mouse, and the keyboard can't reach it", name(e)]);
    if (e.matches('input:not([type=hidden]),textarea') && e.placeholder && !e.labels?.length && !['aria-label', 'aria-labelledby', 'title'].some((a) => e.getAttribute(a)))
      out.push(['placeholder-only', 'serious', 'Its only name is a hint that disappears when someone types', name(e)]);
  }
  return out;
};

async function keyboard(page, url, how) {
  const seen = new Set();
  let last = null;
  for (let i = 0; i < 150; i++) {
    await page.keyboard.press('Tab');
    const s = await page.evaluate(stopHere);
    if (last && (!s || s.n !== last.n) && !last.frame) {
      const rest = await page.evaluate(ringAtRest, last.n);
      if (rest === last.ring && !last.hidden) add(url, how, 'focus-not-shown', 'serious', 'Nothing changes when the keyboard gets here, so nobody can tell where they are', last.name);
    }
    if (!s || (seen.has(s.n) && last?.n !== s.n)) return seen.size;
    if (seen.has(s.n)) {
      if (!s.frame) add(url, how, 'keyboard-stuck', 'critical', 'Tab never leaves this place', s.name);
      return seen.size;
    }
    if (s.hidden) add(url, how, 'hidden-stop', 'serious', "The keyboard stops here, but it can't be seen", s.name);
    seen.add(s.n);
    last = s;
  }
  return seen.size;
}

async function check(browser, url, colorScheme, width) {
  const how = `${colorScheme}, ${width} wide`;
  const context = await browser.newContext({ colorScheme, storageState, reducedMotion: 'reduce', viewport: { width, height: 800 } });
  try {
    const page = await context.newPage();
    const answer = await page.goto(url, { waitUntil: 'load', timeout: 30000 });
    if (answer && !answer.ok()) throw new Error(`the page answered ${answer.status()}`);
    await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});  // some pages never go quiet
    const { violations } = await new Axe({ page }).withTags(TAGS).analyze();
    for (const v of violations) for (const node of v.nodes) add(url, how, v.id, v.impact ?? 'moderate', v.help, node.target.flat().join(' '), v.helpUrl);
    const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (width === 320 && over > 1) add(url, how, 'sideways', 'serious', `The page scrolls sideways by ${over} pixels, so zoomed-in people lose text`, 'the whole page');
    for (const [rule, impact, what, where] of await page.evaluate(mouseOnly)) add(url, how, rule, impact, what, where);
    if (colorScheme === 'light') await keyboard(page, url, how);
  } catch (e) {
    failed.push({ page: url, how, why: String(e.message).split('\n')[0] });
  } finally {
    await context.close();
  }
}

const open = () => playwright.chromium.launch().catch(() => playwright.chromium.launch({ channel: 'chrome' }));
const browser = await open().catch((e) => stop(`no browser would start. ${String(e.message).split('\n')[0]}`));
for (const url of args) await Promise.all(['light', 'dark'].flatMap((c) => [1280, 320].map((w) => check(browser, url, c, w))));
await browser.close();

const order = ['critical', 'serious', 'moderate', 'minor'];
const all = [...found.values()].sort((a, b) => order.indexOf(a.impact) - order.indexOf(b.impact));
const bad = all.filter((x) => strict || SERIOUS.includes(x.impact));
if (json) console.log(JSON.stringify({ checked: args, notChecked: failed, problems: all }, null, 2));
else {
  for (const x of all) console.log(`${x.impact.toUpperCase().padEnd(9)} ${x.what}\n          ${x.where}\n          ${x.page} (${x.seen.length === 4 ? 'every way it was opened' : x.seen.join('; ')})${x.help ? `\n          ${x.help}` : ''}`);
  for (const f of failed) console.log(`NOT CHECKED  ${f.page} (${f.how}): ${f.why}`);
  console.log(`\nproblems: ${bad.length}${all.length > bad.length ? `, and ${all.length - bad.length} smaller` : ''}. Pages: ${args.length}, each opened 4 ways`);
  if (failed.length) console.log("Some of it couldn't be checked, so this isn't a clean result.");
  else if (!bad.length) console.log('A tool finds only part of the problems. Do the main task with only the keyboard, and with a screen reader.');
}
process.exit(failed.length ? 2 : bad.length ? 1 : 0);
