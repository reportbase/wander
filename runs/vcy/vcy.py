"""VCY run 1: where the vantages part on the read-write cycle (plans/vcy-plan.md).

Run from the repository's root:  python3 runs/vcy/vcy.py
The SHV's digits by the tie-named rational cycle (float64, as FDD and GRC); the DHV's by u = arctan(s)/(pi/2), bit k the
k-th binary digit of u (float64 doubling of u, exact). Both on LIGO 1245000000 (FDD's arms d = 0..4) and GRC's GBM and
BATSE readings. Calls counted by wrapping numpy's transcendental functions. The stretch in exact fractions; the edges in
mpmath.
"""
import os, math, hashlib, urllib.request, urllib.parse, io, time
from fractions import Fraction
import numpy as np
import mpmath as mp
from gwpy.timeseries import TimeSeries
from astropy.io.votable import parse_single_table

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time(); LN2 = math.log(2.0); DEPTH = 12
VER = {}
def check(k, ok): VER[k] = VER.get(k, True) and bool(ok)

# ---------------- counting numpy's transcendental and root calls, element by element
COUNT = {}
NAMES = ["arctan", "arctan2", "tan", "sin", "cos", "sqrt", "log", "log2", "exp"]
REAL = {n: getattr(np, n) for n in NAMES}
def counting(on):
    for n in NAMES:
        if on:
            def w(*a, _f=REAL[n], _n=n, **k):
                COUNT[_n] = COUNT.get(_n, 0) + int(np.size(a[0])); return _f(*a, **k)
            setattr(np, n, w)
        else:
            setattr(np, n, REAL[n])

def digits_shv(s, depth=DEPTH):
    s = np.asarray(s, dtype=np.float64).copy(); out = np.zeros((depth, len(s)), dtype=np.uint8)
    for k in range(depth):
        b = s >= 1.0; out[k] = b
        lo = ~b; x = s[lo]; s[lo] = 2.0 * x / ((1.0 - x) * (1.0 + x))
        x = s[b]; s[b] = 0.5 * (x - 1.0 / x)
    return out
def digits_dhv(s, depth=DEPTH):
    u = np.arctan(np.asarray(s, dtype=np.float64)) / (np.pi / 2); out = np.zeros((depth, len(u)), dtype=np.uint8)
    for k in range(depth):
        u = 2.0 * u; b = u >= 1.0; out[k] = b; u = u - b
    return out
def word(dg, start, m):
    w = np.zeros(dg.shape[1], dtype=np.int64)
    for k in range(start, start + m): w = (w << 1) | dg[k]
    return w
def Hmm(idx, K, N):
    c = np.bincount(idx, minlength=K); nz = c[c > 0]; p = nz / N
    return float(-(p * np.log2(p)).sum()) + (len(nz) - 1) / (2 * N * LN2)
def est(dg):
    N = dg.shape[1]
    return np.array([m - Hmm(word(dg, 0, m), 2 ** m, N) for m in range(1, 9)]
                    + [6 - Hmm(word(dg, n, 6), 64, N) for n in range(5)]
                    + [Hmm(word(dg, 0, 7), 128, N) - Hmm(word(dg, 1, 6), 64, N)])

# ---------------- the readings
ARMS = {}
SHA = ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
       "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb")
def white(ts):
    w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
    return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)
def iqr(x):
    a, b = np.percentile(x, [25, 75]); return b - a
h = TimeSeries.read(os.path.join(CACHE, "H1-1245000000-512.hdf5")); l = TimeSeries.read(os.path.join(CACHE, "L1-1245000000-512.hdf5"))
assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == SHA
H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
ARMS["LIGO d=0"] = np.abs(L / H); ARMS["LIGO d=1"] = H * H / (L * L)
for d in (2, 3, 4):
    k = n // d * d; ARMS[f"LIGO d={d}"] = (H[:k] ** 2).reshape(-1, d).sum(1) / (L[:k] ** 2).reshape(-1, d).sum(1)
