"""BYT run 6: the read rate on one span (plans/byt-plan.md, run 6 plan)

Run 5's files (F at Boulder and Fredericksburg, 2024, one second), each station over its longest stretch with no flagged
run longer than a day, flagged values and unflagged values more than 1,000 nT from the median filled from the one before
(as run 5b). Run 2's cycle at one act a second and on every tenth value (one act in ten seconds). Over the stretch's
second half, the same days at both rates: the mean depth and the shares at each depth. For the slower read, from 2,000
evenly spaced starts, the share of starts that do not leave an n-slot within ten times W(n - 1) seconds, n = 8, 9, 10,
and d_c10, the deepest n at which it exceeds one half. <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked against
runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt6.py <dir>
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

R = {}
for s in ('BOU', 'FRD'):
    F, bad, longest, a, z = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m); N = u.size
    print(f"{s}: stretch day {a / DAY:.2f} to {z / DAY:.2f}, {N} seconds, second half from day {(a + N // 2) / DAY:.2f}")
    out = {}
    for name, x, r in (('1/s', u, 1), ('1/10s', u[::10], 10)):
        dep = cycle(x); h = dep[(N // 2 + r - 1) // r:]
        first = {k: int(np.argmax(dep >= k)) if np.any(dep >= k) else -1 for k in (9, 10, 11)}
        out[name] = dict(mean=float(h.mean()), first10=first[10], half=(N // 2 + r - 1) // r)
        print(f"   {name:5s}: acts {dep.size}; first at 9, 10, 11: {first[9]}, {first[10]}, {first[11]} (days {', '.join(f'{f * r / DAY:.1f}' if f >= 0 else '-' for f in first.values())}); "
              f"max {dep.max()}; end {dep[-1]}")
        print(f"          2nd half: mean {h.mean():.3f}; at 11 or more {np.mean(h >= 11):.4f}; at 10 {np.mean(h == 10):.4f}; at 9 {np.mean(h == 9):.4f}; "
              f"at 8 or less {np.mean(h <= 8):.4f}")
    starts = np.linspace(0, N - round(10 * W(9)) - 1, 2000).astype(int); sc = {}
    for k in (8, 9, 10):
        T = [exit_time(u, st, 2.0 ** -k) for st in starts]; wk = 10 * W(k - 1)
        sc[k] = np.mean([x is None or x > wk for x in T])
        print(f"   slower read, depth {k:2d}: +-{np.pi * m * 2 ** -(k + 1):6.1f} nT  not left within 10 W({k - 1}) = {wk / DAY:6.1f} days: {sc[k]:.3f}")
    dc10 = max([k for k in (8, 9, 10) if sc[k] > 0.5], default=None)
    drop = out['1/s']['mean'] - out['1/10s']['mean']
    print(f"   d_c10 {dc10}; mean at 1/s minus mean at 1/10s: {drop:.3f}")
    R[s] = dict(drop=drop, dc10=dc10, u3=0 <= out['1/10s']['first10'] < out['1/10s']['half'])
V = {'U1': all(R[s]['drop'] >= 0.25 for s in R), 'U2': all(R[s]['dc10'] == 9 for s in R), 'U3': all(R[s]['u3'] for s in R)}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
