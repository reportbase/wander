"""BYT run 10: runs 6 to 8 on the field cleaned of local bursts (plans/byt-plan.md, run 10 plan)

Run 6's data and treatment, and on top of it the rule: a second is bad if it lies from 5 minutes before the first to 5
minutes after the last of a cluster of one-second changes over 20 nT (clusters joined when under 300 seconds apart),
bad seconds filled from the one before. Then run 8 on the cleaned field: the field and a walk of its own cleaned
one-second steps (shuffled, seed 7), each read at one act in 1, 2, 3, 5, 10, 20 and 30 seconds, run 2's cycle, the mean
depth over the second half and its slope a tenth of the rate; and n*(1/k), where the cleaned field's mean time between
leaves of a re-centred slot meets the cycle's W(n-1)/r (run 9). <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked
against runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt10.py <dir>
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
def rule(F):
    J = np.nonzero(np.abs(np.diff(F)) > 20)[0] + 1; bad = np.zeros(F.size, bool); cl = []
    for i in J:
        if cl and i - cl[-1][1] < 300: cl[-1][1] = i
        else: cl.append([i, i])
    for a, b in cl: bad[max(a - 300, 0):b + 301] = True
    G = F.copy()
    for i in np.nonzero(bad)[0]: G[i] = G[i - 1] if i else G[np.nonzero(~bad)[0][0]]
    return G, bad, len(cl)
def leaves(x, w):
    n = 0; p = x[0]; i = 0
    while True:
        L = 4096
        while True:
            seg = x[i + 1:i + 1 + L]; hit = np.nonzero(np.abs(seg - p) > w / 2)[0]
            if hit.size: i = i + 1 + int(hit[0]); p = x[i]; n += 1; break
            if i + 1 + L >= x.size: return n
            L *= 4
RUN8 = {'BOU': (9.912, 9.695, 9.492, 8.995, 8.914, 8.252, 8.117), 'FRD': (9.869, 9.798, 9.394, 9.359, 9.158, 8.852, 8.463)}
lg = np.log10([1 / k for k in KS]); D = {}
for s in ('BOU', 'FRD'):
    F, nbad, longest, a, z = load(s); m = np.median(F); N = F.size; h = N // 2
    G, bad, ncl = rule(F); u = 2 / np.pi * np.arctan(G / m)
    x = u[h:]; M = {n: x.size / max(leaves(x, 2.0 ** -n), 1) / DAY for n in range(6, 14)}
    ns = np.arange(6, 14); lM = np.log([M[n] for n in ns]); nst = []
    for k in KS:
        g = lM - np.log([W(n - 1) * k / DAY for n in ns]); j = max(i for i in range(len(ns)) if g[i] > 0)
        nst.append(float(ns[j] + g[j] / (g[j] - g[j + 1])))
    D[(s, 'nst')] = nst; D[(s, 'nsl')] = float(np.polyfit(lg, nst, 1)[0])
    du = np.diff(u); walk = np.r_[u[0], u[0] + np.cumsum(np.random.default_rng(7).permutation(du))]
    print(f"{s}: {N / DAY:.1f} days; rule: {ncl} clusters, {int(bad.sum())} seconds bad ({int(bad[h:].sum())} in the second half)")
    print('   n*:    ' + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, nst)) + f"; slope {D[(s, 'nsl')]:.3f}")
    for name, y in (('field', u), ('walk', walk)):
        d = [float(np.repeat(cycle(y[::k]), k)[:N][h:].mean()) for k in KS]; D[(s, name)] = d
        D[(s, name, 'slope')] = float(np.polyfit(lg, d, 1)[0])
        print(f"   {name:5s}: " + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, d)) + f"; slope {D[(s, name, 'slope')]:.3f}")
    print('   field less run 8: ' + ', '.join(f"{v - r:+.3f}" for v, r in zip(D[(s, 'field')], RUN8[s])) + '; field less n*: ' + ', '.join(f"{v - q:+.3f}" for v, q in zip(D[(s, 'field')], nst)))
C = {'C1': all(abs(v - r) <= 0.05 for v, r in zip(D[('BOU', 'field')], RUN8['BOU'])),
     'C2': all(v - r >= 0.2 for v, r in zip(D[('FRD', 'field')], RUN8['FRD'])),
     'C3': all(abs(v - q) <= 0.35 for v, q in zip(D[('FRD', 'field')], D[('FRD', 'nst')])),
     'C4': abs(D[('FRD', 'field', 'slope')] - D[('FRD', 'nsl')]) <= 0.15,
     'C5': all(0.70 <= D[(s, 'walk', 'slope')] <= 0.96 for s in ('BOU', 'FRD'))}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in C.items()))
