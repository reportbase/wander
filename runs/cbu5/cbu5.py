"""CBU run 5 (plans/cbu5-plan.md): bytes on the Cauchy, and the arithmetic it leaves unchanged.
Predictions and kills KC5A, KC5I, KC5D committed before this script (PR 1133).

Run from the repository's root:  python3 runs/cbu5/cbu5.py
Part A: SymPy for the identities; fractions.Fraction for the arithmetic, exact; mpmath at 60 digits for the share
phi = (2/pi) arctan s, the writer's referee, named. Part I: SymPy for the half-Cauchy's push under s -> s (+) c; mpmath
at 30 digits for the rivals' total variation. Part C: mpmath at 50 digits, the rivals' distribution functions at the
edges tan(j pi / 512). Parts D and M: BIT run 1's loaders (from runs/bit/bit.py by name, as runs 1, 2 and 4 did); the
reference floor(2304 phi) at 50 digits once, floor(K phi) = floor(2304 phi) // (2304 / K) for K dividing 2304.
"""
import ast, os, re, math, hashlib, urllib.request, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CBU run 5"); say("")

def H(p):
    p = np.asarray(p, dtype=float); p = p[p > 0]; return float(-(p * np.log2(p)).sum())

# ================================================================ Part A
say("Part A: the arithmetic, under no law")
a, b, t, s = sp.symbols("a b t s", real=True)
w = lambda x: (1 + sp.I * x) / (1 - sp.I * x)
A1 = {
    "w(a (+) b) = w(a) w(b), no wrap": sp.simplify(w((a + b) / (1 - a * b)) - w(a) * w(b)) == 0,
    "w(-1/t) = -w(t), the wrap": sp.simplify(w(-1 / t) + w(t)) == 0,
    "w(2s/((1-s)(1+s))) = w(s)^2": sp.simplify(w(2 * s / ((1 - s) * (1 + s))) - w(s)**2) == 0,
    "w((s - 1/s)/2) = -w(s)^2": sp.simplify(w((s - 1 / s) / 2) + w(s)**2) == 0,
    "w(T3) = w(s)^3": sp.simplify(w((3 * s - s**3) / (1 - 3 * s**2)) - w(s)**3) == 0,
    "w(-1/T3) = -w(s)^3": sp.simplify(w(-(1 - 3 * s**2) / (3 * s - s**3)) + w(s)**3) == 0}
for k, v in A1.items(): say(f"A1 {k}: {v}")
V["A1"] = all(A1.values())

def byte_fr(x, m=8):                  # the tie-named bit cycle on an exact rational
    idx = 0
    for _ in range(m):
        if x < 1: idx = 2 * idx; x = 2 * x / ((1 - x) * (1 + x))
        else: idx = 2 * idx + 1; x = (x - 1 / x) / 2
    return idx
def add_fr(x, y):                     # tangent addition, wrapped within the facing
    if x * y == 1: return Fr(0)
    q = (x + y) / (1 - x * y)
    return -1 / q if x * y > 1 else q
def dbl_fr(x):
    return 2 * x / ((1 - x) * (1 + x)) if x < 1 else (x - 1 / x) / 2
def tri_fr(x):
    q = x * x
    if 3 * q < 1 or q >= 3: return (3 * x - x * q) / (1 - 3 * q)
    return -(1 - 3 * q) / (3 * x - x * q)
mp.mp.dps = 60
def phi(x): return 2 / mp.pi * mp.atan(mp.mpf(x.numerator) / x.denominator)
def check(pairs, label):
    bad = near = 0
    for x, y in pairs:
        fx, fy = phi(x), phi(y)
        for val, ref in [(add_fr(x, y), (fx + fy) % 1), (dbl_fr(x), (2 * fx) % 1), (tri_fr(x), (3 * fx) % 1)]:
            r = 256 * ref; fl = int(mp.floor(r))
            if min(r - fl, fl + 1 - r) < mp.mpf(10)**-40: near += 1; continue
            if byte_fr(val) != fl: bad += 1
    say(f"  {label}: {len(pairs)} pairs, 3 checks each: off the reference {bad}, within 1e-40 of an edge {near}")
    return bad == 0
