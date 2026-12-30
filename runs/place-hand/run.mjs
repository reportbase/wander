// How much a hand's error spoils the aid that places the white (plans/place-hand.md). Drives the games page's own finder.
//   PAGE=games.html GAMES=games-checkout LIBS_DIR=node_modules node runs/place-hand/run.mjs made SEED TABLES
//   … node runs/place-hand/run.mjs nine,eight,one,bank,straight,carom SEED TABLES
import { createRequire } from 'node:module';
import { createServer } from 'node:http';
import { readFile, writeFile } from 'node:fs/promises';
import { extname, join, normalize, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = process.env.GAMES || '/home/user/games', LIBS = process.env.LIBS_DIR || join(ROOT, 'node_modules');
const require = createRequire(join(ROOT, 'package.json')); const { chromium } = require('playwright');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm', '.json': 'application/json' };
const server = createServer(async (req, res) => {
  const p = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)).replace(/^([/\\])+/, '');
  try { const body = await readFile(p==='games.html'?process.env.PAGE:join(ROOT, p || 'index.html')); res.writeHead(200, { 'Content-Type': TYPES[extname(p)] || 'application/octet-stream' }); res.end(body); }
  catch { res.writeHead(404); res.end('nf'); } });
await new Promise(ok => server.listen(0, '127.0.0.1', ok));
const browser = await chromium.launch(), page = await browser.newPage();
await page.route(u => !/^https?:\/\/(127\.0\.0\.1|localhost)[:/]/.test(u.href) && !/^(data|blob):/.test(u.href), async r => { try { await r.fulfill({ response: await r.fetch({ timeout: 20000 }) }); } catch { try { await r.abort(); } catch {} } });
await page.route(/three\.module\.min\.js/, async r => r.fulfill({ contentType: 'text/javascript', body: await readFile(join(LIBS, 'three/build/three.module.js')) }));
await page.route(/chess\.js@1\.4\.0\/\+esm/, async r => r.fulfill({ contentType: 'text/javascript', body: await readFile(join(LIBS, 'chess.js/dist/esm/chess.js')) }));
page.on('pageerror', e => console.log('page error', e.message));
await page.goto(`http://127.0.0.1:${server.address().port}/games.html`, { waitUntil: 'domcontentloaded', timeout: 120000 });
await page.waitForFunction(() => Array.isArray(window.FIELD_APPS) && window.FIELD_APPS.some(a => a.id === 'trickshots'), null, { timeout: 120000 });

