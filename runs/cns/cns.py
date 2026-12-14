"""CNS run 1 (plans/cns-plan.md): the Cauchy as a number system for the read-write cycle.
Predictions and kills KCNS, KCNR, KCNA committed before this script (PR 1143).

Run from the repository's root:  python3 runs/cns/cns.py
Part S: fractions.Fraction, exact. Part R: SymPy for the identities; Fraction and integer square roots on LIGO and KiDS
(BIT run 1's loaders, from runs/bit/bit.py by name, as CBU runs 1 to 6 did). Part A: the Fermi GBM catalogue's T90 from
HEASARC's TAP service, frozen to names up to GRB261213999 and not committed; float64 tangent sums; the share
phi = (2/pi) arctan s, the writer's referee, named, only for the Kolmogorov-Smirnov distances.
"""
import ast, os, re, io, math, hashlib, urllib.request, urllib.parse, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy import stats

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CNS run 1"); say("")

# ---------------------------------------------------------------- the type
def add(x, y):                        # tangent addition on one facing, wrapped
    p = x * y
    if p == 1: return Fr(0)
    q = (x + y) / (1 - p)
    return -1 / q if p > 1 else q
def neg(x): return Fr(0) if x == 0 else 1 / x
def dbl(x):
    return 2 * x / ((1 - x) * (1 + x)) if x < 1 else (x - 1 / x) / 2
def tri(x):
    q = x * x
    if 3 * q < 1 or q >= 3: return (3 * x - x * q) / (1 - 3 * q)
    return -(1 - 3 * q) / (3 * x - x * q)
def digits(x, m):                     # the tie-named bit cycle: m bits, the top first
    idx = 0
    for _ in range(m):
        if x < 1: idx = 2 * idx; x = 2 * x / ((1 - x) * (1 + x))
        else: idx = 2 * idx + 1; x = (x - 1 / x) / 2
    return idx

# ================================================================ Part S
say("Part S: the type, exactly")
rng = random.Random(20261214)
def rat(): return Fr(rng.randint(0, 10**6), rng.randint(1, 10**6))
special = [Fr(0), Fr(1), Fr(2), Fr(1, 2), Fr(3), Fr(1, 3), Fr(7, 5), Fr(5, 7)]
S1 = {"closure": 0, "commutative": 0, "associative": 0, "identity": 0, "inverse": 0}
cases = 0
trip = [(rat(), rat(), rat()) for _ in range(10**4)] + [(a, b, c) for a in special for b in special for c in special[:3]]
for a, b, c in trip:
    cases += 1
    ab = add(a, b)
    if not (isinstance(ab, Fr) and ab >= 0): S1["closure"] += 1
    if ab != add(b, a): S1["commutative"] += 1
    if add(ab, c) != add(a, add(b, c)): S1["associative"] += 1
    if add(a, 0) != a: S1["identity"] += 1
    if add(a, neg(a)) != 0: S1["inverse"] += 1
say(f"S1: {cases} triples (10^4 random, numerators and denominators to 10^6, and the specials 0, 1, the exchanges): "
    f"failures {S1}")
V["S1"] = all(v == 0 for v in S1.values())
S2 = {"2(a+b)": 0, "3(a+b)": 0, "2a = a+a": 0, "3a = a+a+a": 0}
pairs = [(rat(), rat()) for _ in range(10**4)] + [(a, b) for a in special for b in special]
for a, b in pairs:
    ab = add(a, b)
    if dbl(ab) != add(dbl(a), dbl(b)): S2["2(a+b)"] += 1
    if tri(ab) != add(tri(a), tri(b)): S2["3(a+b)"] += 1
    if dbl(a) != add(a, a): S2["2a = a+a"] += 1
    if tri(a) != add(add(a, a), a): S2["3a = a+a+a"] += 1
say(f"S2: {len(pairs)} pairs: failures {S2}")
V["S2"] = all(v == 0 for v in S2.values())
S3 = {"carry not 0 or 1": 0, "shift": 0}; carries = [0, 0]
for a, b in pairs:
    c = (digits(add(a, b), 8) - digits(a, 8) - digits(b, 8)) % 256
    if c in (0, 1): carries[c] += 1
    else: S3["carry not 0 or 1"] += 1
    if digits(dbl(a), 8) != digits(a, 9) % 256: S3["shift"] += 1
say(f"S3: {len(pairs)} pairs: failures {S3}; carries 0 and 1: {carries}")
V["S3"] = all(v == 0 for v in S3.values())
KCNS = V["S1"] and V["S2"] and V["S3"]
say(f"KCNS: {'not killed' if KCNS else 'KILLED'}"); say("")

# ================================================================ Part R
say("Part R: the cycle runs backwards, exactly")
u = sp.symbols("u", positive=True)
def undo_sym(y, bit):
    r = sp.sqrt(sp.factor(sp.together(1 + y**2)))
    return (r - 1) / y if bit == 0 else y + r
