// The same three weights on plate.html's plate, come to by different ways, each stop held until it is at rest: does the plate
// rest at the same place, and does it lie the same way round?  The page's own rolling, taken from the page.  Made for essay 70.
//   node runs/nexus-facts/ways.cjs > runs/nexus-facts/ways.txt
const fs = require('fs'), path = require('path');
let s = fs.readFileSync(path.join(__dirname, '../../plate.html'), 'utf8');
s = s.slice(s.indexOf('var R = 1.5'), s.indexOf('var one = body()')).replace(/var calm = .*\n/, '').replace(/var \$ = function \(id\).*?; \},/, 'var ');
const P = new Function(s + ';return {body,step,loads,shares,DT,K};')(), deg = 180 / Math.PI, end = [2, 6, 4];
const A = [9, 1, 1], B = [1, 9, 1], C = [1, 1, 9], round = [A, B, C], back = [C, B, A];
[['straight there', []], ['by a', [A]], ['by c', [C]], ['once round, a b c', round], ['once round, c b a', back],
 ['three times round, a b c', [...round, ...round, ...round]], ['three times round, c b a', [...back, ...back, ...back]]].forEach(([name, way]) => {
  const q = P.body(); [...way, end].forEach(m => { const L = P.loads(m); for (let i = 0; i < 14 / P.DT; i++) P.step(q, L, P.DT, P.K); });
  console.log(name.padEnd(26), 'rests at', P.shares(q.c).map(v => (12 * v).toFixed(6)).join(' : '), ' tilted', (Math.acos(q.e[2][2]) * deg).toFixed(1), ' turned', (Math.atan2(q.e[0][1], q.e[0][0]) * deg).toFixed(1)); });
