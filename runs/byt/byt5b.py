"""BYT run 5, corrected: is the day the right time to set the field's depth by? (plans/byt-plan.md, run 5 plan and
its amendment after the run)

As byt5.py, but an unflagged value more than 1,000 nT from the station's median is treated as flagged (the amendment
after the run: Boulder holds unflagged values near -22 nT and Fredericksburg single seconds about 1,900 nT off).

F at Boulder and Fredericksburg, all of 2024, IAGA-2002 adjusted one-second data from geomag.usgs.gov in half-month files,
read as a share against its median; a value flagged 99999 takes the one before. From 2,000 evenly spaced starts, for
depths 8 to 13: the share of starts that do not leave an n-slot (from its middle) within a day, and within W(n - 1), the
holds the cycle needs to win one unit of credit at depth n - 1. d_day is the deepest n at which the first share exceeds
one half, d_c the deepest at which the second does. Run 2's cycle over the whole year, one act a second. The files are
not committed: <dir> holds obs-<STATION>/2024-mm-a.txt (1st to 15th), 2024-mm-b.txt (16th to the end, or to the 30th)
and, in 31-day months, 2024-mm-c.txt (the 31st), each checked against runs/byt/obs5.sha256. Each station is read over
its longest stretch with no flagged run longer than a day (the plan's amendment before the run); the mean and shares
are taken from 60 days after the stretch's start.

Usage: python3 -I runs/byt/byt5b.py <dir>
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
    odd = ~bad & (np.abs(F - np.median(F[~bad])) > 1000); print(f"{s}: unflagged values more than 1,000 nT from the median, treated as flagged: {int(odd.sum())}"); bad = bad | odd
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

print('holds to win a unit at depth 9, 10, 11:', round(W(9)), round(W(10)), round(W(11)))
R = {}
for s in ('BOU', 'FRD'):
    F, bad, longest, a, z = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m)
    nd = F.size // DAY; day = F[:nd * DAY].reshape(nd, DAY); rng = day.max(1) - day.min(1)
    print(f"{s}: stretch day {a / DAY:.2f} to {z / DAY:.2f}, {F.size} values, flagged {bad} (longest run {longest}), median {m:.2f} nT, daily range nT median {np.median(rng):.1f} max {rng.max():.1f}")
    starts = np.linspace(0, u.size - round(W(10)) - 1, 2000).astype(int); sday = {}; sc = {}
    for k in LEVELS:
        T = [exit_time(u, st, 2.0 ** -k) for st in starts]; wk = W(k - 1)
        sday[k] = np.mean([x is None or x > DAY for x in T]); sc[k] = np.mean([x is None or x > wk for x in T])
        left = np.array([x for x in T if x is not None])
        print(f"   depth {k:2d}: +-{np.pi * m * 2 ** -(k + 1):6.1f} nT  median leave (h) {np.median(left) / 3600 if left.size else float('nan'):8.2f}  "
              f"not within a day {sday[k]:.3f}  not within W({k - 1}) = {wk / 3600:7.1f} h {sc[k]:.3f}")
    dday = max([k for k in LEVELS if sday[k] > 0.5], default=None); dc = max([k for k in LEVELS if sc[k] > 0.5], default=None)
    dep = cycle(u); first = {k: int(np.argmax(dep >= k)) if np.any(dep >= k) else -1 for k in (9, 10, 11, 12)}
    h = dep[AFTER:]; mean = float(h.mean()); s11 = float(np.mean(h >= 11)); s10 = float(np.mean(h == 10)); s9 = float(np.mean(h <= 9))
    print(f"   d_day {dday}; d_c {dc}; cycle first at 9, 10, 11, 12: {first[9]}, {first[10]}, {first[11]}, {first[12]}; max {dep.max()}; end {dep[-1]}")
    print(f"   from 60 days in: mean {mean:.3f}; at 11 or more {s11:.4f}; at 10 {s10:.4f}; at 9 or less {s9:.4f}")
    R[s] = dict(dday=dday, dc=dc, mean=mean, s11=s11)
V = {'T1': all(R[s]['dday'] == 11 for s in R), 'T2': all(R[s]['dc'] == 10 for s in R),
     'T3': all(9.5 <= R[s]['mean'] < 10.5 for s in R), 'T4': all(R[s]['s11'] < 0.35 for s in R)}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
