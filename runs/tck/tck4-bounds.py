# TCK run 3: carry tck4.mjs's per-orbit period gains down to each pulsar's own v/c (plans/tck-plan.md, "Run 3").
# Run: node runs/tck/tck4.mjs (writes tck4-out.json), then python3 runs/tck/tck4-bounds.py
import json, math, pathlib
out = json.loads((pathlib.Path(__file__).parent / 'tck4-out.json').read_text())
GMsun, c, day = 1.32712440018e20, 299792458.0, 86400.0
# measured (read after the plan was committed)
SRC = {
  'double': dict(Pb=0.1022515592973 * day, Pdot_int=-1.247752e-12, sig=7.9e-17,
                 src='Kramer et al. 2021 Table IV and eqs (42), (47), (48): Pb_int -1.247752(79)e-12, GR -1.247827e-12, ratio 0.999963(63)'),
  'ht': dict(Pb=0.322997448918 * day, Pdot_int=-2.398e-12, sig=0.004e-12,
             src='Weisberg and Huang 2016: Pb 0.322997448918(3) d, e 0.6171340(4), masses 1.438, 1.390; corrected Pbdot -(2.398 +- 0.004)e-12, ratio to GR 0.9983(16)'),
}
for key, s in SRC.items():
    p = out['psr'][key]['p']; M = (p['mA'] + p['mB']) * GMsun
    a = (M * s['Pb'] ** 2 / (4 * math.pi ** 2)) ** (1 / 3); vc = math.sqrt(M / a) / c
    allow = 3 * s['sig']
    print(f"{p['name']}: a = {a:.4e} m, v/c = sqrt(GM/a)/c = {vc:.5e}; 3-sigma allowance on extra Pbdot {allow:.2e}")
    print(f"  source: {s['src']}")
    for mode in ('carried', 'accel'):
        rs = [r for r in out['psr'][key]['runs'] if r['mode'] == mode]
        ks = [r['mean'] / r['vc'] ** 3 for r in rs]
        # per doubling ratio of the mean gain
        ratios = [rs[i + 1]['mean'] / rs[i]['mean'] for i in range(len(rs) - 1)]
        k = ks[0]   # the slowest run, nearest the pulsar
        pdot = k * vc ** 3          # dP/P per orbit = dP per orbit / P = Pbdot (s/s)
        print(f"  {mode}: coefficient dP/P per orbit / (v/c)^3 = {', '.join(f'{x:.5f}' for x in ks)} (per doubling {', '.join(f'{x:.3f}' for x in ratios)})")
        print(f"    predicted extra Pbdot {pdot:+.3e} s/s = {abs(pdot)/allow:.2e} times the allowance, {abs(pdot/s['Pdot_int']):.2e} times the whole measured decay")
