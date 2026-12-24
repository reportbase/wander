// BRS run 3: how much a write dims the pans (plans/brs-plan.md; predictions committed first, d1a1a1f).
// KSW run 4's set: browse-cycle.html's closed cycle headless with a mark [p1 − c·H1, p1 + c·H1] about the next pivot,
// c = tan(πf/2), a share f of the next read's heat (the writer's conversion, once a run). Each act the next read is
// taken twice, with the last mark and without it: the kept slot's lean each way, and what the mark took from the inner
// pans (slots inside the corners) and the outer pans (outside them), both sides summed.
// Run from the repo root: node runs/brs/brs3.mjs > runs/brs/run3.txt
import { createRequire } from 'module'; const { chromium } = createRequire('/usr/lib/')('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html' : 'text/plain' }); r.end(d); } }); }).listen(8770);
const b = await chromium.launch(); const pg = await b.newPage();
const errs = []; pg.on('pageerror', e => errs.push(String(e)));
await pg.route(/fonts\./, r => r.abort());
await pg.goto('http://localhost:8770/browse-cycle.html?K=16&run=0&change=0'); await pg.waitForTimeout(300);
const t0 = Date.now();
const KS = [8, 16, 32, 64, 128], FS = [1 / 64, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 1 / 2], SEEDS = [0, 1, 2, 3, 4], N = 2000;
const res = await pg.evaluate(({ KS, FS, SEEDS, N }) => {
  running = false; $('change').checked = false; $('flow').checked = false; $('play').value = 'tip'; $('written').checked = false;
  const out = [];
  const pans = () => { let inn = 0, outr = 0; for (let j = 0; j < K; j++) { if (Math.abs(slotSlopes(j)[2]) < 1) inn += held[j]; else outr += held[j]; } return [inn, outr]; };
  const lean = () => { const t = tip(); return Math.abs(slotSlopes(t.j)[2]) < 1; };
  for (const K of KS) for (const f of FS) for (const seed of SEEDS) {
    SC.forEach((c, i) => { const m = i - 12; c.ph = (Math.abs(Math.sin(m * 12.9898 + 1.7 + 7.31 * seed) * 43758.5453) % 1) * 2 * Math.PI; });
    if (![...$('K').options].some(o => +o.value === K)) { const o = document.createElement('option'); o.value = String(K); o.textContent = String(K); $('K').add(o); }
    $('K').value = String(K); reset(); T = 0;
    const c = Math.tan(Math.PI * f / 2);
    let atFloor = 0, flips = 0, cmp = 0, dIn = 0, dOut = 0, nd = 0; const floor = [];
    let lastMark = null;
    for (let n = 0; n < N; n++) {
      anim = null; pending = null;
      if (lastMark) {                                    // the next read without the last mark, then with it
        const i = marks.indexOf(lastMark);
        if (i >= 0) { marks.splice(i, 1); read(); const [i0, o0] = pans(); const in0 = lean();
          marks.splice(i, 0, lastMark); read(); const [i1, o1] = pans(); const in1 = lean();
          cmp++; if (in0 && !in1) flips++; dIn += i0 - i1; dOut += o0 - o1; nd++; }
        else read();
      } else read();
      const j = pick(); write(j);
      const [, , mid] = slotSlopes(pending.j), p1 = p + H * mid, H1 = Math.min(H_MAX, Math.max(H_MIN, H * Math.abs(mid)));
      const a = p1 - c * H1, bb = p1 + c * H1, v = paintMean(a, bb);
      lastMark = null; if (v) { lastMark = { a, b: bb, v, act: acts }; marks.push(lastMark); }
      handover(pending.j); pending = null; p = anim.p1; H = Math.exp(anim.l1); anim = null;
      const fl = H <= 1.0000001e-6; floor.push(fl); if (fl) atFloor++;
    }
    const exc = []; let run = -1;                        // stays above the floor begun on leaving it
    for (let n = 0; n < N; n++) { if (floor[n]) { if (run > 0) exc.push(run); run = 0; } else if (run >= 0) run++; }
    out.push({ K, f, seed, atFloor, flip: cmp ? flips / cmp : 0, dIn: nd ? dIn / nd : 0, dOut: nd ? dOut / nd : 0,
      exc: exc.length ? exc.reduce((x, y) => x + y) / exc.length : null, nExc: exc.length });
  }
  return out;
}, { KS, FS, SEEDS, N });
const secs = ((Date.now() - t0) / 1000).toFixed(0);
const med = xs => { const s = xs.filter(x => x !== null).sort((x, y) => x - y); return s.length ? s[(s.length - 1) >> 1] : null; };
const cell = (K, f, k) => res.filter(r => r.K === K && r.f === f).map(r => r[k]);
const fn = f => `1/${Math.round(1 / f)}`;
const show = (title, k, d) => { console.log(`\n${title}`); console.log('K      ' + FS.map(f => fn(f).padEnd(10)).join(''));
  for (const K of KS) console.log(String(K).padEnd(7) + FS.map(f => { const m = med(cell(K, f, k)); return (m === null ? '–' : m.toFixed(d)).padEnd(10); }).join('')); };