def tap(q):
    url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable", "QUERY": q})
    return parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
t = tap("SELECT name, ra, dec FROM fermigbrst")
g = sorted((str(nm), float(r_), float(d_)) for nm, r_, d_ in zip(t["name"], t["ra"], t["dec"]) if str(nm) <= "GRB261213999")
assert hashlib.sha256("".join(f"{a},{b!r},{c!r}\n" for a, b, c in g).encode()).hexdigest().startswith("e1212f14")
t = tap("SELECT trigger_num, ra, dec FROM batse4b")
bt = sorted((int(a), float(b), float(c)) for a, b, c in zip(t["trigger_num"], t["ra"], t["dec"]))
assert hashlib.sha256("".join(f"{a},{b!r},{c!r}\n" for a, b, c in bt).encode()).hexdigest().startswith("82d5e117")
for cat, rows in (("GBM", g), ("BATSE", bt)):
    ra = np.radians([r[1] for r in rows]); sd = np.sin(np.radians([r[2] for r in rows])); cd = np.sqrt(1 - sd * sd)
    x, y, z = cd * np.cos(ra), cd * np.sin(ra), sd
    ARMS[f"{cat} A"] = np.abs(y / x); ARMS[f"{cat} B"] = np.abs(z / x); ARMS[f"{cat} C"] = np.abs(z) / np.sqrt(x * x + y * y)
for k in ARMS:
    a = ARMS[k]; ARMS[k] = a[np.isfinite(a) & (a > 0)]
say("VCY run 1: the cycle's bookkeeping by the slopes' route and the angle doubling's")
say(f"readings: LIGO 1245000000 (sha256 as FDD), GBM and BATSE (as GRC); {sum(len(a) for a in ARMS.values())} slopes in {len(ARMS)} arms")

# ---------------- V1, V2, V3
say("\nV1-V3, by arm: readings with any digit differing to depth 12; the largest gap in the 14 estimates; calls per reading")
diff_total = 0; calls = {"SHV": {}, "DHV": {}}; nread = 0
for k, s in ARMS.items():
    COUNT.clear(); counting(True); A = digits_shv(s); counting(False); cs = dict(COUNT)
    COUNT.clear(); counting(True); B = digits_dhv(s); counting(False); cd_ = dict(COUNT)
    for nm, c in cs.items(): calls["SHV"][nm] = calls["SHV"].get(nm, 0) + c
    for nm, c in cd_.items(): calls["DHV"][nm] = calls["DHV"].get(nm, 0) + c
    nread += len(s)
    dif = np.any(A != B, axis=0); kdiff = int(dif.sum()); diff_total += kdiff
    ea, eb = est(A), est(B); gap = float(np.max(np.abs(ea - eb))); N = len(s)
    bound = 2 * kdiff * math.log2(N) / N
    ok2 = (gap == 0.0) if kdiff == 0 else (gap <= bound)
    check("V2", ok2)
    first = int(np.argmax(np.any(A != B, axis=1))) + 1 if kdiff else 0
    say(f"  {k:10s} N = {N:8d}: differing {kdiff}" + (f" (first at digit {first}; e.g. s = {s[dif][0]!r})" if kdiff else "")
        + f"; largest gap {gap:.1e}" + (f" (bound {bound:.1e})" if kdiff else " (identical counts)") + f": V2 {'held' if ok2 else 'FAILED'}")
check("V1", diff_total < 10)
say(f"V1: {diff_total} readings of {nread} differ anywhere to depth 12 (fewer than 10 predicted): {'held' if diff_total < 10 else 'FAILED'}")
ps = {k: v / nread for k, v in calls["SHV"].items()}; pd = {k: v / nread for k, v in calls["DHV"].items()}
say(f"V3: per reading, SHV {ps or 'no call'}; DHV {pd} and pi once")
check("V3", not calls["SHV"] and abs(pd.get("arctan", 0) - 1) < 1e-12 and set(pd) == {"arctan"})
say(f"V3: {'held' if VER['V3'] else 'FAILED'}")

