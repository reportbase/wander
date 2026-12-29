"""NFC run 3 scored against plans/nfc-plan.md, R1 to R4. Written before any run-3 output was read.
d(T) = m_q(64) - m_q(32). A cubic fitted to the four chains' mean d over the ten heats, each heat weighted by one over
the standard error of that mean; the border is its one real root in the window where d goes from positive to negative
(none, or more than one: not told). Each chain alone, fitted with the same weights, gives a border; their standard
deviation is the error. Told: all four chain borders exist and their standard deviation is at most 5% of the border.
s* is the chains' mean L = 64 spread at the border, by a straight line between heats."""
import json, sys
import numpy as np

def border(T, d, w):
    c = np.polyfit(T, d, 3, w=w)
    r = [x.real for x in np.roots(c) if abs(x.imag) < 1e-12 and T[0] <= x.real <= T[-1] and np.polyval(np.polyder(c), x.real) < 0]
    return r[0] if len(r) == 1 else None

rows = []
for q in (6, 8, 10, 12):
    D = json.load(open(f'runs/nfc/clock3_q{q}.json')); T = np.array(D['heats'])
    g = lambda L, k: np.array([p[k] for p in D['points'] if p['L'] == L])      # heats x chains
    d = g(64, 'mq') - g(32, 'mq')
    se = d.std(axis=1, ddof=1) / np.sqrt(d.shape[1]); w = 1 / np.maximum(se, 1e-6)
    b = border(T, d.mean(axis=1), w)
    bc = [border(T, d[:, c], w) for c in range(d.shape[1])]
    told = b is not None and None not in bc and np.std(bc, ddof=1) <= 0.05 * b
    ss = float(np.interp(b, T, g(64, 's').mean(axis=1))) if b is not None else None
    rows.append((q, b, ss, told))
    print(f'q={q:2d} border {b}  chains {bc}  over 8pi/q^2 {b / (8*np.pi/q**2) if b else None}  s* {ss}  '
          f'chain sd {np.std(bc, ddof=1) / b if told or (b and None not in bc) else None}  told={told}')
    for i, t in enumerate(T):
        print(f'      T={t:.5f}  m16={g(16,"mq")[i].mean():+.4f} m32={g(32,"mq")[i].mean():+.4f} m64={g(64,"mq")[i].mean():+.4f}'
              f'  d={d[i].mean():+.4f}±{se[i]:.4f}  s64={g(64,"s")[i].mean():.4f}')
print()
good = [r for r in rows if r[3]]
print(f'R1: told for {len(good)} of 4 q  {"held" if len(good) == 4 else "FAILED"}')
if len(good) < 3:
    print('RUN 3 NOT TOLD: fewer than three q told; nothing scored'); sys.exit(2)
if len(good) < 4:
    print('Run 3 not told (R1 failed for two or more q)' if len(good) <= 2 else 'R2 to R4 scored on the q told')
slope = np.polyfit(np.log([r[2] for r in good]), np.log([r[0] for r in good]), 1)[0]
r2 = abs(slope + 1) <= 0.15 and abs(slope + 0.5) > 0.15 and abs(slope + 1/3) > 0.15
print(f'R2: slope {slope:.3f}  {"held" if r2 else "FAILED"}')
r3 = r4 = True
for q, b, ss, _ in good:
    ks, ka = np.pi / np.sqrt(8 * ss), (np.pi**3 / 32 / ss)**(1/3)
    a3, a4 = 2.5 <= q * ss <= 6, ks < q / 2 and ka < q / 2
    r3 &= a3; r4 &= a4
    print(f'   q={q:2d}  q*s* {q*ss:.3f} ({"held" if a3 else "FAILED"})   hypothesis K: sigma=s* {ks:.2f}, amount {ka:.2f}, '
          f'half of q {q/2:.1f} ({"held" if a4 else "FAILED"})')
print(f'R3 {"held" if r3 else "FAILED"};  R4 {"held" if r4 else "FAILED"}')
sys.exit(0 if (len(good) == 4 and r2 and r3 and r4) else 1)
