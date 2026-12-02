// Dump draw's PRIMITIVES (the shape library) as outlines, by evaluating the library's own block of draw.html.
// Usage: node runs/chn/library-dump.mjs ../draw/draw.html > runs/chn/library.json
import fs from 'fs';
const src = fs.readFileSync(process.argv[2] || '../draw/draw.html', 'utf8').split('\n');
const start = src.findIndex(l => /^\s*function shiftLoop\(/.test(l));
const end = src.findIndex((l, i) => i > start && /^\s*function newShapePlacement\(/.test(l));
const body = src.slice(start, end).join('\n');
const fn = new Function('const TAU = 2 * Math.PI;\n' + body + '\nreturn PRIMITIVES;');
const P = fn();
const out = [];
for (const s of P) {
  let pts; try { pts = s.loops ? (typeof s.loops === 'function' ? s.loops() : s.loops) : (typeof s.pts === 'function' ? s.pts() : s.pts); } catch (e) { out.push({ key: s.key, error: String(e) }); continue; }
  if (!pts || !pts.length) { out.push({ key: s.key, error: "empty " + typeof s.pts + " " + Object.keys(s).join(",") }); continue; }
  const loops = Array.isArray(pts[0]) ? pts : [pts];
  out.push({ key: s.key, cat: s.cat, round: !!s.round, loops: loops.map(lp => lp.map(p => [p.x, p.y])) });
}
process.stdout.write(JSON.stringify(out));