rng = random.Random(20261214)
def rat(): return Fr(rng.randint(0, 10**6), rng.randint(1, 10**6))
A2 = check([(rat(), rat()) for _ in range(10_000)], "A2 random rationals")
def unif(): return Fr(rng.randint(1, 10**6 - 1), 10**6)
def bl(): u = unif(); return u / (1 - u)
def pa(): u = unif(); return 2 * u if u <= Fr(1, 2) else 1 / (2 * (1 - u))
def je(): return Fr(math.tan(math.pi * float(unif()) / 2)**2).limit_denominator(10**6)
A3 = True
for name, g in [("Bayes-Laplace", bl), ("Pareto", pa), ("Jeffreys", je)]:
    A3 &= check([(g(), g()) for _ in range(10_000)], f"A3 {name}")
V["A2"] = A2; V["A3"] = A3
KC5A = V["A1"] and A2 and A3
say("")

# ================================================================ Part I
say("Part I: the law the arithmetic leaves unchanged")
y, c = sp.symbols("y c", positive=True)
hc = lambda x: 2 / (sp.pi * (1 + x**2))
s1 = (y - c) / (1 + y * c)            # no wrap: y >= c
s2 = (1 + y * c) / (c - y)            # the wrap: y < c
g1 = sp.simplify(hc(s1) * sp.Abs(sp.diff(s1, y)) - hc(y))
g2 = sp.simplify(hc(s2) * sp.Abs(sp.diff(s2, y)) - hc(y))
g1 = sp.simplify(sp.refine(g1, sp.Q.positive(1 + y * c))); g2 = sp.simplify(sp.refine(g2, sp.Q.positive(1 + y * c)))
i1a = g1 == 0; i1b = g2 == 0
say(f"I1: the half-Cauchy pushed by s -> s (+) c, branch y >= c: {i1a}; branch y < c (the wrap): {i1b}")
V["I1"] = i1a and i1b
mp.mp.dps = 30
PDF = {"Bayes-Laplace": lambda x: 1 / (1 + x)**2,
       "Pareto": lambda x: mp.mpf(1) / 2 if x <= 1 else 1 / (2 * x * x),
       "Jeffreys": lambda x: 1 / (mp.pi * mp.sqrt(x) * (1 + x)),
       "Cauchy": lambda x: 2 / (mp.pi * (1 + x * x))}
def push(f, cc):
    def g(yy):
        if yy >= cc: ss = (yy - cc) / (1 + yy * cc); d = (1 + cc * cc) / (1 + yy * cc)**2
        else: ss = (1 + yy * cc) / (cc - yy); d = (1 + cc * cc) / (cc - yy)**2
        return f(ss) * d
    return g
def oplus(x, cc):
    return (x + cc) / (1 - x * cc) if x * cc < 1 else -(1 - x * cc) / (x + cc)
I2 = True
for name in ("Bayes-Laplace", "Pareto", "Jeffreys", "Cauchy"):
    f = PDF[name]; row = []
    for cc in (mp.tan(mp.pi / 8), mp.mpf(1), mp.tan(3 * mp.pi / 8)):
        g = push(f, cc)
        pts = sorted(set([mp.mpf(0), cc, mp.mpf(1), oplus(mp.mpf(1), cc)]))
        tv = mp.quad(lambda x: abs(f(x) - g(x)), pts + [mp.inf]) / 2
        row.append(tv)
        if name != "Cauchy": I2 &= tv > mp.mpf(10)**-2
    say(f"I2 {name}: total variation from its push at c = tan(pi/8), 1, tan(3pi/8): " + ", ".join(mp.nstr(v, 6) for v in row))
gBL = push(PDF["Bayes-Laplace"], mp.mpf(1))
dturn = max(abs(gBL(mp.mpf(v)) - PDF["Pareto"](mp.mpf(v))) for v in ["0.01", "0.3", "0.999", "1", "1.5", "4", "200"])
i2c = dturn < mp.mpf(10)**-20
say(f"I2: Bayes-Laplace pushed by s -> s (+) 1 (the corner's turn) against Pareto, worst at seven points {mp.nstr(dturn, 2)}: {i2c}")
V["I2"] = I2 and i2c
KC5I = V["I1"] and V["I2"]
say("")

# ================================================================ Part C
say("Part C: a rival's exact byte capacity (edges tan(j pi / 512), 50 digits)")
mp.mp.dps = 50
CDF = {"Cauchy": lambda x: 2 / mp.pi * mp.atan(x),
       "Bayes-Laplace": lambda x: x / (1 + x),
       "Pareto": lambda x: x / 2 if x <= 1 else 1 - 1 / (2 * x),
       "Jeffreys": lambda x: 2 / mp.pi * mp.atan(mp.sqrt(x))}
