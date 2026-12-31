// Runs the code people copy out of the guides, attacks included. Node 22.18 or later, nothing to install:  node tests/blocks.mjs
// The parts that need a browser: bench/pages.mjs
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHmac } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:https';
import { DatabaseSync } from 'node:sqlite';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const guides = join(import.meta.dirname, '../skills/ai-agent-lifecycle/references');
const dir = mkdtempSync(join(tmpdir(), 'blocks-'));
process.on('exit', () => rmSync(dir, { recursive: true, force: true }));
writeFileSync(join(dir, 'package.json'), '{"type":"module"}');
const blocks = {};
for (const page of ['security-fixes', 'speed-fixes'])
  for (const [, name, code] of readFileSync(join(guides, `${page}.md`), 'utf8').matchAll(/```ts\n\/\/ ([\w-]+)\.ts\n([\s\S]*?)```/g)) {
    writeFileSync(join(dir, `${name}.ts`), code);
    blocks[name] = await import(pathToFileURL(join(dir, `${name}.ts`)));
  }
let ran = 0;
const check = async (what, f) => { try { await f(); ran++; } catch (e) { console.error(`FAILED: ${what}`); throw e; } };

await check('outbound: only public addresses', async () => {
  const { isPublic, publicOnly, openPublic } = blocks.outbound;
  for (const a of ['127.0.0.1', '10.1.2.3', '172.20.0.1', '192.168.1.1', '169.254.169.254', '100.64.0.1', '0.0.0.0', '224.0.0.1', '255.255.255.255', '::1', '::', 'fe80::1', 'fd00:ec2::254',
    '::ffff:127.0.0.1', '::ffff:7f00:1', '64:ff9b::7f00:1', '2002:7f00:1::', '2001:db8::1', 'nonsense', '']) assert.equal(isPublic(a), false, a);
  for (const a of ['8.8.8.8', '1.1.1.1', '172.32.0.1', '2606:4700:4700::1111', '2a00:1450:4001::1']) assert.equal(isPublic(a), true, a);

  const names = (...lists) => (host, o, done) => done(null, (lists.length > 1 ? lists.shift() : lists[0]).map((address) => ({ address, family: address.includes(':') ? 6 : 4 })));
  const ask = (find, o = {}) => new Promise((ok, no) => publicOnly(find)('x', o, (e, ...r) => (e ? no(e) : ok(r))));
  await assert.rejects(ask(names(['127.0.0.1'])), /not allowed/);
  await assert.rejects(ask(names(['8.8.8.8', '10.0.0.1'])), /not allowed/); // one bad answer among good ones
  await assert.rejects(ask(names([])), /not allowed/);
  assert.deepEqual(await ask(names(['8.8.8.8'])), ['8.8.8.8', 4]);
  assert.deepEqual(await ask(names(['8.8.8.8']), { all: true }), [[{ address: '8.8.8.8', family: 4 }]]);

  execFileSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-keyout', join(dir, 'k.pem'), '-out', join(dir, 'c.pem'), '-days', '2', '-subj', '/CN=localhost', '-addext', 'subjectAltName=DNS:localhost'], { stdio: 'ignore' });
  const cert = readFileSync(join(dir, 'c.pem'));
  let hits = 0;
  const server = createServer({ key: readFileSync(join(dir, 'k.pem')), cert }, (q, a) => {
    hits++;
    if (q.url === '/away') return a.writeHead(302, { Location: 'https://169.254.169.254/' }).end();
    a.end(q.url === '/big' ? Buffer.alloc(5000) : 'hello');
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  const port = server.address().port;
  for (const a of [`https://localhost:${port}/`, `https://127.0.0.1:${port}/`, `https://2130706433:${port}/`, `https://0x7f.1:${port}/`, `https://[::ffff:127.0.0.1]:${port}/`, `http://localhost:${port}/`, 'file:///etc/passwd', `https://a:b@localhost:${port}/`])
    await assert.rejects(openPublic(a), undefined, a);
  assert.equal(hits, 0); // refused before anything was sent

  const here = { ca: cert, lookup: (h, o, done) => (o.all ? done(null, [{ address: '127.0.0.1', family: 4 }]) : done(null, '127.0.0.1', 4)) };
  assert.equal((await openPublic(`https://localhost:${port}/`, here)).body.toString(), 'hello');
  assert.equal((await openPublic(`https://localhost:${port}/away`, here)).status, 302); // told, not followed
  await assert.rejects(openPublic(`https://localhost:${port}/big`, { ...here, bytes: 1000 }), /Too big/);
  server.closeAllConnections();
  server.close();

  let asked = 0; // the name points somewhere good the first time and at this machine the second. It's looked up once, and that answer is the one used
  const turns = publicOnly((h, o, done) => done(null, [{ address: asked++ ? '127.0.0.1' : '8.8.8.8', family: 4 }]));
  assert.deepEqual(await new Promise((ok) => turns('x', {}, (e, ...r) => ok(r))), ['8.8.8.8', 4]);
  assert.equal(asked, 1);
});

await check('upload: the content decides', () => {
  const { acceptPicture } = blocks.upload;
  const png = Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), Buffer.from('<script>')]);
  const { name, headers } = acceptPicture(png);
  assert.match(name, /^[0-9a-f-]{36}\.png$/);
  assert.equal(headers['Content-Type'], 'image/png');
  assert.equal(acceptPicture(Buffer.from('RIFF1234WEBPVP8 ')).headers['Content-Type'], 'image/webp');
  for (const bad of ['<!doctype html>', '<svg xmlns="http://www.w3.org/2000/svg">', '', 'RIFF1234WAVE']) assert.throws(() => acceptPicture(Buffer.from(bad)), /Only PNG/);
  assert.throws(() => acceptPicture(png, 10), /too big/);
});

