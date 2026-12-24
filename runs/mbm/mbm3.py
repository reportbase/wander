"""MBM run 3: the law written over spells (plans/mbm-plan.md; predictions 2cff9fe).
Spells classed by thirds of the wind's speed; each class's own mean time to leave a slot from its middle, T_k; the
fast-spell limit n_s (average of rates meets J), the slow-spell limit n-bar (mean of each class's own depth n_k), and
the cycle of run 1 against them. Run: python3 -I runs/mbm/mbm3.py <zip> | diff - runs/mbm/run3.txt"""
import sys, io, zipfile, hashlib
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
head = [h.strip('"') for h in lines[0].split(',')]; iwd, iwv = head.index('wd (deg)'), head.index('wv (m/s)')
rows = [l.split(',') for l in lines[1:]]
U = (np.array([float(r[iwd]) for r in rows]) / 360) % 1; WV = np.array([float(r[iwv]) for r in rows])
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
GRID = np.arange(0.25, 10.01, 0.25); CAP = 20000; CAD = (1, 2, 4, 8)
q1, q2 = np.quantile(WV[WV >= 0], [1 / 3, 2 / 3])
cls = np.where(WV < 0, -1, np.where(WV <= q1, 0, np.where(WV <= q2, 1, 2)))
tgt = lambda g: np.pi ** 2 / (8 * J(2.0 ** g))

def exits(u, w):  # each start's acts to leave a slot of width w from its middle (run 1's rule), starts every 10th act
    st = np.arange(0, u.size - 1, 10); u0 = u[st]; T = np.full(st.size, -1, np.int64); act = np.arange(st.size)
    for k in range(1, CAP + 1):
        idx = st[act] + k; ok = idx < u.size
        dd = np.abs((u[np.minimum(idx, u.size - 1)] - u0[act] + 0.5) % 1 - 0.5)
        out = ok & (dd >= w / 2); end = ~ok
        T[act[out]] = k; T[act[end]] = k - 1
        act = act[~(out | end)]
        if act.size == 0: break
    T[act] = CAP
    return st, T

def cross(g, rate):  # where a rate rising with n meets J, log-linear; floor at the grid's first point
    f = np.log(rate) - np.log(J(2.0 ** g))
    i = np.nonzero(f > 0)[0]
    if i.size == 0: return np.nan
    i = i[0]
    if i == 0: return g[0]
    return g[i - 1] + (g[i] - g[i - 1]) * (-f[i - 1]) / (f[i] - f[i - 1])

def cycle(u):  # run 1's cycle
    N = u.size; n = 0; b = 0; d = 0.0; dep = np.zeros(N, np.int64); misses = 0; sJ = 0.0; burn = N // 10
    for t in range(N):
        x = u[t]; n2 = 2.0 ** n
        mid = (b + 0.5) / n2; s2 = np.floor(((x - mid) % 1) * 2 * n2)
        hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = J(n2); dep[t] = n
        if t >= burn: misses += not hold; sJ += jn
        if hold:
            d += jn / (1 - jn)
            if np.rint(d) > n: b = 2 * b + (int(np.floor(x * 2 * n2)) & 1); n += 1
        else:
            d = max(d - 1, 0.0); b //= 2; n -= 1
    return dep, misses / sJ

print("MBM run 3: the law written over spells (thirds of the wind's speed)")
print(f"speed thirds cut at {q1:.2f} and {q2:.2f} m/s")
V1 = []; V2 = []; V3 = None
for c in CAD:
    u = U[::c]; k = cls[::c]; burn = u.size // 10
    p = np.array([np.mean(k[burn:] == j) for j in range(3)]); p = p / p.sum()
    Tall, Tk = [], [[], [], []]
    for g in GRID:
        st, T = exits(u, 2.0 ** -g); Tall.append(T.mean())
        for j in range(3): Tk[j].append(T[k[st] == j].mean())
        if all(np.pi ** 2 / (8 * Tk[j][-1]) > J(2.0 ** g) for j in range(3)) and len(Tall) > 1: break
    g = GRID[:len(Tall)]; Tall = np.array(Tall); Tk = np.array(Tk); rk = np.pi ** 2 / (8 * Tk)
    n_m = cross(g, np.pi ** 2 / (8 * Tall)); R = (p[:, None] * rk).sum(0); n_s = cross(g, R)
    nk = [cross(g, rk[j]) for j in range(3)]; nbar = float(np.dot(p, nk))
    dep, mr = cycle(u); m = dep[burn:].mean()
    Rm = np.exp(np.interp(m, g, np.log(R))); ratio = mr * J(2 ** m) / Rm
    Tm = np.exp(np.interp(m, g, np.log(Tall))); ratio1 = mr * J(2 ** m) / (np.pi ** 2 / (8 * Tm))
    print(f"\ncadence {c} ({10 * c} min); shares of the thirds after the first tenth {' '.join(f'{x:.3f}' for x in p)}")
    print("  mean acts to leave from the middle, by third (calm, middle, windy), against pi^2/(8J):")
    print("  " + "  ".join(f"n {gg:.2f}: {Tk[0, i]:.1f} {Tk[1, i]:.1f} {Tk[2, i]:.1f} / {tgt(gg):.1f}" for i, gg in enumerate(g)))
    print(f"  n_m {n_m:.3f} (run 1's rule); n_s {n_s:.3f} (fast spells); n_k {' '.join(f'{x:.3f}' for x in nk)}, n-bar {nbar:.3f} (slow spells)")
    print(f"  depth found {m:.3f}; band [{n_s - 0.25:.3f}, {nbar + 0.08:.3f}]")
    print(f"  cycle's miss rate over the law's: from the mean T {ratio1:.2f}; written over spells {ratio:.2f}")
    V1.append(0.8 <= ratio <= 1.6); V2.append(n_s - 0.25 <= m <= nbar + 0.08)
    if c == 1:
        dk = [dep[burn:][k[burn:] == j].mean() for j in range(3)]
        print("  depth held by third: " + "  ".join(f"{dk[j]:.3f} (n_k {nk[j]:.3f}, band [{nk[j] - 0.5:.3f}, {nk[j] + 0.25:.3f}])" for j in range(3)))
        V3 = all(nk[j] - 0.5 <= dk[j] <= nk[j] + 0.25 for j in range(3))
V = {'S1': all(V1), 'S2': all(V2), 'S3': V3}
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
