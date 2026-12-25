"""BYT run 7: why Boulder's slower read dropped a whole level (plans/byt-plan.md, run 7 plan)

Run 6's data and treatment (run 5's files, each station over its longest clean stretch, flagged and bad values filled
from the one before), run 2's cycle at one act a second and at one in ten seconds. In each second half: the lowest
depth at each rate and the day it is first reached; at Boulder, the 49 days from 10 May 2024 and, outside them, the same
days at both rates, the mean depth at each rate and the slower read's share at 8 or less; at one a second, the days from
10 May until the cycle is first back at 10. <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked against
runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt7.py <dir>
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

import datetime
def day_of(i, a):  # calendar date of second i of a stretch that starts at second a of 2024
    return (datetime.date(2024, 1, 1) + datetime.timedelta(seconds=int(a + i))).isoformat()

STORM = (datetime.date(2024, 5, 10) - datetime.date(2024, 1, 1)).days * DAY; WIN = 49 * DAY
R = {}
for s in ('BOU', 'FRD'):
    F, bad, longest, a, z = load(s); m = np.median(F); u = 2 / np.pi * np.arctan(F / m); N = u.size; h = N // 2
    print(f"{s}: stretch {day_of(0, a)} to {day_of(N - 1, a)}, second half from {day_of(h, a)}")
    sec = {}
    for name, r in (('1/s', 1), ('1/10s', 10)):
        dep = np.repeat(cycle(u[::r]), r)[:N]  # depth at each second, the slower read's held for its ten seconds
        sec[name] = dep; hh = dep[h:]; lo = int(hh.min()); at = h + int(np.argmax(hh == lo))
        print(f"   {name:5s}: 2nd half lowest depth {lo}, first on {day_of(at, a)}; mean {hh.mean():.3f}; at 8 or less {np.mean(hh <= 8):.4f}")
        R[(s, name)] = dict(lo=lo, day=day_of(at, a))
    if s == 'BOU':
        w0 = STORM - a; w1 = w0 + WIN; keep = np.ones(N, bool); keep[:h] = False; keep[w0:w1] = False
        print(f"   window {day_of(w0, a)} to {day_of(w1 - 1, a)}; outside it in the second half: {int(keep.sum()) / DAY:.1f} days")
        mo = {k: float(sec[k][keep].mean()) for k in sec}; low = float(np.mean(sec['1/10s'][keep] <= 8))
        d1 = sec['1/s'][w0:]; fell = int(np.argmax(d1 < 10)); back = fell + int(np.argmax(d1[fell:] >= 10)) if np.any(d1[fell:] >= 10) else -1
        rec = (back / DAY) if back >= 0 else float('nan')
        print(f"   outside: mean 1/s {mo['1/s']:.3f}, 1/10s {mo['1/10s']:.3f}, drop {mo['1/s'] - mo['1/10s']:.3f}; 1/10s at 8 or less {low:.4f}")
        print(f"   1/s from 10 May: first below 10 after {fell / DAY:.2f} days, back at 10 after {rec:.2f} days")
        R['out'] = dict(drop=mo['1/s'] - mo['1/10s'], low=low, rec=rec)
V = {'V1': all(R[('BOU', k)]['lo'] <= 7 and R[('BOU', k)]['day'] == '2024-05-10' for k in ('1/s', '1/10s')),
     'V2': R['out']['low'] < 0.05, 'V3': 0.25 <= R['out']['drop'] < 0.83,
     'V4': all(R[('FRD', k)]['lo'] >= 8 for k in ('1/s', '1/10s')), 'V5': R['out']['rec'] <= 10}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
