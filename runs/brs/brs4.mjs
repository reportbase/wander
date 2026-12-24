// BRS run 4: why the half's excursions are short (plans/brs-plan.md; predictions committed first, e68b2f9).
// Run 3's set (KSW run 4's mark, a share f of the next read about its pivot). Per excursion, from the act leaving the
// floor to the act back at it: the first slot kept, counted outward from the corner; the thumb's growth on it,
// log10 |mid|; the height reached above the floor in decades; the length in acts.
// Run from the repo root: node runs/brs/brs4.mjs > runs/brs/run4.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8771);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8771/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const KS = [8, 16, 32, 64, 128], FS = [1 / 64, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 1 / 2], SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ KS, FS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip'; $('written').checked = false;
  const out = [];
  for (const K of KS) for (const f of FS) for (const seed of SEEDS) {
    SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); reset(); T = 0;
    const c = Math.tan(Math.PI * f / 2), q = K / 4;     // q slots a side inside the corner, q outside
    let atFloor = 0, wasFloor = false, cur = null; const exc = [];
    for (let n = 0; n < N; n++) {
      anim = null; pending = null; read();
      const j = pick(); write(j);
      const [, , mid] = slotSlopes(pending.j), p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, H * Math.abs(mid)));
      const a = p1 - c * H1, bb = p1 + c * H1, v = paintMean(a, bb);
      if (v) marks.push({ a, b: bb, v, act: acts });
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      const fl = H <= 1.0000001e-6;
      if (wasFloor && !fl) {                            // leaving the floor: the slot kept, counted out from the corner
        const h = K / 2, side = j >= h ? j - h : h - 1 - j;   // 0 at home … h − 1 at the horizon, on its side
        cur = { out: side - q + 1, step: Math.log10(Math.abs(mid)), height: Math.log10(H / 1e-6), len: 0 };
      }
      if (cur) { if (fl) { exc.push(cur); cur = null; } else { cur.len++; cur.height = Math.max(cur.height, Math.log10(H / 1e-6)); } }
      if (fl) atFloor++; wasFloor = fl;
    }
    out.push({ K, f, seed, atFloor, exc });
  }
  return out;
}, { KS, FS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const med = xs => { const s = [...xs].sort((x, y) => x - y); return s.length ? s[(s.length - 1) >> 1] : null; };
const all = (K, f) => res.filter(r => r.K === K && r.f === f).flatMap(r => r.exc);
const fn = f => `1/${Math.round(1 / f)}`;
const show = (title, g, d) => { console.log(`\n${title}`); console.log('K      ' + FS.map(f => fn(f).padEnd(10)).join(''));
  for (const K of KS) console.log(String(K).padEnd(7) + FS.map(f => { const e = all(K, f); const m = e.length ? g(e) : null; return (m === null ? '–' : m.toFixed(d)).padEnd(10); }).join('')); };
console.log('BRS run 4: excursions above the floor, pooled over five streams; 2,000 acts; the mark a share f of the next read');
show('excursions', e => e.length, 0);
show('median first step, log10 |mid| of the slot kept on leaving', e => med(e.map(x => x.step)), 3);
show('share leaving by the first slot past the corner', e => e.filter(x => x.out === 1).length / e.length, 3);
show('median first slot, counted out from the corner', e => med(e.map(x => x.out)), 0);
show('median height above the floor, decades', e => med(e.map(x => x.height)), 3);
show('median length, acts', e => med(e.map(x => x.len)), 0);
show('mean length, acts', e => e.reduce((s, x) => s + x.len, 0) / e.length, 1);
const rank = xs => { const s = xs.map((x, i) => [x, i]).sort((a, c) => a[0] - c[0]); const rk = new Array(xs.length);
  for (let i = 0; i < s.length;) { let j = i; while (j + 1 < s.length && s[j + 1][0] === s[i][0]) j++; for (let k = i; k <= j; k++) rk[s[k][1]] = (i + j) / 2; i = j + 1; } return rk; };
const pear = (x, y) => { const n = x.length, mx = x.reduce((a, c) => a + c) / n, my = y.reduce((a, c) => a + c) / n;
  let a = 0, bx = 0, by = 0; for (let i = 0; i < n; i++) { a += (x[i] - mx) * (y[i] - my); bx += (x[i] - mx) ** 2; by += (y[i] - my) ** 2; } return a / Math.sqrt(bx * by); };
const sp = {}; for (const K of KS) { const e = FS.flatMap(f => all(K, f)); sp[K] = pear(rank(e.map(x => x.height)), rank(e.map(x => x.len))); }
console.log('\nSpearman, length against height, all shares: ' + KS.map(K => `K ${K} ${sp[K].toFixed(3)}`).join(', '));
const K4 = [16, 32, 64, 128], g = (K, f, h) => h(all(K, f));
const v = {};
v.E1 = K4.every(K => g(K, 1 / 2, e => med(e.map(x => x.step))) < g(K, 1 / 4, e => med(e.map(x => x.step))));
v.E2 = K4.every(K => g(K, 1 / 2, e => med(e.map(x => x.height))) < g(K, 1 / 4, e => med(e.map(x => x.height))));
v.E3 = K4.every(K => g(K, 1 / 2, e => e.filter(x => x.out === 1).length / e.length) >= 0.5 && g(K, 1 / 4, e => e.filter(x => x.out === 1).length / e.length) < 1 / 3);
v.E4 = K4.every(K => sp[K] >= 0.6);
console.log(`floor check (K 16, 1/4): ${res.filter(r => r.K === 16 && r.f === 0.25).map(r => r.atFloor).join(' ')}; page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/brs/run4.json'), JSON.stringify(res.map(r => ({ K: r.K, f: r.f, seed: r.seed, atFloor: r.atFloor, exc: r.exc }))));
await b.close(); srv.close();
