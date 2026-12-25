"""BYT run 2: does the Earth's field, one value a second, hold a byte? (plans/byt-plan.md, run 2 plan)

The total intensity F at five USGS observatories (BOU, seen first as a scratch run; FRD, HON, SIT, CMO, predicted
before their data were fetched), 1-7 January 2025, IAGA-2002 adjusted one-second data from geomag.usgs.gov, read as
a share against each station's week median; a value flagged 99999 takes the one before. NTS run 2's moved-pivot
cycle, as in run 1, recording its depth each act. The files are not committed: <dir> holds obs-<STATION>/2025-01-0k.txt
and each is checked against runs/byt/obs2.sha256.

Usage: python3 -I runs/byt/byt2.py <dir>
"""
import sys, os, math, hashlib, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs2.sha256'))}
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2

def load(s):
    F = []
    for k in range(1, 8):
        name = f'{s}/2025-01-0{k}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
        assert hashlib.sha256(raw).hexdigest() == SHA[name], name
        lines = raw.decode().splitlines(); hd = [l for l in lines if l.startswith('DATE')][0].split()
        col = hd.index(s + 'F'); F += [float(l.split()[col]) for l in lines if l.startswith('2025')]
    F = np.array(F); bad = F > 99990
    for i in np.nonzero(bad)[0]: F[i] = F[i - 1]
    return F, int(bad.sum())

def noleave(u, n):  # share of 2,000 evenly spaced starts that never leave a slot of depth n before the record ends
    w = 2.0 ** -n; starts = np.arange(0, u.size - 5000, max(1, u.size // 2000)); c = 0
    for s in starts: c += not np.any(np.abs(u[s + 1:] - u[s]) > w / 2)
    return c / starts.size

def cycle(u):  # NTS run 2's moved-pivot cycle; depth each act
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

n, d, t, NOMISS = 0, 0.0, 0, {}  # the no-miss climb, worked exactly
while n < 11:
    t += 1; jn = Jf(2.0 ** n); d += jn / (1 - jn)
    if round(d) > n: n += 1; NOMISS[n] = t
print('no-miss first act at depth 8, 9, 10:', NOMISS[8], NOMISS[9], NOMISS[10])
print(f"{'stn':4s} {'flagged':>7s} {'median':>9s} {'range nT':>9s} {'+-nT@8':>7s} {'first 8':>8s} {'first 9':>8s} {'first 10':>8s} "
      f"{'2nd half>=8':>11s} {'misses 2nd':>10s} {'end':>3s} {'stay@8':>6s}")
R = {}
for s in ('BOU', 'FRD', 'HON', 'SIT', 'CMO'):
    F, bad = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m); dep = cycle(u); h = dep.size // 2
    fr = [int(np.argmax(dep >= k)) if np.any(dep >= k) else -1 for k in (8, 9, 10)]
    R[s] = dict(first8=fr[0], half=np.mean(dep[h:] >= 8), end=int(dep[-1]), stay=noleave(u, 8))
    print(f"{s:4s} {bad:7d} {m:9.2f} {F.max() - F.min():9.2f} {np.pi * m * 2**-9:7.1f} {fr[0]:8d} {fr[1]:8d} {fr[2]:8d} "
          f"{R[s]['half']:11.5f} {int(np.sum(np.diff(dep[h:]) < 0)):10d} {R[s]['end']:3d} {R[s]['stay']:6.3f}")
P = ('FRD', 'HON', 'SIT')
V = {'Y4': all(0 <= R[s]['first8'] <= 2 * NOMISS[8] for s in ('FRD', 'HON', 'SIT', 'CMO')),
     'Y5': all(R[s]['half'] >= 0.99 for s in P), 'Y6': all(R[s]['end'] in (9, 10) for s in P),
     'Y7': all(R[s]['stay'] > 0.5 for s in P)}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
