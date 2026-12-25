// swing-byte.html's reader against this folder's, on the two measured swings the page carries (plans/swing-byte.md, "A measured swing").
//     node runs/swb/page-check.mjs OUT.json          (OUT.json from page.py; needs playwright and nothing served)
// The page has only the crossing times, so it is held to the run's reader on those.  Beside it is the miss with the recording itself read, which
// a camera's rough times make a little different.  A time is kept to a hundredth of a millisecond, so a read at home's very edge can go either way.
import { createRequire } from 'module'; import { readFileSync } from 'fs'; import { fileURLToPath } from 'url';
const { chromium } = createRequire(import.meta.url)('playwright'), want = JSON.parse(readFileSync(process.argv[2])), b = await chromium.launch(), p = await b.newPage(), bad = [];
p.on('pageerror', e => bad.push(e.message)); await p.route(/^https?:/, r => r.abort()); await p.goto('file://' + fileURLToPath(new URL('../../swing-byte.html', import.meta.url)) + '?go=0');
const got = await p.evaluate(want => { const o = []; for (const name in want) ['last', 'sides', 'change'].forEach((pace, k) => ['kept', 'even'].forEach((mode, j) => { __byte.take(name, pace); __byte.wait(mode); let n = 0, most = 0;
  const miss = [[], [], []], med = v => v.sort((x, y) => x - y)[v.length >> 1] * 512, off = (x, y) => Math.abs(x - y - Math.round(x - y));
  for (const r of want[name]) { const s = __byte.eight(r[0], r[1], true), g = (s.lo + s.hi) / 2, d = off(g, r[2 + 2 * k + j]); if (d * 512 > 0.05) { n++; most = Math.max(most, d * 512); } miss[0].push(off(g, r[1])); miss[1].push(off(r[2 + 2 * k + j], r[1])); miss[2].push(off(r[8 + 2 * k + j], r[1])); }
  o.push([name, pace, mode, want[name].length, n, most, med(miss[0]), med(miss[1]), med(miss[2])]); })); return o; }, want);
for (const r of got) console.log(`${r[0].padEnd(7)} ${r[1].padEnd(7)} ${r[2].padEnd(5)} bytes ${r[3]}   named otherwise ${String(r[4]).padStart(3)}, by ${r[5].toFixed(1).padStart(4)} places at most   the middle miss ${r[6].toFixed(1)} here, ${r[7].toFixed(1)} by the run's, ${r[8].toFixed(1)} with the recording read`);
console.log(bad.length ? 'ERRORS ' + bad.join('; ') : 'no errors'); await b.close();