def mpH(p): return -sum(q * mp.log(q, 2) for q in p if q > 0)
CAP = {}; C3 = True
for name, F in CDF.items():
    Fv = [mp.mpf(0)] + [F(mp.mpf(1) if 2 * j == 256 else mp.tan(j * mp.pi / 512)) for j in range(1, 256)] + [mp.mpf(1)]
    cells = [Fv[j + 1] - Fv[j] for j in range(256)]
    Hb = mpH(cells); unf = 0; Hm = 0
    for k in range(8):
        p1 = sum(cells[j] for j in range(256) if (j >> (7 - k)) & 1)
        hk = mpH([p1, 1 - p1]); unf += 1 - hk; Hm += hk
    tc = Hm - Hb; CAP[name] = Hb
    if name != "Cauchy": C3 &= unf < mp.mpf(10)**-40 and abs((8 - Hb) - (unf + tc)) < mp.mpf(10)**-40
    say(f"  {name}: H = {mp.nstr(Hb, 10)} bits; deficit {mp.nstr(8 - Hb, 6)} = unfairness {mp.nstr(unf, 3)} + total correlation {mp.nstr(tc, 6)}")
c1a = abs(CAP["Bayes-Laplace"] - mp.mpf("7.968")) <= mp.mpf("0.002")
c1b = abs(CAP["Bayes-Laplace"] - CAP["Pareto"]) < mp.mpf(10)**-40
say(f"C1: Bayes-Laplace within 7.968 +- 0.002: {c1a}; Pareto equal to 1e-40 (off {mp.nstr(abs(CAP['Bayes-Laplace'] - CAP['Pareto']), 2)}): {c1b}")
c2 = CAP["Jeffreys"] < CAP["Bayes-Laplace"] and 7.0 <= CAP["Jeffreys"] <= 7.9
say(f"C2: Jeffreys below Bayes-Laplace and within 7.0 to 7.9: {c2}")
say(f"C3: every rival's unfairness below 1e-40 and the chain rule to 1e-40: {C3}")
V["C1"] = c1a and c1b; V["C2"] = c2; V["C3"] = C3
say("")

# ================================================================ Parts D and M
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
COUNT = {"sqrt": 0, "calls": 0}
Lb = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say, COUNT=COUNT)
tree = ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read())
want = ("ligo", "kids", "lay", "ent", "instrument")
body = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want)
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("TRANS_MATH", "TRANS_NP") for t in n.targets))]
exec(compile(ast.Module(body=body, type_ignores=[]), "bit.py", "exec"), Lb)
DATA = {}
for label, get in [("LIGO", Lb["ligo"]), ("KiDS", Lb["kids"])]:
    DATA[label] = np.asarray(get(), dtype=np.float64)
say("")

def step2(sv):
    with np.errstate(divide="ignore", invalid="ignore"):
        lo = sv < 1.0
        return np.where(lo, (2.0 * sv) / ((1.0 - sv) * (1.0 + sv)), 0.5 * (sv - 1.0 / sv)), (~lo).astype(np.int64)
def step3(sv):
    with np.errstate(divide="ignore", invalid="ignore"):
        q = sv * sv
        slot = np.where(3.0 * q < 1.0, 0, np.where(q >= 3.0, 2, 1))
        tt = (3.0 * sv - sv * q) / (1.0 - 3.0 * q)
        return np.where(slot == 1, -1.0 / tt, tt), slot.astype(np.int64)
def read(sv, radices):
    sv = np.array(sv, dtype=np.float64); idx = np.zeros(len(sv), dtype=np.int64)
    for r in radices:
        sv, d = (step2 if r == 2 else step3)(sv); idx = idx * r + d
    return idx

