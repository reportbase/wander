"""NTS run 5: the humidity's spells (plans/nts-plan.md; predictions committed first, 0a29696).
The relative humidity at Jena, u = (2/pi) atan(VPact/VPmax), read by run 2's moved-pivot cycle; MBM run 3's law written
over spells, the spells classed by thirds of |T(t+3) - T(t-3)|, how far the air temperature moves across the hour about
the act; and the humidity rebuilt from its own 10-minute steps in shuffled order (five shuffles).
Run: python3 -I runs/nts/nts5.py <zip> | diff - runs/nts/run5.txt"""
import sys, io, zipfile, hashlib, math
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
H = [h.strip('"') for h in lines[0].split(',')]
col = lambda name: np.array([float(l.split(',')[H.index(name)]) for l in lines[1:]])
vmax, vact, TC = col('VPmax (mbar)'), col('VPact (mbar)'), col('T (degC)')
U = 2 / np.pi * np.arctan(vact / vmax)
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
GRID = np.arange(0.25, 10.01, 0.25); CAP = 20000; CAD = (1, 2, 4, 8)
dT = np.full(U.size, -1.0); dT[3:-3] = np.abs(TC[6:] - TC[:-6])
q1, q2 = np.quantile(dT[dT >= 0], [1 / 3, 2 / 3])
cls = np.where(dT < 0, -1, np.where(dT <= q1, 0, np.where(dT <= q2, 1, 2)))

def exits(u, w):  # MBM run 3's: each start's acts to leave a slot of width w from its middle, starts every 10th act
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

def cross(g, rate):  # MBM run 3's: where a rate rising with n meets J, log-linear
    f = np.log(rate) - np.log(J(2.0 ** g))
    i = np.nonzero(f > 0)[0]
    if i.size == 0: return np.nan
    i = i[0]
    if i == 0: return g[0]
    return g[i - 1] + (g[i] - g[i - 1]) * (-f[i - 1]) / (f[i] - f[i - 1])

def cycle(u):  # run 2's moved-pivot cycle; depth each act, misses over the summed J after the first tenth
    N = u.size; burn = N // 10; n = 0; p = 0.5; d = 0.0; dep = np.zeros(N, np.int64); misses = 0; sJ = 0.0
    for t in range(N):
        x = float(u[t]); n2 = 2.0 ** n
        s2 = math.floor(((x - p) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = Jf(n2); dep[t] = n
        if t >= burn: misses += not hold; sJ += jn
        dx = (x - p + 0.5) % 1 - 0.5
        if hold:
            d += jn / (1 - jn)
            if round(d) > n: p = (p + (1 / 2 ** (n + 2) if dx >= 0 else -1 / 2 ** (n + 2))) % 1; n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
    return dep, misses / sJ

def law(u, k=None):
    Tall, Tk = [], [[], [], []]
    for g in GRID:
        st, T = exits(u, 2.0 ** -g); Tall.append(T.mean())
        if k is not None:
            for j in range(3): Tk[j].append(T[k[st] == j].mean())
            if all(np.pi ** 2 / (8 * Tk[j][-1]) > J(2.0 ** g) for j in range(3)) and len(Tall) > 1: break
        elif np.pi ** 2 / (8 * Tall[-1]) > J(2.0 ** g) and len(Tall) > 1: break
    return GRID[:len(Tall)], np.array(Tall), np.array(Tk)

print("NTS run 5: the humidity's spells, classed by thirds of how far the temperature moves across the hour")
print(f"thirds cut at {q1:.2f} and {q2:.2f} degC")
V1 = []; V2 = []; V3 = None
for c in CAD:
    u = U[::c]; k = cls[::c]; burn = u.size // 10
    p = np.array([np.mean(k[burn:] == j) for j in range(3)]); p = p / p.sum()
    g, Tall, Tk = law(u, k); rk = np.pi ** 2 / (8 * Tk)
    n_m = cross(g, np.pi ** 2 / (8 * Tall)); R = (p[:, None] * rk).sum(0); n_s = cross(g, R)
    nk = [cross(g, rk[j]) for j in range(3)]; nbar = float(np.dot(p, nk))
    dep, mr = cycle(u); m = dep[burn:].mean()
    ratio = mr * J(2 ** m) / np.exp(np.interp(m, g, np.log(R)))
    ratio1 = mr * J(2 ** m) / (np.pi ** 2 / (8 * np.exp(np.interp(m, g, np.log(Tall)))))
    print(f"\ncadence {c} ({10 * c} min); shares of the thirds (still, middle, turning) {' '.join(f'{x:.3f}' for x in p)}")
    print(f"  n_m {n_m:.3f}; n_s {n_s:.3f} (fast spells); n_k {' '.join(f'{x:.3f}' for x in nk)}, n-bar {nbar:.3f} (slow spells)")
    print(f"  depth found {m:.3f}; band [{n_s - 0.25:.3f}, {nbar + 0.08:.3f}]")
    print(f"  cycle's miss rate over the law's: from the mean T {ratio1:.2f}; written over spells {ratio:.2f}")
    V1.append(0.8 <= ratio <= 1.6); V2.append(n_s - 0.25 <= m <= nbar + 0.08)
    if c == 1:
        dk = [dep[burn:][k[burn:] == j].mean() for j in range(3)]
        print("  depth held by third: " + "  ".join(f"{dk[j]:.3f} (n_k {nk[j]:.3f})" for j in range(3)))
        V3 = all(nk[j] - 0.5 <= dk[j] <= nk[j] + 0.25 for j in range(3))
rng = np.random.default_rng(5); steps = (np.diff(U) + 0.5) % 1 - 0.5; sh = {c: [] for c in CAD}; shm = {c: [] for c in CAD}
for s in range(5):
    us = np.concatenate([[U[0]], (U[0] + np.cumsum(rng.permutation(steps))) % 1])
    for c in CAD:
        u = us[::c]; burn = u.size // 10; g, Tall, _ = law(u); dep, mr = cycle(u); m = dep[burn:].mean()
        sh[c].append(mr * J(2 ** m) / (np.pi ** 2 / (8 * np.exp(np.interp(m, g, np.log(Tall)))))); shm[c].append(m - cross(g, np.pi ** 2 / (8 * Tall)))
print("\nshuffled steps (five shuffles): miss rate over the law's from the mean T, mean (range); depth found less n_m, mean")
for c in CAD: print(f"  cadence {c}: {np.mean(sh[c]):.2f} ({min(sh[c]):.2f} to {max(sh[c]):.2f}); {np.mean(shm[c]):+.3f}")
V = {'H1': all(V1), 'H2': all(V2), 'H3': V3, 'H4': all(0.8 <= np.mean(sh[c]) <= 1.6 for c in CAD)}
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
