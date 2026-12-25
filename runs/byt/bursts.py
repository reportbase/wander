"""Bursts in runs 2 to 4's data: one-second changes over 20 nT (Tom: "Check run 4's data"; run 10's rule)

Run 2's week (1-7 January 2025, one-second F at five stations), run 3's February 2025 (one-second F at Boulder,
Fredericksburg and Honolulu) and run 4's February 2025 (ten-a-second U, V, W at Boulder and Fredericksburg, its length
|B|, changes taken over ten samples): the changes over 20 nT within one second, flagged values skipped, grouped in
clusters joined when under 300 seconds apart. Then run 3's day measure at Honolulu, its first ten days, as run 3 and with
run 10's rule (5 minutes either side of a cluster filled from the value before). Each file is checked against
runs/byt/obs2.sha256, obs3.sha256 and obs4.sha256.

Usage: python3 -I runs/byt/bursts.py <run 2 dir> <run 3 dir> <run 4 dir>
"""
import sys, os, hashlib, numpy as np
d2, d3, d4 = sys.argv[1:4]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {}
for f in ('obs2.sha256', 'obs3.sha256', 'obs4.sha256'):
    SHA[f] = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, f))}
def read(root, sums, name):
    raw = open(os.path.join(root, 'obs-' + name), 'rb').read(); assert hashlib.sha256(raw).hexdigest() == SHA[sums][name], name
    return raw.decode().splitlines()
def F_of(root, sums, names, s):
    F = []
    for name in names:
        lines = read(root, sums, name); col = [l for l in lines if l.startswith('DATE')][0].split().index(s + 'F')
        F += [float(l.split()[col]) for l in lines if l.startswith('2025')]
    return np.array(F)
def clusters(d, ok, step=1):
    J = np.nonzero(ok & (d > 20))[0]; cl = []
    for i in J:
        if cl and (i - cl[-1][1]) / step < 300: cl[-1][1] = i
        else: cl.append([i, i])
    return J.size, cl
def report(label, F, step=1):
    ok = F < 99990; d = np.abs(F[step:] - F[:-step]); n, cl = clusters(d, ok[step:] & ok[:-step], step)
    print(f"{label}: {n} changes over 20 nT in one second, {len(cl)} clusters" +
          ''.join(f"; day {a // step // 86400 + 1}, {a // step % 86400 // 3600:02d}:{a // step % 3600 // 60:02d}, {b - a + 1} values, largest {d[a:b + 1].max():.0f} nT" for a, b in cl))
for s in sorted(set(k.split('/')[0] for k in SHA['obs2.sha256'])):
    report(f"run 2 {s}", F_of(d2, 'obs2.sha256', [f'{s}/2025-01-0{k}.txt' for k in range(1, 8)], s))
for s, n in (('BOU', 28), ('FRD', 28), ('HON', 28)):
    report(f"run 3 {s}", F_of(d3, 'obs3.sha256', [f'{s}/2025-02-{k:02d}.txt' for k in range(1, n + 1)], s))
for s in ('BOU', 'FRD'):
    V = []
    for k in range(1, 29):
        for h in range(0, 24, 4):
            V.append(np.array([l.split()[3:6] for l in read(d4, 'obs4.sha256', f'{s}/2025-02-{k:02d}T{h:02d}.txt') if l.startswith('2025')], float))
    V = np.concatenate(V); B = np.sqrt((V ** 2).sum(1)); B[np.any(V > 99990, axis=1)] = 99999.0
    report(f"run 4 {s} |B| at ten a second", B, 10)
F = F_of(d3, 'obs3.sha256', [f'HON/2025-02-{k:02d}.txt' for k in range(1, 11)], 'HON')
for i in np.nonzero(F > 99990)[0]: F[i] = F[i - 1]
J = np.nonzero(np.abs(np.diff(F)) > 20)[0] + 1; bad = np.zeros(F.size, bool); cl = []
for i in J:
    if cl and i - cl[-1][1] < 300: cl[-1][1] = i
    else: cl.append([i, i])
for a, b in cl: bad[max(a - 300, 0):b + 301] = True
G = F.copy()
for i in np.nonzero(bad)[0]: G[i] = G[i - 1]
DAY = 86400
def exit_time(u, s, w):  # run 3's
    L = 256
    while True:
        seg = u[s + 1:s + 1 + L]; hit = np.nonzero(np.abs(seg - u[s]) > w / 2)[0]
        if hit.size: return int(hit[0]) + 1
        if s + 1 + L >= u.size: return None
        L *= 4
for name, X in (('as run 3', F), (f'with run 10\'s rule ({int(bad.sum())} values filled)', G)):
    m = np.median(X); u = 2 / np.pi * np.arctan(X / m); rng = X.reshape(10, DAY); rng = rng.max(1) - rng.min(1)
    starts = np.linspace(0, u.size - DAY - 1, 2000).astype(int); stay = {}
    for k in range(8, 14):
        T = [exit_time(u, st, 2.0 ** -k) for st in starts]; stay[k] = np.mean([x is None or x > DAY for x in T])
    print(f"run 3 HON day measure, {name}: widest day {rng.max():.1f} nT; not within a day " + ', '.join(f"{k}: {stay[k]:.3f}" for k in stay) +
          f"; deepest over half: {max(k for k in stay if stay[k] > 0.5)}")