await check('inside: nothing outside the folder, and never the folder itself', async () => {
  const { inside } = blocks.inside;
  const root = join(dir, 'root'), out = join(dir, 'root-other');
  for (const d of [root, out, join(root, 'a')]) mkdirSync(d);
  writeFileSync(join(out, 'keep.txt'), 'x');
  writeFileSync(join(root, 'a', 'mine.txt'), 'x');
  symlinkSync(out, join(root, 'way-out'));
  symlinkSync(root, join(dir, 'linked-root'));
  for (const bad of ['', '.', './', 'a/..', '..', '../root-other/keep.txt', 'a/../../root-other/keep.txt', 'way-out/keep.txt', '/etc/passwd', 'a\0b']) await assert.rejects(inside(root, bad), undefined, JSON.stringify(bad));
  assert.match(await inside(root, 'a/mine.txt'), /root.a.mine\.txt$/);
  assert.match(await inside(join(dir, 'linked-root'), 'a/mine.txt'), /root.a.mine\.txt$/);
  assert.match(await inside(root, '..odd'), /\.\.odd$/); // an ordinary name that starts with dots
  rmSync(await inside(root, 'way-out')); // the link goes, what it points at stays
  assert.ok(existsSync(join(out, 'keep.txt')) && !existsSync(join(root, 'way-out')));
});

await check('webhook: real, recent and unchanged', () => {
  const { isReal } = blocks.webhook;
  const now = 1_800_000_000_000, time = '1800000000', body = '{"paid": 5}';
  const signature = createHmac('sha256', 's').update(`${time}.${body}`).digest('hex');
  assert.equal(isReal(body, { time, signature }, 's', now), true);
  assert.equal(isReal('{"paid": 6}', { time, signature }, 's', now), false);
  assert.equal(isReal(body, { time, signature }, 'other', now), false);
  assert.equal(isReal(body, { time, signature }, 's', now + 301_000), false);
  assert.equal(isReal(body, { time: '1800000001', signature }, 's', now), false);
  assert.equal(isReal(body, { time: 'soon', signature }, 's', now), false);
  for (const s of ['', 'zz', signature.slice(2), signature + '00']) assert.equal(isReal(body, { time, signature: s }, 's', now), false);
  assert.equal(isReal(body, { time, signature: createHmac('sha256', '').update(`${time}.${body}`).digest('hex') }, '', now), false); // a secret nobody set
});

await check('page-safety: other sites are refused', () => {
  const { headers, fromOurPage } = blocks['page-safety'];
  const own = 'https://shop.example';
  assert.match(headers('abc')['Content-Security-Policy'], /script-src 'nonce-abc'/);
  assert.equal(fromOurPage('POST', { site: 'same-origin' }, own), true);
  assert.equal(fromOurPage('POST', { origin: own }, own), true);
  assert.equal(fromOurPage('GET', { site: 'cross-site' }, own), true);
  for (const s of [{ site: 'cross-site' }, { site: 'same-site', origin: own }, { site: 'none' }, { origin: 'https://shop.example.evil.example' }, { origin: 'null' }, {}]) assert.equal(fromOurPage('POST', s, own), false);
});

await check('tries: ten at once are counted, and people apart', async () => {
  const db = new DatabaseSync(':memory:');
  db.exec('CREATE TABLE tries (who TEXT, slot BIGINT, n INTEGER NOT NULL, PRIMARY KEY (who, slot))');
  const query = async (sql, values) => ({ rows: db.prepare(sql.replace(/\$\d/g, '?')).all(...values) });
  const { mayTry } = blocks.tries;
  const got = await Promise.all(Array.from({ length: 10 }, () => mayTry(query, 'account:ann', 5, 15, 0)));
  assert.equal(got.filter(Boolean).length, 5);
  assert.equal(await mayTry(query, 'account:bob', 5, 15, 0), true);
  assert.equal(await mayTry(query, 'account:ann', 5, 15, 15 * 60_000), true); // a new quarter of an hour
});