# ---------------- V4, the stretch in exact fractions
say("\nV4: the stretch in exact fractions")
rng = np.random.default_rng(20261215)
def T(s): return 2 * s / (1 - s * s) if s < 1 else (s - 1 / s) / 2
def dT(s): return 2 * (1 + T(s) ** 2) / (1 + s * s)
ORBITS, PASSES = 10 ** 4, 30
ok = True; done_passes = PASSES; t4 = time.time(); bad = 0
for o in range(ORBITS):
    w = int(rng.integers(1, 2 ** 60, dtype=np.uint64)); s0 = Fraction(2 ** 60 - w, w)   # the chord share h = w/2^60
    s = s0; prod = Fraction(1)
    for p in range(PASSES):
        if s == 1 or s == 0: break
        # the derivative, exactly: on both branches T'(s) is the rational below; checked against the quotient rule
        d_exact = (2 * (1 + s * s) / (1 - s * s) ** 2) if s < 1 else (1 + 1 / (s * s)) / 2
        if d_exact != dT(s): bad += 1
        prod *= d_exact; s = T(s)
        if s.numerator.bit_length() > 200000:
            done_passes = min(done_passes, p + 1); break
    else:
        p = PASSES - 1
    if prod != Fraction(2) ** (p + 1) * (1 + s * s) / (1 + s0 * s0): ok = False
    if time.time() - t4 > 900: ORBITS = o + 1; break
say(f"  {ORBITS} orbits from fair 60-bit words (s0 = (1 - h)/h, h = w/2^60), up to {PASSES} passes; exact rationals stopped at "
    f"{done_passes} passes where a numerator passed 200,000 bits (each pass about doubles it)")
say(f"  T'(s) = 2(1 + T(s)^2)/(1 + s^2) on every pass of every orbit: {bad == 0}; product of T' over the passes = 2^n (1 + s_n^2)/(1 + s_0^2) exactly: {ok}")
say("  so the mean log-stretch is ln 2 + [ln(1 + s_n^2) - ln(1 + s_0^2)]/n on every orbit, exactly; the DHV's doubling u -> 2u - bit has derivative 2 at every pass")
check("V4", ok and bad == 0)
say(f"V4: {'held' if VER['V4'] else 'FAILED'}")

# ---------------- V5, the edges
say("\nV5: the Cauchy's slot edges to depth 8")
# built level by level as the plan says, one root a new edge: a level's new edges are the half-step below (x/(1 + r))
# and the step above (x + r) of the previous level's new edges, r = sqrt(1 + x^2) taken once for each new edge made.
# (run1_first.txt rebuilt every old edge again at each level: 494 roots for the same 255 edges, a fault in the check.)
mp.mp.dps = 40; roots = 0
def rt(x):
    global roots; roots += 1; return mp.sqrt(1 + x * x)
allE = {mp.mpf(1)}; newest = [mp.mpf(1)]
for _ in range(7):
    made = []
    for x in newest:
        made.append(x / (1 + rt(x))); made.append(x + rt(x))
    allE.update(made); newest = made
e = sorted(allE)
gap = max(abs(e[j] - mp.tan((j + 1) * mp.pi / 2 ** 9)) for j in range(len(e)))
say(f"  {len(e)} edges by the undo recursion, {roots} square roots, no pi; largest gap to tan(j pi/2^9): {mp.nstr(gap, 3)}")
check("V5", len(e) == 255 and roots == 254 and gap < mp.mpf(10) ** -30)
say(f"V5: {'held' if VER['V5'] else 'FAILED'} (254 roots and 10^-30 predicted)")

say("")
for k in ("V1", "V2", "V3", "V4", "V5"): say(f"{k}: {'held' if VER.get(k) else 'FAILED'}")
say(f"KVA: {'not killed' if VER['V1'] and VER['V2'] else 'KILLED'}")
say(f"KVC: {'not killed' if VER['V3'] and VER['V4'] and VER['V5'] else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(OUT) + "\n")