R1 = {}
a0 = 1 / (1 + u); y0 = 2 * a0 / ((1 - a0) * (1 + a0))          # 0 < a < 1, bit 0
a1 = 1 + u;       y1 = (a1 - 1 / a1) / 2                          # a > 1, bit 1
R1["bit 0: 1 + y^2 = ((1 + a^2)/(1 - a^2))^2"] = sp.simplify(1 + y0**2 - ((1 + a0**2) / (1 - a0**2))**2) == 0
R1["bit 1: 1 + y^2 = ((a^2 + 1)/(2a))^2"] = sp.simplify(1 + y1**2 - ((a1**2 + 1) / (2 * a1))**2) == 0
R1["bit 0: undo(double(a), 0) = a"] = sp.simplify(undo_sym(y0, 0) - a0) == 0
R1["bit 1: undo(double(a), 1) = a"] = sp.simplify(undo_sym(y1, 1) - a1) == 0
R1["the corner a = 1: double 0, undo(0, 1) = 1"] = (dbl(Fr(1)) == 0 and 0 + 1 == 1)
for k, v in R1.items(): say(f"R1 {k}: {v}")
V["R1"] = all(R1.values())

ROOTS = {"rational": 0, "irrational": 0}
def rsqrt(q):                         # the rational square root of q >= 0, or None
    n, d = q.numerator, q.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    return Fr(rn, rd) if rn * rn == n and rd * rd == d else None
def undo(y, bit):
    r = rsqrt(1 + y * y)
    if r is None: ROOTS["irrational"] += 1; return None
    ROOTS["rational"] += 1
    if bit == 1: return y + r
    return Fr(0) if y == 0 else (r - 1) / y

from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
COUNT = {"sqrt": 0, "calls": 0}
Lb = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say,
          COUNT=COUNT)
tree = ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read())
want = ("ligo", "kids", "lay", "ent", "instrument")
body = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want)
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("TRANS_MATH", "TRANS_NP") for t in n.targets))]
exec(compile(ast.Module(body=body, type_ignores=[]), "bit.py", "exec"), Lb)
R2 = {}
for label, get in [("LIGO", Lb["ligo"]), ("KiDS", Lb["kids"])]:
    X = np.asarray(get(), dtype=np.float64); X = X[np.isfinite(X) & (X >= 0)]
    step = len(X) // 2000; sample = X[::step][:2000]
    bad = {"not recovered": 0, "bits differ": 0}; bits_max = 0
    for v in sample:
        a = Fr(float(v)); y = a; kept = []
        for _ in range(8):
            kept.append(0 if y < 1 else 1); y = dbl(y)
        idx = 0
        for bit in kept: idx = 2 * idx + bit
        if idx != digits(a, 8): bad["bits differ"] += 1
        bits_max = max(bits_max, y.numerator.bit_length(), y.denominator.bit_length())
        back = y
        for bit in reversed(kept):
            back = undo(back, bit)
            if back is None: break
        if back != a: bad["not recovered"] += 1
    R2[label] = bad
    say(f"R2 {label}: {len(sample)} slopes (every {step}th of {len(X)}), 8 bits read and 8 written back in fractions: "
        f"{bad}; the residual's largest numerator or denominator {bits_max} bits")
say(f"R2 roots met: {ROOTS}")
V["R2"] = all(v == 0 for b in R2.values() for v in b.values()) and ROOTS["irrational"] == 0

R3 = {"square, a found and doubled back": 0, "square, a fails": 0, "not square": 0}
ys = [Fr(0), Fr(1), Fr(2), Fr(1, 2), Fr(3, 4)] + [Fr(rng.randint(0, 1000), rng.randint(1, 1000)) for _ in range(10**6)]
shown = []
for y in ys:
    r = rsqrt(1 + y * y)
    if r is None: R3["not square"] += 1; continue
    a_hi = y + r; ok = dbl(a_hi) == y
    if y > 0:
        a_lo = (r - 1) / y; ok = ok and a_lo < 1 and dbl(a_lo) == y
    R3["square, a found and doubled back" if ok else "square, a fails"] += 1
    if len(shown) < 4 and y not in [s_[0] for s_ in shown]: shown.append((y, a_hi, (r - 1) / y if y > 0 else Fr(0)))
say(f"R3: {len(ys)} rationals y: {R3}; e.g. (y, the bit-1 a, the bit-0 a) {[(str(p), str(q), str(t_)) for p, q, t_ in shown]}")
V["R3"] = R3["square, a fails"] == 0
KCNR = V["R1"] and V["R2"] and V["R3"]
say(f"KCNR: {'not killed' if KCNR else 'KILLED'}"); say("")

