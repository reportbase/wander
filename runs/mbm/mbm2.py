"""MBM run 2: why the depth moves less across cadences than the law gave (plans/mbm-plan.md; predictions 714cc8d).
X1 the steps' lag-1 correlation; X2 the share of misses within 3 acts of the last; X3, X4 the same cycle and law on the
stream rebuilt from its own one-act steps in shuffled order (five shuffles).
Run: python3 -I runs/mbm/mbm2.py <path to jena_climate_2009_2016.csv.zip> | diff - runs/mbm/run2.txt"""
import sys, io, zipfile, hashlib
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
iwd = [h.strip('"') for h in lines[0].split(',')].index('wd (deg)')
U = (np.array([float(l.split(',')[iwd]) for l in lines[1:]]) / 360) % 1
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
GRID = np.arange(0.25, 10.01, 0.25); CAP = 20000; CAD = (1, 2, 4, 8)
step = lambda u: (np.diff(u) + 0.5) % 1 - 0.5

def mean_exit(u, w):  # as run 1
    st = np.arange(0, u.size - 1, 10); u0 = u[st]; T = np.full(st.size, -1, np.int64); act = np.arange(st.size)
    for k in range(1, CAP + 1):
        idx = st[act] + k; ok = idx < u.size
        dd = np.abs((u[np.minimum(idx, u.size - 1)] - u0[act] + 0.5) % 1 - 0.5)
        out = ok & (dd >= w / 2); end = ~ok
        T[act[out]] = k; T[act[end]] = k - 1
        act = act[~(out | end)]
        if act.size == 0: break
    T[act] = CAP
    return T.mean()

def n_law(u):  # run 1's rule
    Ts = []
    for g in GRID:
        Ts.append(mean_exit(u, 2.0 ** -g))
        if Ts[-1] < np.pi ** 2 / (8 * J(2.0 ** g)) and len(Ts) > 1: break
    Ts = np.array(Ts); f = np.log(Ts) - np.log(np.pi ** 2 / (8 * J(2.0 ** GRID[:len(Ts)])))
    i = np.nonzero(f < 0)[0][0]; g0, g1 = GRID[i - 1], GRID[i]
    return g0 + (g1 - g0) * f[i - 1] / (f[i - 1] - f[i]), GRID[:len(Ts)], Ts

def cycle(u):  # as run 1, the act of each miss kept
    N = u.size; n = 0; b = 0; d = 0.0; dep = np.zeros(N, np.int64); miss = []; sJ = 0.0; burn = N // 10
    for t in range(N):
        x = u[t]; n2 = 2.0 ** n
        mid = (b + 0.5) / n2; s2 = np.floor(((x - mid) % 1) * 2 * n2)
        hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = J(n2); dep[t] = n
        if t >= burn: sJ += jn
        if hold:
            d += jn / (1 - jn)
            if np.rint(d) > n: b = 2 * b + (int(np.floor(x * 2 * n2)) & 1); n += 1
        else:
            if t >= burn: miss.append(t)
            d = max(d - 1, 0.0); b //= 2; n -= 1
    miss = np.array(miss); m = dep[burn:].mean()
    return m, miss.size / sJ, np.mean(np.diff(miss) <= 3)

def ratio(m, mr, g, Ts):
    Tm = np.exp(np.interp(m, g, np.log(Ts))); return mr * J(2 ** m) / (np.pi ** 2 / (8 * Tm))

def lag1(s): return np.corrcoef(s[:-1], s[1:])[0, 1]

print("MBM run 2: why the depth moves less across cadences than the law gave")
print("\nthe stream as recorded")
r1 = {}; rec = {}
for c in CAD:
    u = U[::c]; s = step(u); r1[c] = lag1(s)
    nm, g, Ts = n_law(u); m, mr, rc = cycle(u); rec[c] = (nm, m, rc, ratio(m, mr, g, Ts))
    print(f"cadence {c}: step spread {s.std():.4f}, lag-1 corr {r1[c]:+.4f}; n_m {nm:.3f}, depth {m:.3f} ({m - nm:+.3f});"
          f" misses within 3 acts of the last {rc:.3f}; miss rate / law's {rec[c][3]:.2f}")
rng = np.random.default_rng(2); s1 = step(U); sh = {c: [] for c in CAD}
print("\nthe same one-act steps in shuffled order (five shuffles)")
for k in range(5):
    us = (U[0] + np.concatenate([[0], np.cumsum(rng.permutation(s1))])) % 1
    for c in CAD:
        u = us[::c]; nm, g, Ts = n_law(u); m, mr, rc = cycle(u); sh[c].append((nm, m, rc, ratio(m, mr, g, Ts), lag1(step(u))))
for c in CAD:
    a = np.array(sh[c])
    print(f"cadence {c}: lag-1 corr {a[:, 4].mean():+.4f}; n_m {' '.join(f'{x:.3f}' for x in a[:, 0])}; depth "
          f"{' '.join(f'{x:.3f}' for x in a[:, 1])}; offsets {' '.join(f'{x:+.3f}' for x in a[:, 1] - a[:, 0])};"
          f" within 3 acts {a[:, 2].mean():.3f}; ratio {a[:, 3].mean():.2f}")
lc = np.log2(CAD)
sl = [np.polyfit(lc, [sh[c][k][1] for c in CAD], 1)[0] - np.polyfit(lc, [sh[c][k][0] for c in CAD], 1)[0] for k in range(5)]
srec = np.polyfit(lc, [rec[c][1] for c in CAD], 1)[0] - np.polyfit(lc, [rec[c][0] for c in CAD], 1)[0]
print(f"\nslope of depth found minus slope of n_m against log2 cadence: recorded {srec:+.4f}; shuffled "
      f"{' '.join(f'{x:+.4f}' for x in sl)} (mean {np.mean(sl):+.4f})")
V = {'X1': r1[1] < 0 and abs(r1[8]) < abs(r1[1]),
     'X2': all(rec[a][2] > rec[b][2] for a, b in zip(CAD, CAD[1:])),
     'X3': abs(np.mean(sl)) <= 0.05 and all(nm - 0.5 <= m <= nm + 0.25 for c in CAD for nm, m, *_ in sh[c]),
     'X4': all(0.8 <= np.mean([x[3] for x in sh[c]]) <= 1.6 for c in CAD)}
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
