// BRS run 1: why the browse rests (plans/brs-plan.md; predictions committed first, 55d2f4a).
// Runs browse-cycle.html's own code headless, as KSW does: K = 8 … 128, KSW's five streams, three writes (not written,
// its own slot, a quarter of the next read), 2,000 acts from the start, the stream not changing. Per act: at the floor
// or not, the slot kept, the read's correlation with the last read.
// Run from the repo root: node runs/brs/brs.mjs > runs/brs/run1.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8768);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8768/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const KS = [8, 16, 32, 64, 128], SEEDS = [0, 1, 2, 3, 4], WS = ['none', 'slot', 'quarter'], N = 2000;
const res = await pg.evaluate(({ KS, SEEDS, WS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip';
  const corr = (x, y) => { const n = x.length; let mx = 0, my = 0; for (let i = 0; i < n; i++) { mx += x[i]; my += y[i]; } mx /= n; my /= n;
    let sxy = 0, sxx = 0, syy = 0; for (let i = 0; i < n; i++) { const a = x[i] - mx, c = y[i] - my; sxy += a * c; sxx += a * a; syy += c * c; }
    return sxx > 0 && syy > 0 ? sxy / Math.sqrt(sxx * syy) : (sxx === 0 && syy === 0 ? 1 : 0); };
  const out = [];
  for (const K of KS) for (const seed of SEEDS) for (const W of WS) {
    SC.forEach((c, i) => { const m = i - 12;
      c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); $('written').checked = W !== 'none'; if (W !== 'none') $('mark').value = W;
    reset(); T = 0;
    const js = [], rest = [], cs = []; let last = null;
    for (let n = 0; n < N; n++) {
      anim = null; pending = null; read();
      const h = Float64Array.from(held); cs.push(last ? corr(h, last) : NaN); last = h;
      const j = pick(); write(j); js.push(j);
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      rest.push(H <= 1.0000001e-6);
    }
    let atRest = 0, r1 = 0, r2 = 0, rEither = 0, allEither = 0, cR = 0, nR = 0, cM = 0, nM = 0, mEither = 0, nMov = 0;
    for (let n = 0; n < N; n++) {
      const p1 = n >= 1 && js[n] === js[n - 1], p2 = n >= 2 && js[n] === js[n - 2], e = p1 || p2;
      if (e) allEither++;
      if (rest[n]) { atRest++; if (p1) r1++; if (p2) r2++; if (e) rEither++; if (n >= 1) { cR += cs[n]; nR++; } }
      else { nMov++; if (e) mEither++; if (n >= 1) { cM += cs[n]; nM++; } }
    }
    out.push({ K, seed, W, atRest, r1: atRest ? r1 / atRest : null, r2: atRest ? r2 / atRest : null, rEither: atRest ? rEither / atRest : null,
      allEither: allEither / N, alikeRest: nR ? cR / nR : null, alikeMove: nM ? cM / nM : null, moveEither: nMov ? mEither / nMov : null });
  }
  return out;
}, { KS, SEEDS, WS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const f = (x, d = 3) => x === null ? '–' : x.toFixed(d);
console.log('BRS run 1: per run, 2,000 acts, the stream not changing; at rest = the thumb at the floor (1e-6)');
console.log('K    stream write     at rest  | at rest: period 1  period 2  either  alike | moving: alike  either | all acts either');
for (const r of res) console.log(`${String(r.K).padEnd(5)}${String(r.seed).padEnd(7)}${r.W.padEnd(10)}${String(r.atRest).padStart(7)}  |  ` +
  `${f(r.r1).padStart(9)} ${f(r.r2).padStart(9)} ${f(r.rEither).padStart(7)} ${f(r.alikeRest).padStart(6)} | ${f(r.alikeMove).padStart(13)} ${f(r.moveEither).padStart(6)} | ${f(r.allEither)}`);
const sel = (K, W) => res.filter(r => r.K === K && r.W === W);
const v = {};
v.B1 = KS.every(K => sel(K, 'none').every(r => r.atRest === 0 || r.rEither >= 0.9));
const un = res.filter(r => r.W === 'none' && r.atRest > 0);
v.B2 = un.filter(r => r.r2 > r.r1).length >= 20;
v.B3 = KS.every(K => sel(K, 'none').every(r => r.atRest === 0 || r.alikeRest >= 0.9));
v.B4 = [16, 32, 64, 128].every(K => sel(K, 'quarter').every(r => r.alikeMove === null || (r.alikeMove <= 0.5 && r.moveEither <= 0.3)));
const rank = xs => { const s = xs.map((x, i) => [x, i]).sort((a, c) => a[0] - c[0]); const rk = new Array(xs.length);
  for (let i = 0; i < s.length;) { let j = i; while (j + 1 < s.length && s[j + 1][0] === s[i][0]) j++; for (let k = i; k <= j; k++) rk[s[k][1]] = (i + j) / 2; i = j + 1; } return rk; };
const pear = (x, y) => { const n = x.length, mx = x.reduce((a, c) => a + c) / n, my = y.reduce((a, c) => a + c) / n;
  let a = 0, bx = 0, by = 0; for (let i = 0; i < n; i++) { a += (x[i] - mx) * (y[i] - my); bx += (x[i] - mx) ** 2; by += (y[i] - my) ** 2; } return a / Math.sqrt(bx * by); };
const rho = pear(rank(res.map(r => r.atRest)), rank(res.map(r => r.allEither)));
v.B5 = rho >= 0.8;
const slotRest = res.filter(r => r.W === 'slot' && r.K >= 32 && r.atRest >= 1000);
v.B6 = slotRest.length > 0 && slotRest.every(r => r.rEither >= 0.8);
console.log(`\nSpearman (acts at rest, share of all acts repeating): ${rho.toFixed(3)}; slot runs resting at K >= 32: ${slotRest.length}`);
console.log(`page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/brs/run1.json'), JSON.stringify(res));
await b.close(); srv.close();
