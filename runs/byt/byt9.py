"""BYT run 9: why the field's step is a walk's (plans/byt-plan.md, run 9 plan)

2023 at Boulder and Fredericksburg, run 5b's treatment, each over its longest stretch with no flagged run over a day;
run 2's cycle read at one act in 1, 2, 3, 5, 10, 20 and 30 seconds (u[::k]), each act's depth held for its k seconds;
the mean depth over the second half against n*(1/k), from the mean time between the field's leaves of a slot (as
runs/byt/byt9a.py), and the least-squares slopes of both on log10 of the rate. <dir> holds
obs-<STATION>/2023-mm-[abc].txt, checked against runs/byt/obs9.sha256.

Usage: python3 -I runs/byt/byt9.py <dir>
"""
import sys, os, math, hashlib, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs9.sha256'))}
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
W = lambda n: (1 - Jf(2.0 ** n)) / Jf(2.0 ** n)  # holds to win one unit of credit at depth n
DAY = 86400; LEVELS = range(8, 14); AFTER = 60 * DAY; NDAYS = 365
LAST = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

def load(s):
    F = []
    for m in range(1, 13):
        for h in ('abc' if LAST[m] == 31 else 'ab'):
            name = f'{s}/2023-{m:02d}-{h}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
            assert hashlib.sha256(raw).hexdigest() == SHA[name], name
            lines = raw.decode().splitlines(); hd = [l for l in lines if l.startswith('DATE')][0].split()
            col = hd.index(s + 'F'); F += [float(l.split()[col]) for l in lines if l.startswith('2023')]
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
def leaves(x, w):  # leaves of a slot of width w, re-centred on the value at each leave
    n = 0; p = x[0]; i = 0
    while True:
        L = 4096
        while True:
            seg = x[i + 1:i + 1 + L]; hit = np.nonzero(np.abs(seg - p) > w / 2)[0]
            if hit.size: i = i + 1 + int(hit[0]); p = x[i]; n += 1; break
            if i + 1 + L >= x.size: return n
            L *= 4
def field_measures(s):
    F, nbad, longest, a, z = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m); N = u.size; h = N // 2; x = u[h:]
    M = {n: x.size / max(leaves(x, 2.0 ** -n), 1) / DAY for n in range(6, 14)}
    ns = np.arange(6, 14); lM = np.log([M[n] for n in ns]); nst = []
    for k in KS:
        g = lM - np.log([W(n - 1) * k / DAY for n in ns]); j = max(i for i in range(len(ns)) if g[i] > 0)
        nst.append(float(ns[j] + g[j] / (g[j] - g[j + 1])))
    sl = float(np.polyfit(np.log10([1 / k for k in KS]), nst, 1)[0])
    wide = max(float(np.ptp(F[h + d:h + d + DAY])) for d in range(0, N - h, DAY)); w8 = 2 * np.pi * m * 2.0 ** -9
    return dict(F=F, u=u, N=N, h=h, a=a, z=z, m=m, M=M, nst=nst, sl=sl, wide=wide, w8=w8)
Z = {'Z1': True, 'Z3': True, 'Z4': True}; z4set = False
for s in ('BOU', 'FRD'):
    R = field_measures(s); u, N, h = R['u'], R['N'], R['h']
    if N < 80 * DAY: print(f"{s}: dropped, stretch {N / DAY:.1f} days"); continue
    D = [float(np.repeat(cycle(u[::k]), k)[:N][h:].mean()) for k in KS]
    sl = float(np.polyfit(np.log10([1 / k for k in KS]), D, 1)[0]); miss = max(abs(d - v) for d, v in zip(D, R['nst']))
    rat = [R['M'][n] / R['M'][n + 1] for n in (9, 10, 11)]
    print(f"{s}: {N / DAY:.1f} days; M ratio at 9, 10, 11: " + ', '.join(f"{r:.2f}" for r in rat))
    print('   cycle D(1/k): ' + ', '.join(f"1/{k} {d:.3f}" for k, d in zip(KS, D)) + f"; slope {sl:.3f} a tenth")
    print('   n*(1/k):      ' + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, R['nst'])) + f"; slope {R['sl']:.3f} a tenth")
    print(f"   largest |D - n*| {miss:.3f}; slope difference {sl - R['sl']:+.3f}; widest day {R['wide']:.0f} nT against an 8-slot's {R['w8']:.0f}")
    Z['Z1'] &= all(2.5 <= r <= 4.5 for r in rat); Z['Z3'] &= miss <= 0.35
    if R['wide'] <= R['w8']: Z['Z4'] &= abs(sl - R['sl']) <= 0.15; z4set = True
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in Z.items()) + ('' if z4set else ' (Z4 had no station)') + '; Z2 is byt9a.py\'s')
