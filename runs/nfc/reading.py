"""NFC run 2, a reading WRITTEN AFTER THE RUN, no rescue: the plan's border rule left run 2 not told (score.txt).
Here the border is the first heat, going up, at which m_q(64) - m_q(32) turns from >= 0 to < 0, with no check of the
next heat, for the whole stretch and for each half. s* is s at L = 64 there. A straight line between heats."""
import json
import numpy as np
rows = []
for q in (6, 8, 10, 12):
    D = json.load(open(f'runs/nfc/clock_q{q}.json')); T = np.array(D['heats'])
    g = lambda L, k, j=None: np.array([(p[k] if j is None else p[k][j]) for p in D['points'] if p['L'] == L])
    def first(d):
        i = next(i for i in range(len(d) - 1) if d[i] >= 0 and d[i + 1] < 0)
        return T[i] + (T[i + 1] - T[i]) * d[i] / (d[i] - d[i + 1])
    b = first(g(64, 'mq') - g(32, 'mq')); bh = [first(g(64, 'mq_halves', j) - g(32, 'mq_halves', j)) for j in (0, 1)]
    s = float(np.interp(b, T, g(64, 's'))); rows.append((q, s))
    print(f'q={q:2d} border {b:.4f} halves {bh[0]:.4f} {bh[1]:.4f} (apart {abs(bh[0]-bh[1])/b:.1%})  '
          f'over 8pi/q^2 {b / (8*np.pi/q**2):.3f}  s* {s:.4f}  q*s* {q*s:.3f}  '
          f'hypothesis K: sigma=s* {np.pi/np.sqrt(8*s):.2f}, amount {(np.pi**3/32/s)**(1/3):.2f}, sigma=s*^2 {np.pi/np.sqrt(8)/s:.2f}')
q, s = np.array(rows).T
print(f'slope of ln q against ln s*: {np.polyfit(np.log(s), np.log(q), 1)[0]:.3f}')
