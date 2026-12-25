"""BYT run 3: how deep does the Earth's field itself go? (plans/byt-plan.md, run 3 plan)

F at Boulder, Fredericksburg and Honolulu, February 2025, IAGA-2002 adjusted one-second data from geomag.usgs.gov, each
read as a share against its median; a value flagged 99999 takes the one before. Honolulu is flagged from
11 February on and is read over 1-10 February only (the plan, amended before the run). From 2,000 evenly spaced
starts: the median time to leave a slot of depth n from its middle, among starts that leave before the record ends;
the share of starts that do not leave within one day (86,400 acts); the stream's depth d_s, the deepest n at which
that share exceeds one half. And run 2's cycle, its depth each act. The files are not committed: <dir> holds
obs-<STATION>/2025-02-dd.txt, each checked against runs/byt/obs3.sha256.

Usage: python3 -I runs/byt/byt3.py <dir>
"""
import sys, os, math, hashlib, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs3.sha256'))}
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
DAY = 86400; LEVELS = range(8, 14)

DAYS = {'BOU': 28, 'FRD': 28, 'HON': 10}  # Honolulu is flagged from 11 February on: its first ten days only (plan, amended before the run)

def load(s):
    F = []
    for k in range(1, DAYS[s] + 1):
        name = f'{s}/2025-02-{k:02d}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
        assert hashlib.sha256(raw).hexdigest() == SHA[name], name
        lines = raw.decode().splitlines(); hd = [l for l in lines if l.startswith('DATE')][0].split()
        col = hd.index(s + 'F'); F += [float(l.split()[col]) for l in lines if l.startswith('2025')]
    F = np.array(F); bad = F > 99990
    for i in np.nonzero(bad)[0]: F[i] = F[i - 1]
    return F, int(bad.sum()), bad

def exit_time(u, s, w):  # acts to leave a slot of width w about u[s], or None if it never does
    L = 256
    while True:
        seg = u[s + 1:s + 1 + L]; hit = np.nonzero(np.abs(seg - u[s]) > w / 2)[0]
        if hit.size: return int(hit[0]) + 1
        if s + 1 + L >= u.size: return None
        L *= 4

def cycle(u):  # run 2's cycle: NTS run 2's moved-pivot cycle, depth each act
    N = u.size; n = 0; p = 0.5; d = 0.0; dep = np.zeros(N, np.int16)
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

n, d, t, NOMISS = 0, 0.0, 0, {}
while n < 12:
    t += 1; jn = Jf(2.0 ** n); d += jn / (1 - jn)
    if round(d) > n: n += 1; NOMISS[n] = t
print('no-miss first act at depth 10, 11, 12:', NOMISS[10], NOMISS[11], NOMISS[12])
R = {}
for s in ('BOU', 'FRD', 'HON'):
    F, bad, gap = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m)
    day = F.reshape(DAYS[s], DAY); rng = day.max(1) - day.min(1)
    print(f"{s}: flagged {bad}, median {m:.2f} nT, daily range nT min {rng.min():.1f} median {np.median(rng):.1f} max {rng.max():.1f}")
    starts = np.linspace(0, u.size - DAY - 1, 2000).astype(int); med = {}; stay = {}
    for k in LEVELS:
        w = 2.0 ** -k; T = [exit_time(u, st, w) for st in starts]
        left = np.array([x for x in T if x is not None]); med[k] = np.median(left) / 3600 if left.size else float('nan')
        stay[k] = np.mean([x is None or x > DAY for x in T])
        print(f"   depth {k:2d}: +-{np.pi * m * 2 ** -(k + 1):6.1f} nT  median leave (h) {med[k]:7.2f}  never left {np.mean([x is None for x in T]):.3f}  "
              f"not within a day {stay[k]:.3f}")
    ds = max([k for k in LEVELS if stay[k] > 0.5], default=None)
    dep = cycle(u); first = {k: int(np.argmax(dep >= k)) if np.any(dep >= k) else -1 for k in (9, 10, 11)}
    above = int(np.sum(dep > ds)) if ds is not None else -1
    if bad:
        g = np.nonzero(gap)[0]; ing = [st for st in starts if gap[st]]
        print(f"   flagged values filled from the one before: {bad}, acts {g.min()} to {g.max()}; starts inside {len(ing)}; "
              f"cycle depth over the gap {dep[g].min()} to {dep[g].max()}")
    print(f"   d_s {ds}; cycle first at 9, 10, 11: {first[9]}, {first[10]}, {first[11]}; max {dep.max()}; end {dep[-1]}; "
          f"acts deeper than d_s {above}; ratios 12/13 {med[12] / med[13]:.2f}, 11/12 {med[11] / med[12]:.2f}")
    R[s] = dict(ds=ds, mx=int(dep.max()), end=int(dep[-1]), above=above, r=(med[12] / med[13], med[11] / med[12]))
V = {'Q1': all(1.5 <= x <= 3 for s in R for x in R[s]['r']),
     'Q2': (R['BOU']['ds'], R['FRD']['ds'], R['HON']['ds']) == (11, 11, 10),
     'Q3': all(R[s]['mx'] <= 11 for s in R) and R['BOU']['end'] in (10, 11) and R['FRD']['end'] in (10, 11) and R['HON']['end'] in (9, 10),
     'Q4': all(0 <= R[s]['above'] <= DAY for s in R)}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