const [,, WHAT, SEED, N] = process.argv, out = [];
for (const KEY of WHAT.split(',')) out.push(...await page.evaluate(([KEY, SEED, N]) => {
  const D = window.FIELD_APPS.find(a => a.id === (KEY === 'made' ? 'trickshots' : 'nineball'))._debug, R = 0.45, rows = [];
  let sd = SEED * 7919 + 13; const rnd = () => { sd = (sd + 0x6D2B79F5) | 0; let t = Math.imul(sd ^ sd >>> 15, 1 | sd); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, r = () => rnd() * 2 - 1, bell = () => Math.sqrt(-2 * Math.log(rnd() || 1e-9)) * Math.cos(2 * Math.PI * rnd());
  const HANDS = { fine: [0.15, 0.02, 0.02], fair: [0.4, 0.05, 0.05], loose: [0.8, 0.1, 0.1], aim: [0.4, 0, 0], power: [0, 0.05, 0], height: [0, 0, 0.05] };
  const m = KEY === 'made' ? null : D.MATCH[KEY], sim = m ? m.sim : D.simulate, b = (n, x, z) => ({ n, x, z, y: 0, vx: 0, vz: 0, vy: 0, wx: 0, wy: 0, wz: 0, r: R, m: 1, sunk: false, cue: !n, off: false });
  if (m) window.setFieldApp(m.app);
  for (let k = 0; k < N; k++){
    let B, ang, g = null;
    if (!m){ const W = [r() * 8.5, r() * 4], P = [[-9.5, -4.875], [0, -4.875], [9.5, -4.875], [-9.5, 4.875], [0, 4.875], [9.5, 4.875]][k % 6], nb = 1 + (k >> 1) % 4; B = [b(0, ...W)]; let i = 0;
      while (B.length <= nb && i++ < 200){ const q = [r() * 9, r() * 4]; if (B.every(o => Math.hypot(o.x - q[0], o.z - q[1]) > 1.2)) B.push(b(B.length, ...q)); }
      const T = [B[1].x, B[1].z], l = Math.hypot(P[0] - T[0], P[1] - T[1]), G = [T[0] - 2 * R * (P[0] - T[0]) / l, T[1] - 2 * R * (P[1] - T[1]) / l];
      if (((G[0] - W[0]) * (P[0] - T[0]) + (G[1] - W[1]) * (P[1] - T[1])) / l / Math.hypot(G[0] - W[0], G[1] - W[1]) < 0.3) continue; ang = Math.atan2(G[1] - W[1], G[0] - W[0]); }
    else { g = D.matchAuto(KEY, 3000 + SEED * 100 + k, 3, 3, 2 + k % 5); if (g.nine.over) continue; g.nine.turn = 0; g.nine.hand = false; g.tip = { x: 0, y: 0 }; g.elev = 0; g.chalk = true; B = g.balls;
      const pl = m.planGen({ ...g, balls: B.map(o => ({ ...o })), nine: { ...g.nine } }, 4); let q; do q = pl.next(); while (!q.done); ang = q.value.a; }
    const fly = (a, p, y) => { const st = D.strikeOf(a, 0, y, p, undefined, 0); return sim(B, st.u, st.speed, st.w, st.vy); }, white = s => s && s.final.find(o => o.cue && !o.sunk);
    const p0 = 6 + rnd() * 28, y0 = -0.5 + rnd(), s0 = fly(ang, p0, y0), w0 = white(s0); if (!w0 || (g && D.placeWorth(g, s0) === Infinity)) continue;
    const at = { x: w0.x, z: w0.z }, gen = D.placeGen(B, { ang, x: 0, elev: 0, chalk: true }, at, sim, g ? s => D.placeWorth(g, s) : null); let q; do q = gen.next(); while (!q.done); const v = q.value;
    const s = v && fly(ang, v.p, v.y), h = s && s.contacts.find(c => c.a === 0 || c.b === 0), n = s ? s.cushions.filter(c => c.n === 0 && (!h || c.t > h.t)).length : 0;
    const row = { key: KEY, reach: !!v && v.off <= 2 * R, kind: s && s.contacts.filter(c => c.a === 0 || c.b === 0).length > 1 ? 'ball' : n > 1 ? 'two' : n ? 'one' : 'none', aid: {}, chance: {} }; rows.push(row);
    if (!row.reach) continue;
    const pot = s => (g ? D.placeWorth(g, s) === 0 : s.sunk.some(o => o.n === 1 && o.pocket >= 0)) ? 1 : 0; row.pot = pot(s);
    for (const [name, e] of Object.entries(HANDS)){ const c = { aid: [0, 0, 0, 0], chance: [0, 0, 0, 0] };
      for (let j = 0; j < 12; j++){ const z = [bell(), bell(), bell()]; for (const [who, p, y] of [['aid', v.p, v.y], ['chance', p0, y0]]){ if (who === 'chance' && !/^f|^l/.test(name)) continue;
        const s = fly(ang + z[0] * e[0] * D.D, p * (1 + z[1] * e[1]), y + z[2] * e[2]), w = white(s), off = w ? Math.hypot(w.x - at.x, w.z - at.z) : 1e9;
        c[who][0]++; if (off <= 2 * R) c[who][1]++; if (off <= 4 * R) c[who][2]++; if (s && pot(s)) c[who][3]++; } }
      row.aid[name] = c.aid; row.chance[name] = c.chance; }
  }
  return rows; }, [KEY, +SEED, +N]));
console.log(JSON.stringify(out));
await browser.close(); server.close();
