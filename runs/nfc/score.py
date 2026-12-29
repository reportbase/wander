"""NFC run 2 scored against plans/nfc-plan.md, P2 to P4. Written before the simulation's output was read.

The border for each q: d(T) = m_q(L=64) - m_q(L=32); the first heat, going up, at which d turns from >= 0 to < 0 and
stays < 0 at the next heat, the crossing put in by a straight line between the two heats. The same for each half of the
measured stretch. s* is s at L = 64 at the border, by a straight line.
"""
import json, sys
import numpy as np

QS = (6, 8, 10, 12)
out, rows, fails = [], [], []


def border(T, d):
    for i in range(len(T) - 2):
        if d[i] >= 0 and d[i + 1] < 0 and d[i + 2] < 0:
            return T[i] + (T[i + 1] - T[i]) * d[i] / (d[i] - d[i + 1])
    return None


for q in QS:
    D = json.load(open(f'runs/nfc/clock_q{q}.json'))
    T = np.array(D['heats'])
    get = lambda L, key, j=None: np.array([(p[key] if j is None else p[key][j]) for p in D['points'] if p['L'] == L])
    m32, m64 = get(32, 'mq'), get(64, 'mq')
    b = border(T, m64 - m32)
    bh = [border(T, get(64, 'mq_halves', j) - get(32, 'mq_halves', j)) for j in (0, 1)]
    s64 = get(64, 's')
    told = b is not None and None not in bh and abs(bh[0] - bh[1]) <= 0.10 * b
    ss = float(np.interp(b, T, s64)) if b is not None else None
    rows.append((q, b, bh, ss, told))
    print(f'q={q:2d}  border T={b if b is None else round(b, 4)}  halves={bh}  8pi/q^2={8 * np.pi / q**2:.4f}  '
          f's*={ss if ss is None else round(ss, 4)}  told={told}')
    for i, t in enumerate(T):
        print(f'      T={t:.4f}  m16={get(16, "mq")[i]:+.4f} m32={m32[i]:+.4f} m64={m64[i]:+.4f}  s64={s64[i]:.4f}')

good = [r for r in rows if r[4]]
print()
if len(rows) - len(good) >= 2:
    print('RUN 2 NOT TOLD: no border told for two or more q'); sys.exit(2)
ok = True
for q, b, _, ss, told in good:
    if q >= 8:
        r = b / (8 * np.pi / q**2)
        p2 = abs(r - 1) <= 0.25
        ok &= p2
        print(f'P2 q={q}: border / (8 pi/q^2) = {r:.3f}  {"held" if p2 else "FAILED"}')
lq, ls = np.log([r[0] for r in good]), np.log([r[3] for r in good])
slope = np.polyfit(ls, lq, 1)[0]
p3 = abs(slope + 1) <= 0.15 and abs(slope + 0.5) > 0.15 and abs(slope + 1 / 3) > 0.15
print(f'P3 slope of ln q against ln s* = {slope:.3f}  {"held" if p3 else "FAILED"}')
for q, b, _, ss, told in good:
    p4 = 2.5 <= q * ss <= 6
    print(f'P4 q={q}: q*s* = {q * ss:.3f}  {"held" if p4 else "FAILED"}   '
          f'hypothesis, sigma = s*: K = {np.pi / np.sqrt(8 * ss):.2f};  as an amount: K = {(np.pi**3 / 32 / ss)**(1/3):.2f};  '
          f'sigma = s*^2 re-read: K = {np.pi / np.sqrt(8) / ss:.2f}')
    ok &= p4
ok &= p3
print('ALL HELD' if ok else 'SOME FAILED')
sys.exit(0 if ok else 1)
