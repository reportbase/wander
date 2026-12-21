"""MEM run 2: S2' (plans/mem-plan.md). The pair read with the places split by the third member's part of the
direction, x3/|x|, |x| the root of the sum of squares. Same bands as run 1, sized first."""
import numpy as np, json, os
from bands import edges, KS
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'bands.json')))['third']
N, LIM = 1_000_000, 1.25
rng = np.random.default_rng(2026_12_22)
kills, near = [], []
for n in range(3, 9):
    x = np.abs(rng.standard_normal((N, n))); s = x[:, 1] / x[:, 0]
    d = x[:, 2] / np.linalg.norm(x, axis=1); part = np.searchsorted(np.quantile(d, [1 / 3, 2 / 3]), d)
    ws = []
    for t in range(3):
        st = s[part == t]; out = {}
        for K in KS:
            c = np.bincount(np.searchsorted(edges(K), st), minlength=K) / len(st)
            out['K%d' % K] = float(np.max(np.abs(c * K - 1)))
        out['median'] = abs(float(np.median(st)) - 1)
        for k, v in out.items():
            r = v / B[k]
            if r > LIM: kills.append('n=%d third %d %s %.5f, %.2f of band' % (n, t + 1, k, v, r))
            elif r > 1: near.append('n=%d third %d %s %.2f of band' % (n, t + 1, k, r))
        ws.append(max(out[k] / B[k] for k in out))
    print("n=%d  S2' worst of each third, as a share of its band: %s" % (n, ', '.join('%.2f' % w for w in ws)))
print('Between 1 and 1.25 of a band (reported, not counted): ' + ('; '.join(near) if near else 'none'))
print('Verdict: ' + ('KILLED: ' + '; '.join(kills) if kills else 'not killed'))