L = 2304
EDGES = np.array([float(mp.tan(j * mp.pi / (2 * L))) for j in range(1, L)])
say("Part D: a byte on data (the 8-cycle reader, the tie named); Part M: mixed radices")
D1 = True; D2 = True; D3 = True; M1 = True; M2 = True; M3 = True
for label, sv in DATA.items():
    N = len(sv)
    ref = np.empty(N, dtype=np.int64)
    for i, v in enumerate(sv):
        if v == 1.0: ref[i] = L // 2           # phi = 1/2 exactly: the corner, named
        elif v == 0.0: ref[i] = 0
        else: ref[i] = int(mp.floor(L * 2 / mp.pi * mp.atan(mp.mpf(float(v)))))
    pos = np.clip(np.searchsorted(EDGES, sv), 0, L - 2)
    lo_ = np.maximum(pos - 1, 0)
    dpos = np.abs(sv - EDGES[pos]) / EDGES[pos]; dlo = np.abs(sv - EDGES[lo_]) / EDGES[lo_]
    jnear = np.where(dpos <= dlo, pos + 1, lo_ + 1); rel = np.minimum(dpos, dlo)
    exact1 = sv == 1.0
    def nearK(K): return (rel < 1e-14) & (jnear % (L // K) == 0) & ~exact1
    COUNT["sqrt"] = COUNT["calls"] = 0
    Lb["instrument"](True); B = read(sv, [2] * 8); Lb["instrument"](False); calls = dict(COUNT)
    r256 = ref // (L // 256); off = B != r256; nk = nearK(256)
    bad = int((off & ~nk).sum()); rep = int((off & nk).sum())
    ok = bad == 0 and calls["calls"] == 0 and calls["sqrt"] == 0; D1 &= ok
    say(f"D1 {label}: {N} slopes; bytes off the reference {bad} (+ {rep} within 1e-14 of an edge; {int(nk.sum())} slopes that near a K = 256 edge); "
        f"{int(exact1.sum())} exactly 1.0, in slot {sorted(set(B[exact1].tolist()))}; {calls['calls']} transcendental calls, {calls['sqrt']} square roots: {ok}")
    p = np.bincount(B, minlength=256) / N; Hb = H(p)
    Hm = [H(np.bincount((B >> (7 - k)) & 1, minlength=2) / N) for k in range(8)]
    dfc = 8 - Hb; unf = sum(1 - h for h in Hm); tc = sum(Hm) - Hb
    bias = 255 / (2 * N * math.log(2))
    lim = 1.5e-4 if label == "LIGO" else 7e-4
    d2 = dfc <= lim; d3 = tc > unf; D2 &= d2; D3 &= d3
    say(f"D2 {label}: deficit {dfc:.3e} (at most {lim:g}; sampling bias {bias:.2e}): {d2}")
    say(f"D3 {label}: unfairness {unf:.3e}, total correlation {tc:.3e}; total correlation larger: {d3}")
    for K, ra, rb in [(6, [2, 3], [3, 2]), (12, [2, 2, 3], [3, 2, 2]), (24, [2, 2, 2, 3], [3, 2, 2, 2]),
                      (72, [2, 2, 2, 3, 3], [3, 3, 2, 2, 2])]:
        COUNT["sqrt"] = COUNT["calls"] = 0
        Lb["instrument"](True); Ia = read(sv, ra); Ib = read(sv, rb); Lb["instrument"](False); calls = dict(COUNT)
        rK = ref // (L // K); nk = nearK(K)
        offa = Ia != rK; bad = int((offa & ~nk).sum()); rep = int((offa & nk).sum())
        ok1 = bad == 0 and calls["calls"] == 0 and calls["sqrt"] == 0; M1 &= ok1
        offb = Ib != rK; badb = int((offb & ~nk).sum()); ok2 = badb == 0; M2 &= ok2
        dfk = math.log2(K) - H(np.bincount(Ia, minlength=K) / N)
        band = (4e-4 if label == "KiDS" else 1e-4) + (K - 1) / (2 * N * math.log(2)); ok3 = dfk <= band; M3 &= ok3
        say(f"M {label} K = {K} ({'.'.join(map(str, ra))} and {'.'.join(map(str, rb))}): off the reference {bad} (+ {rep} near an edge), "
            f"other order off {badb}; {calls['calls']} calls, {calls['sqrt']} roots; deficit {dfk:.3e} (band {band:.2e}): M1 {ok1}, M2 {ok2}, M3 {ok3}")
V["D1"] = D1; V["D2"] = D2; V["D3"] = D3; V["M1"] = M1; V["M2"] = M2; V["M3"] = M3
KC5D = D1 and M1
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC5A: {'not killed' if KC5A else 'KILLED'}")
say(f"KC5I: {'not killed' if KC5I else 'KILLED'}")
say(f"KC5D: {'not killed' if KC5D else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
