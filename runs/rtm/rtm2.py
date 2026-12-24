"""RTM run 2: the two routes on the Jena wind's direction (plans/rtm-plan.md; predictions committed first, 43a9454).
P, the paint moved (MBM run 1's cycle), and V, the pivot moved (run 1's), at cadences of 1, 2, 4, 8 rows; the stream's
spell limits n_s and n-bar are MBM run 3's. V's truth is tested in whole numbers, its slot half-open
as the read's (corrected after the first run, whose open slot counted ties at the lower edge as misses). Run: python3 -I runs/rtm/rtm2.py <zip> | diff - runs/rtm/run2.txt"""
import sys, io, zipfile, hashlib
import numpy as np
raw = open(sys.argv[1], 'rb').read()
assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
iwd = [h.strip('"') for h in lines[0].split(',')].index('wd (deg)')
WD = np.array([float(l.split(',')[iwd]) for l in lines[1:]]); U = (WD / 360) % 1
CD = np.rint(WD * 100).astype(np.int64) % 36000; PD = 1 << 50  # centidegrees; the pivot over 2^50
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
NS = {1: 1.891, 2: 1.696, 4: 1.515, 8: 1.350}; NB = {1: 2.022, 2: 1.804, 4: 1.600, 8: 1.405}  # MBM run 3

def cycle(u, route, cd):
    N = u.size; burn = N // 10; n = 0; b = 0; p = 0.5; pn = PD // 2; ties = 0; d = 0.0; dep = np.zeros(N); agree = 0; miss = []; mis = 0; sJ = 0.0
    for t in range(N):
        x = u[t]; n2 = 2.0 ** n; w = 1 / n2
        mid = (b + 0.5) / n2 if route == 'P' else p
        s2 = np.floor(((x - mid) % 1) * 2 * n2)
        hold = (s2 == 0) or (s2 == 2 * n2 - 1)
        if route == 'P': truth = (n == 0) or np.floor(x * n2) == b
        else:  # exact, in whole numbers: x is centidegrees over 36000, p a dyadic fraction; the slot [p - w/2, p + w/2)
            num = (int(cd[t]) * PD - pn * 36000) % (36000 * PD); half = 36000 * PD // (2 << n) if n else 0
            truth = (n == 0) or num < half or num >= 36000 * PD - half
            ties += (n > 0) and (num == 36000 * PD - half)
        agree += hold == truth; dep[t] = n; jn = J(n2)
        if t >= burn:
            sJ += jn
            if not hold: miss.append(t)
        if hold:
            d += jn / (1 - jn)
            if np.rint(d) > n:
                if route == 'P': b = 2 * b + (int(np.floor(x * 2 * n2)) & 1)
                else:
                    q = PD >> (n + 2); s_ = 1 if circ(x - p) >= 0 else -1
                    pn = (pn + s_ * q) % PD; p = pn / PD
                n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
            if route == 'P': b //= 2
    miss = np.array(miss)
    return dep[burn:].mean(), np.mean(np.diff(miss) <= 3), miss.size, miss.size / sJ, agree, N, ties

print("RTM run 2: the two routes on the Jena wind's direction (P the paint moved, V the pivot moved)")
print("cadence | P depth  bursts  misses  misses/J | V depth  bursts  misses  misses/J | V - P  | V band [n_s - 0.09, n-bar + 0.09]")
out = {}
for c in (1, 2, 4, 8):
    u = U[::c]; out[c] = {r: cycle(u, r, CD[::c]) for r in 'PV'}
    P_, V_ = out[c]['P'], out[c]['V']
    print(f"{c:7d} | {P_[0]:.3f}   {P_[1]:.3f}   {P_[2]:6d}  {P_[3]:.3f}    | {V_[0]:.3f}   {V_[1]:.3f}   {V_[2]:6d}  {V_[3]:.3f}    |"
          f" {V_[0] - P_[0]:+.3f} | [{NS[c] - 0.09:.3f}, {NB[c] + 0.09:.3f}] {'in' if NS[c] - 0.09 <= V_[0] <= NB[c] + 0.09 else 'out'}")
for r in 'PV': print(f"count against the truth, {r}: " + ", ".join(f"{out[c][r][4]} of {out[c][r][5]}" for c in out))
print("V's acts with the stream exactly on its slot's lower edge (kept, by the read's half-open slot): " + ", ".join(str(out[c]['V'][6]) for c in out))
V = {'Q1': all(out[c]['V'][0] > out[c]['P'][0] for c in out), 'Q2': all(out[c]['V'][1] < out[c]['P'][1] for c in out),
     'Q3': all(NS[c] - 0.09 <= out[c]['V'][0] <= NB[c] + 0.09 for c in out),
     'Q4': all(out[c][r][4] == out[c][r][5] for c in out for r in 'PV')}
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
