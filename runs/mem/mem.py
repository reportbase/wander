"""MEM run 1: the members do not matter to the read (plans/mem-plan.md). Bands from runs/mem/bands.json, sized first."""
import numpy as np, json, math, os
from bands import edges, KS
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'bands.json')))
N, LIM = 1_000_000, 1.25
rng = np.random.default_rng(2026_12_21)
def stats(s):
    out = {}
    for K in KS:
        c = np.bincount(np.searchsorted(edges(K), s), minlength=K) / len(s)
        out['K%d' % K] = float(np.max(np.abs(c * K - 1)))
    out['median'] = abs(float(np.median(s)) - 1)
    return out
kills, near, lines = [], [], []
def judge(tag, st, band):
    for k, v in st.items():
        r = v / band[k]
        if r > LIM: kills.append('%s %s %.5f > %.2f x band %.5f' % (tag, k, v, LIM, band[k]))
        elif r > 1: near.append('%s %s %.5f, %.2f of band' % (tag, k, v, r))
    return max(st[k] / band[k] for k in st)
p = lambda *a: lines.append(' '.join(str(x) for x in a))
p('S1 the pair read whole, N = %d (statistic / band, the largest over K and the median)' % N)
c1, c3 = {}, {}
for n in range(2, 9):
    x = np.abs(rng.standard_normal((N, n)))
    s = x[:, 1] / x[:, 0]
    st = stats(s); w = judge('n=%d whole' % n, st, B['whole'])
    p('  n=%d  median b/a %.5f  ' % (n, np.median(s)) + '  '.join('%s %.5f' % (k, st[k]) for k in st if k != 'median') + '  worst %.2f of band' % w)
    if n >= 3:
        sh = x[:, 2] / x.sum(1); q = np.quantile(sh, [1 / 3, 2 / 3]); part = np.searchsorted(q, sh)
        ws = []
        for t in range(3):
            stt = stats(s[part == t]); ws.append(judge('n=%d third %d' % (n, t + 1), stt, B['third']))
        p('        S2 by the third member\'s share, worst of each third: ' + ', '.join('%.2f' % v for v in ws))
    c1[n] = float((x[:, 0] > x[:, 1:].max(1)).mean())
    c3[n] = float(np.median(x[:, 0] / x.sum(1)))
p('C1 one member the greatest (predicted 1/n, within five standard errors)')
for n in range(2, 9):
    se = math.sqrt((1 / n) * (1 - 1 / n) / N); ok = abs(c1[n] - 1 / n) <= 5 * se
    if not ok: kills.append('C1 n=%d %.5f against %.5f' % (n, c1[n], 1 / n))
    p('  n=%d  %.5f  1/n %.5f  %s' % (n, c1[n], 1 / n, 'ok' if ok else 'MISS'))
if len(set(round(v, 2) for v in c1.values())) == 1: kills.append('C1 the same for every n')
p('C2 the total, 2π^(n/2)/Γ(n/2)/2ⁿ, by a million places even on the shares (within 0.5%)')
for n in range(2, 9):
    y = rng.dirichlet(np.ones(n), N); est = float(np.mean(np.linalg.norm(y, axis=1) ** (-n))) / math.factorial(n - 1)
    ex = 2 * math.pi ** (n / 2) / math.gamma(n / 2) / 2 ** n; ok = abs(est / ex - 1) <= 0.005
    if not ok: kills.append('C2 n=%d %.5f against %.5f' % (n, est, ex))
    p('  n=%d  %.5f  exact %.5f  off %+.3f%%  %s' % (n, est, ex, 100 * (est / ex - 1), 'ok' if ok else 'MISS'))
p('C3 the median of one member\'s share x1/Σx (predicted to fall with n)')
p('  ' + '  '.join('n=%d %.4f' % (n, c3[n]) for n in range(2, 9)))
if not all(c3[n + 1] < c3[n] for n in range(2, 8)): kills.append('C3 does not fall')
p('Between 1 and 1.25 of a band (reported, not counted): ' + (('; '.join(near)) if near else 'none'))
p('Verdict: ' + ('KILLED: ' + '; '.join(kills) if kills else 'not killed'))
print('\n'.join(lines))