console.log('BRS run 3: medians over five streams; 2,000 acts; the mark a share f of the next read about its pivot');
show('acts at the floor', 'atFloor', 0);
show('flip: next kept slot inward without the mark, outward with it (share of acts)', 'flip', 3);
show('the mark\'s take from the inner pans (sum of slot means)', 'dIn', 4);
show('the mark\'s take from the outer pans', 'dOut', 4);
show('mean excursion above the floor, acts', 'exc', 1);
show('excursions in 2,000 acts', 'nExc', 0);
const rank = xs => { const s = xs.map((x, i) => [x, i]).sort((a, c) => a[0] - c[0]); const rk = new Array(xs.length);
  for (let i = 0; i < s.length;) { let j = i; while (j + 1 < s.length && s[j + 1][0] === s[i][0]) j++; for (let k = i; k <= j; k++) rk[s[k][1]] = (i + j) / 2; i = j + 1; } return rk; };
const pear = (x, y) => { const n = x.length, mx = x.reduce((a, c) => a + c) / n, my = y.reduce((a, c) => a + c) / n;
  let a = 0, bx = 0, by = 0; for (let i = 0; i < n; i++) { a += (x[i] - mx) * (y[i] - my); bx += (x[i] - mx) ** 2; by += (y[i] - my) ** 2; } return a / Math.sqrt(bx * by); };
const rho = pear(rank(res.map(r => r.atFloor)), rank(res.map(r => r.flip)));
const ratio = res.map(r => r.dIn !== 0 ? r.dOut / r.dIn : 0);
const v = {};
v.D1 = KS.every(K => FS.slice(1).every((f, i) => med(cell(K, f, 'flip')) > med(cell(K, FS[i], 'flip'))));
v.D2 = rho <= -0.7;
v.D3 = [16, 32, 64, 128].every(K => { const a = med(cell(K, 1 / 2, 'exc')), q = med(cell(K, 1 / 4, 'exc')); return a !== null && q !== null && a < q; });
v.D4 = ratio.every(x => Math.abs(x) <= 0.2);
console.log(`\nSpearman (acts at the floor, flip): ${rho.toFixed(3)}; outer take / inner take, every run: ${Math.min(...ratio).toFixed(3)} to ${Math.max(...ratio).toFixed(3)}`);
console.log(`page errors: ${errs.length ? errs.join('; ') : 'none'}`);
console.log('\nverdict: ' + Object.entries(v).map(([k, x]) => `${k} ${x ? 'held' : 'killed'}`).join(', ') + `; ${secs} s`);
fs.writeFileSync(path.join(root, 'runs/brs/run3.json'), JSON.stringify(res));
await b.close(); srv.close();
