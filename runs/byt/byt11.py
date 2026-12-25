"""BYT run 11: why the field's depth steps 1.22 a tenth of the rate (plans/byt-plan.md, run 11 plan)

Run 10's data and treatment (run 6's stretch and fill, then run 10's rule against local bursts), at Boulder and
Fredericksburg. Run 2's cycle moves its pivot, when it goes a level deeper, a quarter of the old slot toward the read
value; it is read here with that rule ('move', run 10's cycle) and with two controls: 'centre', the pivot set on the
read value, and 'stay', the pivot left where it is. Each on the cleaned field and on run 10's walk of its cleaned steps
(shuffled, seed 7), at one act in 1, 2, 3, 5, 10, 20 and 30 seconds: the mean depth over the second half, its slope a
tenth of the rate, and the mean offset of the read value from the new pivot, in the new slot's half-widths, just after
each step to depth 9 or more in the second half. n*(1/k) is run 10's. <dir> holds obs-<STATION>/2024-mm-[abc].txt,
checked against runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt11.py <dir>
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


def cycle(u, mode):  # run 2's cycle, with the pivot rule at each step deeper as given; depth each act, offsets
    N = u.size; n = 0; p = 0.5; d = 0.0; dep = np.zeros(N, np.int8); off = []
    for t in range(N):
        x = float(u[t]); n2 = 2.0 ** n
        s2 = math.floor(((x - p) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = Jf(n2); dep[t] = n
        dx = (x - p + 0.5) % 1 - 0.5
        if hold:
            d += jn / (1 - jn)
            if round(d) > n:
                if mode == 'move': p = (p + (1 / 2 ** (n + 2) if dx >= 0 else -1 / 2 ** (n + 2))) % 1
                elif mode == 'centre': p = x
                n += 1; off.append((t, n, abs((x - p + 0.5) % 1 - 0.5) * 2 ** (n + 1)))
        else:
            d = max(d - 1, 0.0); n -= 1
    return dep, off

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
MODES = ('move', 'centre', 'stay'); STREAMS = ('field', 'walk')
RUN10 = {('BOU', 'field'): (9.912, 9.695, 9.492, 8.995, 8.914, 8.252, 8.117), ('BOU', 'walk'): (10.316, 10.291, 9.853, 9.761, 9.514, 8.975, 9.000),
         ('FRD', 'field'): (10.280, 9.967, 9.760, 9.435, 9.135, 8.694, 8.517), ('FRD', 'walk'): (10.683, 10.265, 10.154, 9.859, 9.894, 9.913, 9.512)}
lg = np.log10([1 / k for k in KS]); Y = {}; H = {}; NST = {}
for s in ('BOU', 'FRD'):
    F, nbad, longest, a, z = load(s); m = np.median(F); N = F.size; h = N // 2; H[s] = (N, h)
    G, bad, ncl = rule(F); u = 2 / np.pi * np.arctan(G / m)
    x = u[h:]; M = {n: x.size / max(leaves(x, 2.0 ** -n), 1) / DAY for n in range(6, 14)}
    ns = np.arange(6, 14); lM = np.log([M[n] for n in ns]); nst = []
    for k in KS:
        g = lM - np.log([W(n - 1) * k / DAY for n in ns]); j = max(i for i in range(len(ns)) if g[i] > 0)
        nst.append(float(ns[j] + g[j] / (g[j] - g[j + 1])))
    NST[s] = nst
    du = np.diff(u); Y[(s, 'field')] = u; Y[(s, 'walk')] = np.r_[u[0], u[0] + np.cumsum(np.random.default_rng(7).permutation(du))]

def job(a):
    s, name, mode, k = a; N, h = H[s]; dep, off = cycle(Y[(s, name)][::k], mode)
    o = [v for t, n, v in off if t * k >= h and n >= 9]
    return a, float(np.repeat(dep, k)[:N][h:].mean()), (float(np.mean(o)) if o else float('nan')), len(o)

if __name__ == '__main__':
    import multiprocessing as mp
    jobs = [(s, name, mode, k) for s in ('BOU', 'FRD') for name in STREAMS for mode in MODES for k in KS]
    jobs.sort(key=lambda a: a[3])
    with mp.get_context('fork').Pool(4) as pool: R = {a: r for a, *r in pool.imap_unordered(job, jobs)}
    D = {}
    for s in ('BOU', 'FRD'):
        print(f"{s}: n*  " + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, NST[s])) + f"; slope {np.polyfit(lg, NST[s], 1)[0]:.3f}")
        for name in STREAMS:
            for mode in MODES:
                d = [R[(s, name, mode, k)][0] for k in KS]; D[(s, name, mode)] = d; sl = float(np.polyfit(lg, d, 1)[0]); D[(s, name, mode, 'slope')] = sl
                print(f"   {name:5s} {mode:6s} depth  " + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, d)) + f"; slope {sl:.3f}")
                print(f"   {name:5s} {mode:6s} offset " + ', '.join(f"1/{k} {R[(s, name, mode, k)][1]:.3f} ({R[(s, name, mode, k)][2]})" for k in KS))
    rec = all(abs(v - r) <= 0.0005 for key in RUN10 for v, r in zip(D[key + ('move',)], RUN10[key]))
    print('move as run 10:', rec)
    slow = range(4, 7)  # one act in 10, 20 and 30 seconds
    V = {'V1': abs(D[('FRD', 'field', 'centre', 'slope')] - float(np.polyfit(lg, NST['FRD'], 1)[0])) <= 0.15,
         'V2': all(abs(v - q) <= 0.35 for v, q in zip(D[('FRD', 'field', 'centre')], NST['FRD'])),
         'V3': all(D[(s, 'field', 'stay')][i] > D[(s, 'field', 'move')][i] and D[(s, 'walk', 'stay')][i] < D[(s, 'walk', 'move')][i] for s in ('BOU', 'FRD') for i in slow),
         'V4': all(R[(s, 'field', 'move', 30)][1] > 0.5 and R[(s, 'field', 'move', 30)][1] > R[(s, 'walk', 'move', 30)][1] for s in ('BOU', 'FRD'))}
    print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
