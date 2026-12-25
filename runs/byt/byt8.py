"""BYT run 8: does the field step with the rate as a walk would? (plans/byt-plan.md, run 8 plan)

Run 6's data and treatment (run 5's files, each station over its longest clean stretch, flagged and bad values filled
from the one before) and, beside the field, a walk with the field's own steps: its one-second steps in u shuffled
(seed 7) and summed from the stretch's first value. Each read at one act in 1, 2, 3, 5, 10, 20 and 30 seconds, run 2's
cycle; for each, the mean depth over the second half, each act's depth held for its k seconds, and the least-squares
slope of that mean on log10 of the rate. <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked against
runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt8.py <dir>
"""
import sys, os, math, hashlib, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs5.sha256'))}
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
W = lambda n: (1 - Jf(2.0 ** n)) / Jf(2.0 ** n)  # holds to win one unit of credit at depth n
DAY = 86400; LEVELS = range(8, 14); AFTER = 60 * DAY; NDAYS = 366
LAST = {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

def load(s):
    F = []
    for m in range(1, 13):
        for h in ('abc' if LAST[m] == 31 else 'ab'):
            name = f'{s}/2024-{m:02d}-{h}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
            assert hashlib.sha256(raw).hexdigest() == SHA[name], name
            lines = raw.decode().splitlines(); hd = [l for l in lines if l.startswith('DATE')][0].split()
            col = hd.index(s + 'F'); F += [float(l.split()[col]) for l in lines if l.startswith('2024')]
    F = np.array(F); assert F.size == NDAYS * DAY, (s, F.size); bad = F > 99990
    odd = ~bad & (np.abs(F - np.median(F[~bad])) > 1000); bad = bad | odd
    e = np.diff(np.r_[0, bad.astype(int), 0]); b0 = np.nonzero(e == 1)[0]; e0 = np.nonzero(e == -1)[0]
    cut = [x for i in np.nonzero(e0 - b0 > DAY)[0] for x in (b0[i], e0[i])]; cut = [0] + cut + [F.size]
    a, z = max(((cut[k], cut[k + 1]) for k in range(0, len(cut), 2)), key=lambda q: q[1] - q[0])
    F = F[a:z].copy(); bad = bad[a:z]; idx = np.nonzero(bad)[0]; good = np.nonzero(~bad)[0]
    for i in idx: F[i] = F[i - 1] if i else F[good[0]]
    longest = int(max((e0 - b0)[(b0 >= a) & (e0 <= z)], default=0))
    return F, int(bad.sum()), longest, a, z

def exit_time(u, s, w):  # acts to leave a slot of width w about u[s], or None if it never does
    L = 256
    while True:
        seg = u[s + 1:s + 1 + L]; hit = np.nonzero(np.abs(seg - u[s]) > w / 2)[0]
        if hit.size: return int(hit[0]) + 1
        if s + 1 + L >= u.size: return None
        L *= 4

def cycle(u):  # run 2's cycle: NTS run 2's moved-pivot cycle, depth each act
    N = u.size; n = 0; p = 0.5; d = 0.0; dep = np.zeros(N, np.int8)
    for t in range(N):
        x = float(u[t]); n2 = 2.0 ** n
        s2 = math.floor(((x - p) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = Jf(n2); dep[t] = n
        dx = (x - p + 0.5) % 1 - 0.5
        if hold:
            d += jn / (1 - jn)
            if round(d) > n: p = (p + (1 / 2 ** (n + 2) if dx >= 0 else -1 / 2 ** (n + 2))) % 1; n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
    return dep

KS = (1, 2, 3, 5, 10, 20, 30)
D = {}
for s in ('BOU', 'FRD'):
    F, nbad, longest, a, z = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m); N = u.size; h = N // 2
    du = np.diff(u); rng = np.random.default_rng(7); walk = np.r_[u[0], u[0] + np.cumsum(rng.permutation(du))]
    print(f"{s}: {N / DAY:.1f} days, second half from day {h / DAY:.1f}; one-second steps' spread {du.std() * np.pi * m:.3f} nT")
    for name, x in (('field', u), ('walk', walk)):
        for k in KS:
            dep = np.repeat(cycle(x[::k]), k)[:N]; D[(s, name, k)] = float(dep[h:].mean())
        slope = float(np.polyfit(np.log10([1 / k for k in KS]), [D[(s, name, k)] for k in KS], 1)[0])
        D[(s, name, 'slope')] = slope
        print(f"   {name:5s}: " + ', '.join(f"D(1/{k}) {D[(s, name, k)]:.3f}" for k in KS) + f"; slope {slope:.3f} a tenth")
        print(f"          middle drop D(1/2)-D(1/10) {D[(s, name, 2)] - D[(s, name, 10)]:.3f}, lower drop D(1/10)-D(1/30) {D[(s, name, 10)] - D[(s, name, 30)]:.3f}")
mid = lambda s, n: D[(s, n, 2)] - D[(s, n, 10)]; low = lambda s, n: D[(s, n, 10)] - D[(s, n, 30)]
R6 = {('BOU', 1): 9.912, ('BOU', 10): 8.914, ('FRD', 1): 9.869, ('FRD', 10): 9.158}
Y = {'Y1': all(0.70 <= D[(s, 'walk', 'slope')] <= 0.96 and mid(s, 'walk') >= 0.29 and low(s, 'walk') < 0.70 for s in ('BOU', 'FRD')),
     'Y2': mid('FRD', 'field') < 0.29, 'Y3': low('FRD', 'field') >= 0.70,
     'Y4': all(round(D[(s, 'field', k)], 3) == v for (s, k), v in R6.items())}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in Y.items()))
