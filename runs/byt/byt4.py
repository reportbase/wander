"""BYT run 4: does reading more often go deeper? (plans/byt-plan.md, run 4 plan)

The field's vector at Boulder and Fredericksburg, February 2025, ten values a second, variation data (U, V, W) from
geomag.usgs.gov in four-hour files; its length |B| read as a share against its median; a value flagged 99999 in any
component takes the vector before. The one-a-second stream is every tenth value of the same series. Run 2's cycle on
both. The files are not committed: <dir> holds obs-<STATION>/2025-02-ddThh.txt, each checked against
runs/byt/obs4.sha256.

Usage: python3 -I runs/byt/byt4.py <dir>
"""
import sys, os, math, hashlib, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs4.sha256'))}
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
HZ = 10; DAY = 86400

def load(s):
    V = []
    for k in range(1, 29):
        for h in range(0, 24, 4):
            name = f'{s}/2025-02-{k:02d}T{h:02d}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
            assert hashlib.sha256(raw).hexdigest() == SHA[name], name
            rows = [l.split()[3:6] for l in raw.decode().splitlines() if l.startswith('2025')]
            assert len(rows) == 4 * 3600 * HZ, name
            V.append(np.array(rows, float))
    V = np.concatenate(V); bad = np.any(V > 99990, axis=1); idx = np.nonzero(bad)[0]
    for i in idx: V[i] = V[i - 1]
    run = longest = 0
    for i in range(1, idx.size + 1):
        if i < idx.size and idx[i] == idx[i - 1] + 1: run += 1
        else: longest = max(longest, run + 1 if idx.size else 0); run = 0
    return np.sqrt((V ** 2).sum(1)), int(bad.sum()), longest if idx.size else 0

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

n, d, t, NOMISS = 0, 0.0, 0, {}
while n < 13:
    t += 1; jn = Jf(2.0 ** n); d += jn / (1 - jn)
    if round(d) > n: n += 1; NOMISS[n] = t
print('no-miss first act at depth 11, 12, 13:', NOMISS[11], NOMISS[12], NOMISS[13])
R = {}
for s in ('BOU', 'FRD'):
    B, bad, longest = load(s); m = np.median(B)
    print(f"{s}: {B.size} values, flagged {bad} (longest run {longest}), median |B| {m:.2f} nT, range {B.max() - B.min():.1f} nT")
    for rate, x in (('10/s', B), ('1/s', B[::HZ])):
        u = 2 / np.pi * np.arctan(x / m); dep = cycle(u); h = dep.size // 2
        fr = {k: int(np.argmax(dep >= k)) if np.any(dep >= k) else -1 for k in (10, 11, 12)}
        R[s, rate] = dict(f11=fr[11], at12=int(np.sum(dep >= 12)), mean=float(dep[h:].mean()), share11=float(np.mean(dep[h:] >= 11)))
        print(f"   {rate:4s}: first at 10, 11, 12: {fr[10]}, {fr[11]}, {fr[12]}; acts at 12 or more {R[s, rate]['at12']}; max {dep.max()}; "
              f"end {dep[-1]}; 2nd half mean {R[s, rate]['mean']:.3f}, at 11 or more {R[s, rate]['share11']:.4f}")
S = ('BOU', 'FRD')
V = {'R1': all(0 <= R[s, '10/s']['f11'] <= 2 * NOMISS[11] for s in S),
     'R2': all(R[s, '10/s']['at12'] < HZ * DAY for s in S),
     'R3': all(10.5 <= R[s, '10/s']['mean'] < 11.5 for s in S),
     'R4': all((R[s, '1/s']['f11'] == -1 or R[s, '1/s']['f11'] >= NOMISS[11]) and R[s, '10/s']['share11'] > R[s, '1/s']['share11'] for s in S)}
print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in V.items()))
