"""NTS run 7: the bound test (plans/nts-plan.md; predictions committed first, f4e4451).
The relative humidity at Jena: its 10-minute steps shuffled (three shuffles) and walked inside the recorded range, resting
at an edge until a step carries it back, against the same steps walked freely round the ring; and, on the recorded
humidity, MBM run 3's law written over thirds of the humidity's own share. Functions as in nts5.py (the temperature
classes there are computed and not used). Run: python3 -I runs/nts/nts7.py <zip> | diff - runs/nts/run7.txt"""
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

steps = (np.diff(U) + 0.5) % 1 - 0.5; LO, HI = float(U.min()), float(U.max())
def bounded(s):
    out = np.empty(s.size + 1); x = float(U[0]); out[0] = x
    for i, d in enumerate(s.tolist()):
        x = min(max(x + d, LO), HI); out[i + 1] = x
    return out
free = lambda s: np.concatenate([[U[0]], (U[0] + np.cumsum(s)) % 1])
print("NTS run 7: the bound test")
print(f"recorded range of u {LO:.4f} to {HI:.4f}; recorded rows at the top {np.mean(U == HI):.4f}")
rng = np.random.default_rng(7); res = {'bounded': {c: [] for c in CAD}, 'free': {c: [] for c in CAD}}; edge = []
for s in range(3):
    st = rng.permutation(steps)
    for name, f in (('bounded', bounded), ('free', free)):
        us = f(st)
        if name == 'bounded': edge.append((np.mean(us == HI), np.mean(us == LO)))
        for c in CAD:
            u = us[::c]; burn = u.size // 10; g, Tall, _ = law(u); dep, mr = cycle(u); m = dep[burn:].mean()
            res[name][c].append((mr * J(2 ** m) / (np.pi ** 2 / (8 * np.exp(np.interp(m, g, np.log(Tall))))), m - cross(g, np.pi ** 2 / (8 * Tall))))
print("bounded walks: share of acts resting at saturation " + ", ".join(f"{a:.4f}" for a, b in edge) + "; at the least " + ", ".join(f"{b:.4f}" for a, b in edge))
for name in res:
    print(f"\n{name}: miss rate over the law's from the mean T, mean (range); depth found less n_m, mean")
    for c in CAD:
        r = [x[0] for x in res[name][c]]
        print(f"  cadence {c}: {np.mean(r):.2f} ({min(r):.2f} to {max(r):.2f}); {np.mean([x[1] for x in res[name][c]]):+.3f}")
qa, qb = np.quantile(U, [1 / 3, 2 / 3]); hcls = np.where(U <= qa, 0, np.where(U <= qb, 1, 2))
print(f"\nthe law written by thirds of the humidity's share, cut at u {qa:.4f} and {qb:.4f}")
V3 = []; V4 = []
for c in CAD:
    u = U[::c]; k = hcls[::c]; burn = u.size // 10
    p = np.array([np.mean(k[burn:] == j) for j in range(3)]); p = p / p.sum()
    g, Tall, Tk = law(u, k); rk = np.pi ** 2 / (8 * Tk); R = (p[:, None] * rk).sum(0)
    n_m = cross(g, np.pi ** 2 / (8 * Tall)); n_s = cross(g, R)
    Tn = [float(np.exp(np.interp(n_m, g, np.log(Tk[j])))) for j in range(3)]
    dep, mr = cycle(u); m = dep[burn:].mean()
    ratio = mr * J(2 ** m) / np.exp(np.interp(m, g, np.log(R)))
    ratio1 = mr * J(2 ** m) / (np.pi ** 2 / (8 * np.exp(np.interp(m, g, np.log(Tall)))))
    print(f"  cadence {c}: n_m {n_m:.3f}, n_s {n_s:.3f}, depth {m:.3f}; mean acts to leave at n_m from the thirds (driest, middle, nearest"
          f" saturation) {Tn[0]:.1f} {Tn[1]:.1f} {Tn[2]:.1f}; miss rate over the law's from the mean T {ratio1:.2f}, written by the thirds {ratio:.2f}")
    V3.append(Tn[2] > Tn[0]); V4.append(0.8 <= ratio <= 1.6)
mean = lambda name, c: np.mean([x[0] for x in res[name][c]])
V = {'B1': all(mean('bounded', c) > 1.6 for c in (2, 4, 8)), 'B2': all(0.8 <= mean('free', c) <= 1.6 for c in CAD), 'B3': all(V3), 'B4': all(V4)}
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
