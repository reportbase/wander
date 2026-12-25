"""NTS run 6: the drift test (plans/nts-plan.md; predictions committed first, eb0cb36).
The relative humidity at Jena rebuilt from its own 10-minute steps three ways: signs drawn afresh (sizes kept in order),
day blocks (144 steps) shuffled, hour blocks (6) shuffled; three draws each. Each read by run 2's moved-pivot cycle at
cadences 1, 2, 4, 8 against its own law by run 5's rule (MBM run 3's exits). Functions as in nts5.py.
Run: python3 -I runs/nts/nts6.py <zip> | diff - runs/nts/run6.txt  (several minutes)"""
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

steps = (np.diff(U) + 0.5) % 1 - 0.5
sc = steps - steps.mean(); ac = [float(np.dot(sc[:-k], sc[k:]) / np.dot(sc, sc)) for k in range(1, 7)]
print("NTS run 6: the drift test; the humidity rebuilt from its own 10-minute steps")
print("recorded steps' correlation at lags 1 to 6: " + " ".join(f"{x:+.3f}" for x in ac) + f"; sum {sum(ac):+.3f}")
build = lambda s: np.concatenate([[U[0]], (U[0] + np.cumsum(s)) % 1])
def blocks(s, b, rng):
    m = s.size // b; parts = [s[i * b:(i + 1) * b] for i in range(m)]; rest = s[m * b:]
    return np.concatenate([parts[i] for i in rng.permutation(m)] + [rest])
rng = np.random.default_rng(6)
SUR = {'signs drawn afresh': lambda: np.abs(steps) * rng.choice([-1.0, 1.0], steps.size),
       'day blocks': lambda: blocks(steps, 144, rng), 'hour blocks': lambda: blocks(steps, 6, rng)}
res = {}
for name, f in SUR.items():
    res[name] = {c: [] for c in CAD}
    for draw in range(3):
        us = build(f())
        for c in CAD:
            u = us[::c]; burn = u.size // 10; g, Tall, _ = law(u); dep, mr = cycle(u); m = dep[burn:].mean(); nm = cross(g, np.pi ** 2 / (8 * Tall))
            res[name][c].append((mr * J(2 ** m) / (np.pi ** 2 / (8 * np.exp(np.interp(m, g, np.log(Tall))))), m - nm))
    print(f"\n{name}: miss rate over the law's from the mean T, mean (range); depth found less n_m, mean (range)")
    for c in CAD:
        r = [x[0] for x in res[name][c]]; o = [x[1] for x in res[name][c]]
        print(f"  cadence {c}: {np.mean(r):.2f} ({min(r):.2f} to {max(r):.2f}); {np.mean(o):+.3f} ({min(o):+.3f} to {max(o):+.3f})")
S, D = res['signs drawn afresh'], res['day blocks']
V = {'D1': ac[0] > 0 and sum(ac) > 0,
     'D2': all(0.8 <= np.mean([x[0] for x in S[c]]) <= 1.6 for c in CAD),
     'D3': all(np.mean([x[0] for x in D[c]]) > 1.6 for c in (2, 4, 8)),
     'D4': all(-0.5 <= x[1] <= 0.25 for c in CAD for x in S[c]) and abs(np.mean([x[1] for x in S[8]])) <= 0.1}
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
