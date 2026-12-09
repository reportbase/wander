// PSV: compare before.json and after.json (plan Q4–Q6)
import fs from 'fs';
const A = JSON.parse(fs.readFileSync('runs/psv/before.json')), B = JSON.parse(fs.readFileSync('runs/psv/after.json')), LX = 20 / 0.45 * 0.45;
let q4 = true, q6 = true;
console.log('shot        integrator  max |final moved|/LX   cut equal  |slope - tan(cut)|');
for (let i = 0; i < A.shots.length; i++) {
  const a = A.shots[i], b = B.shots[i]; let worst = 0, sunkDiff = 0;
  for (let k = 0; k < a.final.length; k++) {
    const p = a.final[k], q = b.final[k];
    if ((p[1] === null) !== (q[1] === null)) { sunkDiff++; continue; }
    if (p[1] !== null) worst = Math.max(worst, Math.abs(p[1] - q[1]) / LX, Math.abs(p[2] - q[2]) / LX);
  }
  const cutEq = a.cut === b.cut, sl = b.cut == null ? 0 : Math.abs(b.slope - Math.tan(b.cut * Math.PI / 180)) / Math.max(1, Math.abs(b.slope));
  if (a.id !== 'break' && (worst > 1e-9 || sunkDiff)) q4 = false;
  if (!cutEq || sl > 1e-12) q6 = false;
  console.log(`${a.id.padEnd(11)} ${a.events ? 'events' : 'tick  '}      ${worst.toExponential(2).padStart(9)}${sunkDiff ? ` (+${sunkDiff} sunk/up differ)` : ''}   ${String(cutEq).padEnd(9)}  ${sl.toExponential(1)}`);
}
let q5 = true, worstSpin = 0;
const walk = (x, y, path) => { if (typeof x === 'number') { const r = x === y ? 0 : Math.abs(x - y) / Math.max(Math.abs(x), 1e-300); worstSpin = Math.max(worstSpin, r); if (r > 1e-12) { q5 = false; console.log('  spin check', path, x, y, r.toExponential(2)); } }
  else if (x && typeof x === 'object') for (const k of Object.keys(x)) walk(x[k], y?.[k], path + '.' + k); };
walk(A.spin, B.spin, 'spin');
console.log('\nQ4 non-break shots moved at most 1e-9 of a table length:', q4 ? 'not killed' : 'KILLED');
console.log('Q5 spinChecks unchanged to 1e-12 relative (worst', worstSpin.toExponential(2) + '):', q5 ? 'not killed' : 'KILLED');
console.log('Q6 cut equal bit for bit, slope = tan(cut) to 1e-12:', q6 ? 'not killed' : 'KILLED');
