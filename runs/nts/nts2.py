"""NTS run 2: the measured pair (plans/nts-plan.md; predictions committed first, e4803cd).
The relative humidity at Jena, u = (2/pi) atan(VPact/VPmax), against each pressure read against its own median,
u = (2/pi) atan(VP/median). The law's depth n_m from each stream's own first passages (no cycle); then RTM's moved-pivot
cycle on each, at cadences of 1, 2, 4, 8 rows, the first tenth burned. The count is checked against the truth in exact
rational arithmetic on the values the cycle reads. Run: python3 -I runs/nts/nts2.py <zip> | diff - runs/nts/run2.txt"""
import sys, io, zipfile, hashlib
from fractions import Fraction as F
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
H = [h.strip('"') for h in lines[0].split(',')]
col = lambda name: np.array([float(l.split(',')[H.index(name)]) for l in lines[1:]])
vmax, vact = col('VPmax (mbar)'), col('VPact (mbar)')
S = {'humidity': 2 / np.pi * np.arctan(vact / vmax), 'VPact': 2 / np.pi * np.arctan(vact / np.median(vact)),
     'VPmax': 2 / np.pi * np.arctan(vmax / np.median(vmax))}
SAT = vact >= vmax
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2

def mean_leave(u, w, starts):
    out = []
    for s in starts:
        L = 64
        while True:
            hit = np.nonzero(np.abs(u[s + 1:s + 1 + L] - u[s]) > w / 2)[0]
            if hit.size: out.append(hit[0] + 1); break
            if s + 1 + L >= u.size: break
            L *= 4
    return np.mean(out)

def n_m(u):
    starts = np.arange(0, u.size - 5000, max(1, u.size // 4000)); ns = np.arange(1.0, 9.01, 0.5)
    g = np.array([np.log(mean_leave(u, 2.0 ** -n, starts)) - np.log(np.pi ** 2 / (8 * J(2 ** n))) for n in ns])
    i = np.nonzero(np.diff(np.sign(g)))[0][0]
    return ns[i] - g[i] * (ns[i + 1] - ns[i]) / (g[i + 1] - g[i])

def cycle(u, sat):
    N = u.size; burn = N // 10; n = 0; p = F(1, 2); pf = 0.5; d = 0.0; sn = 0.0; agree = 0; satn = satin = 0
    for t in range(N):
        x = u[t]; n2 = 2.0 ** n; w = 1 / n2
        s2 = np.floor(((x - pf) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1)
        dx = (F(x) - p + F(1, 2)) % 1 - F(1, 2); half = F(1, 2 ** (n + 1))
        truth = (n == 0) or (-half <= dx < half)
        agree += hold == truth
        if t >= burn:
            sn += n
            if sat[t]:
                satn += 1; dn = (F(1, 2) - p + F(1, 2)) % 1 - F(1, 2); satin += (n == 0) or (-half <= dn < half)
        jn = J(n2)
        if hold:
            d += jn / (1 - jn)
            if np.rint(d) > n:
                p = (p + (F(1, 2 ** (n + 2)) if dx >= 0 else -F(1, 2 ** (n + 2)))) % 1; pf = float(p); n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
    return sn / (N - burn), agree, N, satn, satin

print("NTS run 2: the measured pair at Jena; the humidity VPact/VPmax against each pressure read against its median")
print("cadence | n_m: humidity  VPact  VPmax | depth: humidity  VPact  VPmax | depth - n_m: humidity  VPact  VPmax |"
      " hum - VPmax (law) | VPact - hum (law)")
V = dict(M1=True, M2=True, M3=True, M4=True); notes = []
for c in (1, 2, 4, 8):
    nm = {k: n_m(u[::c]) for k, u in S.items()}
    res = {k: cycle(u[::c], SAT[::c]) for k, u in S.items()}
    dp = {k: res[k][0] for k in S}
    print(f"{c:7d} |     {nm['humidity']:.3f}  {nm['VPact']:.3f}  {nm['VPmax']:.3f} |"
          f"        {dp['humidity']:.3f}  {dp['VPact']:.3f}  {dp['VPmax']:.3f} |"
          f"              {dp['humidity'] - nm['humidity']:+.3f}  {dp['VPact'] - nm['VPact']:+.3f}  {dp['VPmax'] - nm['VPmax']:+.3f} |"
          f" {dp['humidity'] - dp['VPmax']:+.3f} ({nm['humidity'] - nm['VPmax']:+.3f}) | {dp['VPact'] - dp['humidity']:+.3f}"
          f" ({nm['VPact'] - nm['humidity']:+.3f})")
    V['M1'] &= all(-0.5 <= dp[k] - nm[k] <= 0.25 for k in S); V['M2'] &= dp['humidity'] > dp['VPmax']
    if c in (1, 2): V['M3'] &= dp['VPact'] > dp['humidity']
    V['M4'] &= all(res[k][1] == res[k][2] for k in S)
    notes.append(f"cadence {c}: count agrees " + ", ".join(f"{k} {res[k][1]} of {res[k][2]}" for k in S)
                 + f"; humidity at saturation {res['humidity'][3]} settled acts, the kept slot holding the nexus in {res['humidity'][4]}")
print("\n".join(notes))
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
