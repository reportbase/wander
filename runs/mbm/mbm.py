"""MBM: the moving byte on a measured stream (plans/mbm-plan.md; predictions committed first, 9bcf517).
The wind's direction at Jena, 10-minute rows 2009-2016; u = wd/360, the equal-heat share of the slope north over east.
First the depth n_m from the stream's own first passages: where the mean acts T to leave a slot of width 2^-n from its
middle cross pi^2/(8 J(2^n)). Then MBY's cycle (a bit added after a hold, the finest dropped after a miss, its depth by
its own count at its own J), at cadences of 1, 2, 4 and 8 rows.
Run: python3 -I runs/mbm/mbm.py <path to jena_climate_2009_2016.csv.zip> | diff - runs/mbm/run1.txt"""
import sys, io, zipfile, hashlib, datetime
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
z = zipfile.ZipFile(io.BytesIO(raw)); lines = z.read('jena_climate_2009_2016.csv').decode().splitlines()
head = [h.strip('"') for h in lines[0].split(',')]; iwd, iwv = head.index('wd (deg)'), head.index('wv (m/s)')
rows = [l.split(',') for l in lines[1:]]
wd = np.array([float(r[iwd]) for r in rows]); wv = np.array([float(r[iwv]) for r in rows])
tt = np.array([datetime.datetime.strptime(r[0], '%d.%m.%Y %H:%M:%S').timestamp() for r in rows])
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
dt = np.diff(tt)
print("MBM: the moving byte on the Jena wind direction")
print(f"rows {len(wd)}; clock steps of 10 min {np.sum(dt == 600)}, other {np.sum(dt != 600)} (repeats {np.sum(dt == 0)},"
      f" backwards {np.sum(dt < 0)}, gaps over 10 min {np.sum(dt > 600)}); bad speeds {np.sum(wv < 0)}")
uw = np.unique(wd); res = np.min(np.diff(uw))
print(f"direction: {uw.size} distinct values, finest spacing {res:.3g} deg = 2^-{np.log2(360 / res):.2f} of the turn")
U = (wd / 360) % 1
GRID = np.arange(0.25, 10.01, 0.25); CAP = 20000

def mean_exit(u, w):
    st = np.arange(0, u.size - 1, 10); u0 = u[st]; T = np.full(st.size, -1, np.int64); act = np.arange(st.size)
    for k in range(1, CAP + 1):
        idx = st[act] + k; ok = idx < u.size
        dd = np.abs((u[np.minimum(idx, u.size - 1)] - u0[act] + 0.5) % 1 - 0.5)
        out = ok & (dd >= w / 2); end = ~ok
        T[act[out]] = k; T[act[end]] = k - 1
        act = act[~(out | end)]
        if act.size == 0: break
    cens = act.size; T[act] = CAP
    return T.mean(), cens

def cycle(u):
    N = u.size; n = 0; b = 0; d = 0.0; agree = 0; dep = np.zeros(N, np.int64); wt = np.zeros(64, np.int64)
    life = np.zeros(64); cnt = np.zeros(64); misses = 0; sJ = 0.0; burn = N // 10
    for t in range(N):
        x = u[t]; n2 = 2.0 ** n
        truth = np.floor(x * n2) == b
        mid = (b + 0.5) / n2; s2 = np.floor(((x - mid) % 1) * 2 * n2)
        hold = (s2 == 0) or (s2 == 2 * n2 - 1)
        agree += hold == truth; jn = J(n2); dep[t] = n
        if t >= burn: misses += not hold; sJ += jn
        if hold:
            d += jn / (1 - jn)
            if np.rint(d) > n:
                b = 2 * b + (int(np.floor(x * 2 * n2)) & 1); n += 1; wt[n] = t
        else:
            d = max(d - 1, 0.0)
            if t >= burn: life[n] += t - wt[n]; cnt[n] += 1
            b //= 2; n -= 1
    return dep, agree, misses / sJ, life, cnt

nm, depth, out = [], [], {}
for c in (1, 2, 4, 8):
    u = U[::c]
    Ts = []; cs = []
    for g in GRID:
        T, ce = mean_exit(u, 2.0 ** -g); Ts.append(T); cs.append(ce)
        if T < np.pi ** 2 / (8 * J(2.0 ** g)) and g > 0.25 and len(Ts) > 1: break
    Ts = np.array(Ts); tg = np.pi ** 2 / (8 * J(2.0 ** GRID[:len(Ts)])); f = np.log(Ts) - np.log(tg)
    i = np.nonzero(f < 0)[0][0]; g0, g1 = GRID[i - 1], GRID[i]
    n_m = g0 + (g1 - g0) * f[i - 1] / (f[i - 1] - f[i])
    dep, agree, mr, life, cnt = cycle(u); burn = u.size // 10; m = dep[burn:].mean()
    nm.append(n_m); depth.append(m); out[c] = (dep, agree, u.size, life, cnt)
    print(f"\ncadence {c} ({10 * c} min), {u.size} acts")
    print("  mean acts to leave a slot from its middle, against pi^2/(8 J(2^n)):")
    print("  " + "  ".join(f"n {g:.2f}: {T:.1f}/{t:.1f}" + (f" ({ce} capped)" if ce else "") for g, T, t, ce in zip(GRID, Ts, tg, cs)))
    print(f"  n_m (the law on the stream's first passages) {n_m:.3f}; band [{n_m - 0.5:.3f}, {n_m + 0.25:.3f}]")
    print(f"  mean depth held (after the first tenth) {m:.3f}, found - n_m {m - n_m:+.3f}; misses / J {mr:.3f}")
    print(f"  depth reached: max {dep.max()}, acts at 8 bits or more {np.mean(dep[burn:] >= 8):.4f}")
    print(f"  count against address: {agree} of {u.size} acts agree")
    print("  mean life of bits (drops): " + "  ".join(f"bit {j}: {life[j] / cnt[j]:.0f} ({int(cnt[j])})" for j in range(1, 12) if cnt[j] >= 20))
lc = np.log2([1, 2, 4, 8]); sd = np.polyfit(lc, depth, 1)[0]; sm = np.polyfit(lc, nm, 1)[0]
print(f"\nslope against log2 cadence: depth found {sd:.4f}, n_m {sm:.4f}, difference {sd - sm:+.4f}")
dep = out[1][0]; burn = dep.size // 10; v = wv[burn:]; dd = dep[burn:]; good = v >= 0
q1, q2 = np.quantile(v[good], [1 / 3, 2 / 3])
th = [dd[good & (v <= q1)].mean(), dd[good & (v > q1) & (v <= q2)].mean(), dd[good & (v > q2)].mean()]
print(f"wind speed thirds (cut at {q1:.2f}, {q2:.2f} m/s): mean depth {th[0]:.3f}, {th[1]:.3f}, {th[2]:.3f}")
V = {'Z1': all(n - 0.5 <= m <= n + 0.25 for n, m in zip(nm, depth)), 'Z2': abs(sd - sm) <= 0.05,
     'Z3': all(o[1] == o[2] for o in out.values()), 'Z4': th[0] < th[1] < th[2]}
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