# ================================================================ Part A
say("Part A: the read's sum tends to the Cauchy, as the writer's tends to the Gaussian")
from astropy.io.votable import parse_single_table
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable", "QUERY": "SELECT name, t90 FROM fermigbrst"})
t = parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
rows = sorted((str(nm), float(v)) for nm, v in zip(t["name"], np.ma.filled(t["t90"].astype(float), np.nan))
              if str(nm) <= "GRB261213999" and np.isfinite(float(v)) and float(v) > 0)
text = "".join(f"{nm},{v!r}\n" for nm, v in rows)
say(f"  fetched {len(t)} rows; finite, positive T90 to GRB261213999: {len(rows)}; sha256 of the sorted (name, t90) list "
    f"{hashlib.sha256(text.encode()).hexdigest()}")
T90 = np.array([v for _, v in rows])
g1 = float(stats.skew(T90))
say(f"  T90 median {np.median(T90):.5g} s, range {T90.min():.4g} to {T90.max():.5g} s, {len(np.unique(T90))} distinct, "
    f"skewness {g1:.4f}")
M, NMAX, KMAX = 200000, 8, 64
def addf(x, y):
    with np.errstate(divide="ignore", invalid="ignore"):
        p = x * y; q = (x + y) / (1 - p)
        return np.where(p == 1, 0.0, np.where(p > 1, -1 / q, q))
def w2(s): return ((1 + 1j * s) / (1 - 1j * s))**2
A_ok = True
for thumb, s_all in [("seconds", T90.copy()), ("median", T90 / np.median(T90))]:
    say(f"  thumb: {thumb}")
    W2 = w2(s_all); c = np.array([np.mean(W2**k) for k in range(1, KMAX + 1)]); ac = np.abs(c)
    say(f"    |c_k|, k = 1 to 8: {' '.join(f'{x:.4f}' for x in ac[:8])}; max over k <= 64: {ac.max():.4f} "
        f"(at k = {int(ac.argmax()) + 1})")
    g = np.random.default_rng(20261214 + (thumb == "median"))
    idx = g.integers(0, len(s_all), size=(NMAX, M))
    S = np.zeros(M); Tsum = np.zeros(M)
    nstar = next((n for n in range(1, NMAX + 1) if ac.max()**n < 1e-3), None)
    say(f"    n* (first n <= 8 with max |c_k|^n < 1e-3): {nstar}")
    a1 = a2 = True; a3 = None
    for n in range(1, NMAX + 1):
        S = addf(S, s_all[idx[n - 1]]); Tsum = Tsum + T90[idx[n - 1]]
        WS = w2(S); chat = np.array([abs(np.mean(WS**k)) for k in range(1, 5)])
        dev = np.abs(chat - ac[:4]**n); tol = 4 / math.sqrt(M) + 1e-12
        a1 = a1 and bool((dev <= tol).all())
        phi = 2 / np.pi * np.arctan(S)                    # the writer's referee
        ks = float(stats.kstest(phi, "uniform").statistic)
        et = min(6 / (K + 1) + 4 / np.pi * sum((1 / k - 1 / (K + 1)) * ac[k - 1]**n for k in range(1, K + 1))
                 for K in range(1, KMAX + 1))
        a2 = a2 and ks <= et + 2 / math.sqrt(M)
        Z = (Tsum - Tsum.mean()) / Tsum.std(); kt = float(stats.kstest(Z, "norm").statistic)
        sk = float(stats.skew(Tsum))
        say(f"    n = {n}: |c_k-hat| {' '.join(f'{x:.4f}' for x in chat)} vs |c_k|^n "
            f"{' '.join(f'{x:.4f}' for x in ac[:4]**n)} (max dev {dev.max():.4f}, tol {tol:.4f}); KS(share, uniform) "
            f"{ks:.4f}, Erdős–Turán {et:.4f}; writer's sum KS(normal) {kt:.4f}, skew {sk:.4f} vs g1/sqrt(n) "
            f"{g1 / math.sqrt(n):.4f}")
        if n == nstar:
            a3 = ks < 0.005 and kt > 0.03 and abs(sk - g1 / math.sqrt(n)) <= 0.1 * abs(g1 / math.sqrt(n))
            say(f"    A3 at n* = {n}: KS(share) {ks:.4f} < 0.005, KS(normal) {kt:.4f} > 0.03, skew within 10%: {a3}")
    if a3 is None: a3 = False; say("    A3: no n <= 8 qualifies: killed for this thumb")
    say(f"    A1 {a1}; A2 {a2}; A3 {a3}")
    V[f"A {thumb}"] = (a1, a2, a3); A_ok = A_ok and a1 and a2 and a3
KCNA = A_ok
say(f"KCNA: {'not killed' if KCNA else 'KILLED'}"); say("")
say(f"Verdicts: KCNS {'not killed' if KCNS else 'killed'}; KCNR {'not killed' if KCNR else 'killed'}; "
    f"KCNA {'not killed' if KCNA else 'killed'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