await check('tools: the model decides nothing', async () => {
  const { useTool } = blocks.tools;
  const done = [];
  const tools = new Map([['remove', { permanent: true, check: (x) => { if (typeof x?.id !== 'string') throw new Error('No'); return { id: x.id }; }, run: async (x, as) => done.push([x, as.id]) }]]);
  const yes = async () => true, no = async () => false;
  await assert.rejects(useTool(tools, { name: 'constructor', input: {} }, { id: 'ann' }, yes), /No such tool/);
  await assert.rejects(useTool(tools, { name: 'remove', input: {} }, { id: 'ann' }, yes));
  assert.deepEqual(await useTool(tools, { name: 'remove', input: { id: '1' } }, { id: 'ann' }, no), { refused: 'The person said no' });
  assert.equal(done.length, 0);
  await useTool(tools, { name: 'remove', input: { id: '1', as: 'bob' } }, { id: 'ann' }, yes);
  assert.deepEqual(done, [[{ id: '1' }, 'ann']]);
});

await check('inPieces: lets others in, and stops', async () => {
  const { inPieces } = blocks.inPieces;
  let seen = 0, others = 0;
  const timer = setInterval(() => others++, 1);
  await inPieces(Array(200), () => { seen++; const t = performance.now(); while (performance.now() - t < 0.5); }, { ms: 5 });
  clearInterval(timer);
  assert.equal(seen, 200);
  assert.ok(others >= 5, `${others} others got in`);
  const stop = new AbortController();
  seen = 0;
  await assert.rejects(inPieces([1, 2, 3], () => { if (++seen === 2) stop.abort(); }, { signal: stop.signal }));
  assert.equal(seen, 2);
});

await check('together: one question for all the rows', async () => {
  const { together } = blocks.together;
  const asked = [];
  const load = async (ids) => { asked.push(ids); return ids.filter((i) => i !== '9').map((id) => ({ id, name: `n${id}` })); };
  const got = await together([{ o: '1' }, { o: '2' }, { o: '1' }, { o: '9' }], (r) => r.o, load);
  assert.deepEqual(asked, [['1', '2', '9']]);
  assert.deepEqual(got.map((r) => r.found?.name), ['n1', 'n2', 'n1', undefined]);
  assert.deepEqual(await together([], (r) => r.o, load), []);
  assert.equal(asked.length, 1);
});

await check('remember: one load, old answers, no kept errors', async () => {
  const { Remember } = blocks.remember;
  let time = 0, loads = 0;
  const c = new Remember(10, 20, 2, () => time);
  const load = async () => ++loads;
  assert.deepEqual(await Promise.all([1, 2, 3].map(() => c.get(['a'], load))), [1, 1, 1]);
  time = 9_999; assert.equal(await c.get(['a'], load), 1);
  time = 10_000; assert.equal(await c.get(['a'], load), 1); // the old answer, while a new one is made
  assert.equal(await c.get(['a'], load), 2);
  time = 60_000; assert.equal(await c.get(['a'], load), 3); // too old to give out, so it waits
  await assert.rejects(c.get(['b'], async () => { throw new Error('down'); }), /down/);
  assert.equal(await c.get(['b'], async () => 'up'), 'up');
  time = 75_000; assert.equal(await c.get(['b'], async () => { throw new Error('down'); }), 'up'); // down, but there's an old answer
  assert.equal(await c.get(['b'], async () => undefined), 'up');
  assert.notEqual(await c.get(['x', 'yz'], async () => 1), await c.get(['xy', 'z'], async () => 2)); // keys don't run together
  const d = new Remember(10, 0, 10, () => time);
  let let1;
  const slow = d.get(['k'], () => new Promise((ok) => { let1 = ok; }));
  d.forget(['k']);
  let1('before the change');
  await slow;
  assert.equal(await d.get(['k'], async () => 'after'), 'after');
  const e = new Remember(10, 10, 2, () => time);
  let n = 0;
  for (const k of ['1', '2', '3', '1']) await e.get([k], async () => ++n);
  assert.equal(n, 4); // it holds two, so the first was let go
});

const pages = readFileSync(join(guides, 'accessibility-fixes.md'), 'utf8');
assert.equal((pages.match(/```ts\n\/\/ /g) ?? []).length, 3);
assert.equal(Object.keys(blocks).length, 10);
console.log(`${ran} blocks work`);
