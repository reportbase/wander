// RWC run 3, post hoc (after the run, not a prediction): A1 compared at the same number of steps.
// The run's A1 compared 20000 shared steps (round(T/h)) with 19999 per-body ticks (n·h ≤ T): my code.
// This takes rwc3.mjs's own functions, unchanged, and runs the shared leapfrog for the ticks the clocks made.
import { readFileSync } from 'node:fs';
const src = readFileSync(new URL('./rwc3.mjs', import.meta.url), 'utf8');
const body = src.slice(src.indexOf('const TAU'), src.indexOf('// ---------- L:')) +
  src.slice(src.indexOf('// ---------- A:'), src.indexOf('// paired:'));
const { sharedLeapfrog, unpaired, TAU } = new Function(body + '; return { sharedLeapfrog, unpaired, TAU };')();
const h = TAU / 2000, T = 10 * TAU;
let n = 1; while (n * h <= T) n++; const ticks = n - 1;
const sh = sharedLeapfrog(0.5, 0.5, h, ticks * h), up = unpaired(0.5, 0.5, h, h, T);
const same = sh.x.every((v, i) => Object.is(v, up.x[i])) && sh.vh.every((v, i) => Object.is(v, up.vh[i]));
console.log(`ticks ${ticks}; bitwise the same at equal step counts: ${same}`);
for (const m of [[0.25, 0.75]]) {
  const a = sharedLeapfrog(m[0], m[1], h, ticks * h), b = unpaired(m[0], m[1], h, h, T);
  console.log(`masses ${m.join(':')}: bitwise ${a.x.every((v, i) => Object.is(v, b.x[i])) && a.vh.every((v, i) => Object.is(v, b.vh[i]))}`);
}
