"""CBU run 1 (plans/cbu-plan.md): Cauchy-bit uniqueness and the root-free iterative BIT reader.
Predictions C1-C6 and kills KCA, KCB, KCC committed before this script (PR 1115).

Run from the repository's root:  python3 runs/cbu/cbu.py
Part A exact (SymPy, mpmath at 50 digits), Part B synthetic (seed 20261219), Part C on BIT run 1's data, by its loaders
ligo() and kids() and its lay(), counts_entropy() and instrument() taken from runs/bit/bit.py by name; C6 seed 20261220.
"""
import ast, os, re, math, hashlib, urllib.request
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 50
V = {}                                           # prediction -> held?

# ================================================================ Part A
say("CBU run 1"); say(""); say("Part A: exact")
s, y, k, g, c = sp.symbols("s y k gamma c", real=True)
a0, a1, a2, b0, b1, b2 = sp.symbols("a0 a1 a2 b0 b1 b2")

# C1: odd degree-2 maps with poles at +-1, or zeros at +-1
num = a2 * s**2 + a1 * s + a0; T = num / (c * (1 - s**2))
sol = sp.solve(sp.Poly(sp.numer(sp.together(T.subs(s, -s) + T)), s).coeffs(), [a0, a2], dict=True)
C1a = len(sol) == 1 and sp.simplify(num.subs(sol[0])) == a1 * s
den = b2 * s**2 + b1 * s + b0; B = (s**2 - 1) / den
solb = sp.solve(sp.Poly(sp.numer(sp.together(B.subs(s, -s) + B)), s).coeffs(), [b0, b2], dict=True)
C1b = len(solb) == 1 and sp.simplify(den.subs(solb[0])) == b1 * s
Tk = k * s / (1 - s**2); Bk = (s - 1 / s) / k
dT = sp.factor(sp.diff(Tk, s)); dB = sp.factor(sp.diff(Bk, s))
C1c = sp.simplify(dT - k * (1 + s**2) / (1 - s**2)**2) == 0 and sp.simplify(dB - (1 + s**2) / (k * s**2)) == 0
say(f"C1: odd, poles at +-1 -> numerator {sp.simplify(num.subs(sol[0]))} (T_k = ks/(1 - s^2)): {C1a}; "
    f"odd, zeros at +-1 -> denominator {sp.simplify(den.subs(solb[0]))} (B_k): {C1b}; "
    f"T_k' = {dT}, B_k' = {dB}, positive for k > 0 (each branch monotone onto R): {C1c}")
V["C1"] = C1a and C1b and C1c

def cauchy(gm, x): return gm / (sp.pi * (gm**2 + x**2))
def transfer(f, poly_in_s, deriv):
    """L f(y) = sum over the roots of poly_in_s (preimages of y) of f(s)/|T'(s)|, T' > 0 here; exact by RootSum."""
    return sp.simplify(sp.RootSum(sp.Poly(poly_in_s, s), sp.Lambda(s, f(s) / deriv)))

# C2(a): the family. Preimages of y under T_k: y s^2 + k s - y = 0; under B_k: s^2 - k y s - 1 = 0.
C2a = True; rows = []
for kv in [sp.Rational(3, 2), 2, sp.Rational(5, 2), 5]:
    for name, poly, der, want in [("T", y * s**2 + kv * s - y, dT.subs(k, kv), sp.sqrt(kv - 1)),
                                  ("B", s**2 - kv * y * s - 1, dB.subs(k, kv), 1 / sp.sqrt(kv - 1))]:
        gp = sp.symbols("gp", positive=True)
        Lf = transfer(lambda x: cauchy(gp, x), poly, der)
        diff = sp.factor(sp.together(Lf - cauchy(gp, y)))
        roots = sp.solve(sp.numer(diff), gp)
        roots = sorted({sp.nsimplify(r) for r in roots if r.is_positive})
        ok = roots == [sp.nsimplify(want)]
        C2a &= ok; rows.append(f"{name}_{kv}: fixed C(0, gamma) only at gamma = {roots} (want {sp.nsimplify(want)}) {ok}")
say("C2(a): " + "; ".join(rows))
# the interior fixed point
fp = sp.simplify(Tk.subs(s, sp.I * sp.sqrt(k - 1)) - sp.I * sp.sqrt(k - 1)) == 0
say(f"C2(a): T_k(i sqrt(k - 1)) = i sqrt(k - 1): {fp}")
V["C2a"] = C2a and fp

# C2(b): A2 on the family
gp = sp.symbols("gp", positive=True)
a2s = sp.solve(sp.numer(sp.together(cauchy(gp, 1 / s) / s**2 - cauchy(gp, s))), gp)
C2b = [r for r in a2s if r.is_positive] == [1]
say(f"C2(b): C(0, gamma) kept by s -> 1/s only at gamma = {[r for r in a2s if r.is_positive]}; with C2(a) k = 2: {C2b}")
V["C2b"] = C2b

# C2(c): k = 1 is Boole's map, keeping du = ds/s^2 (infinite)
u = sp.symbols("u", real=True)
T1 = s / (1 - s**2)
conj = sp.simplify(-1 / T1.subs(s, -1 / u) - (u - 1 / u)) == 0
Lboole = transfer(lambda x: sp.Integer(1), s**2 - y * s - 1, sp.diff(s - 1 / s, s))
LT1 = transfer(lambda x: 1 / x**2, y * s**2 + s - y, sp.diff(T1, s))
C2c = conj and sp.simplify(Lboole - 1) == 0 and sp.simplify(LT1 - 1 / y**2) == 0
say(f"C2(c): -1/T_1(-1/u) = u - 1/u: {conj}; Boole keeps du: {sp.simplify(Lboole)}; T_1 keeps ds/s^2: {sp.simplify(LT1)} "
    f"(infinite total; gamma^2 = k - 1 = 0: no normalizable Cauchy): {C2c}")
V["C2c"] = C2c

# C2(d): 0 < k < 1
kv = sp.Rational(4, 5)
fx = sp.solve(sp.Eq(Tk.subs(k, kv), s), s)
d0 = dT.subs({k: kv, s: 0}); dfx = [sp.simplify(dT.subs(k, kv).subs(s, r)) for r in fx if r != 0]
C2d = d0 == kv and all(sp.simplify(v - (2 - kv) / kv) == 0 for v in dfx) and len(dfx) == 2
say(f"C2(d): k = 4/5: fixed points {fx}; T' at 0 = {d0}; at +-sqrt(1 - k) = {dfx} (= (2 - k)/k = {(2 - kv) / kv}): {C2d}")
V["C2d"] = C2d

# C3: rivals
x = sp.symbols("x", positive=True)
BL = 1 / (2 * (1 + x)**2); JE = 1 / (2 * sp.pi * sp.sqrt(x) * (1 + x))
PAin, PAout = sp.Rational(1, 4), 1 / (4 * x**2)
def a2ok(f): return sp.simplify(f.subs(x, 1 / x) / x**2 - f) == 0
c3 = {}
c3["A2 kept: BL, Jeffreys, Pareto"] = a2ok(BL) and a2ok(JE) and sp.simplify(PAout.subs(x, 1 / x) / x**2 - PAin) == 0
c3["BL cusp f'(0+) = -1 = -f'(0-)"] = sp.diff(BL, x).subs(x, 0) == -1
F = x / (1 + x)                                   # BL's share on s > 0 (times 1/2)
c3["BL doubling 2s/(1 - s), (s - 1)/2"] = (sp.simplify((F.subs(x, 2 * x / (1 - x))) - 2 * F) == 0
                                          and sp.simplify(F.subs(x, (x - 1) / 2) - (2 * F - 1)) == 0)
c3["Jeffreys infinite at 0 and inf (1/s chart)"] = sp.limit(JE, x, 0) == sp.oo and sp.limit(JE.subs(x, 1 / x) / x**2, x, 0) == sp.oo
J2 = 4 * s / (1 - s)**2
c3["Jeffreys doubling not odd; s < 0 into [-1, 0)"] = (sp.simplify(J2.subs(s, -s) + J2) != 0 and J2.subs(s, -1) == -1
                                                       and sp.maximum(J2, s, sp.Interval.open(-sp.oo, 0)) == 0
                                                       and sp.minimum(J2, s, sp.Interval.open(-sp.oo, 0)) == -1)
c3["Pareto continuous at 1, f' 0 -> -1/2"] = PAout.subs(x, 1) == PAin and sp.diff(PAout, x).subs(x, 1) == sp.Rational(-1, 2)
# none of the rivals is fixed by L_{T_2} (on R, two preimages), checked at y = 1/3 and 3 to 50 digits
def L2(f, yv):
    yv = mp.mpf(yv); r = mp.sqrt(1 + yv * yv)
    pre = [(-1 + r) / yv, (-1 - r) / yv]
    return sum(f(p) / (2 * (1 + p * p) / (1 - p * p)**2) for p in pre)
rivals = {"Bayes-Laplace": lambda t: 1 / (2 * (1 + abs(t))**2),
          "Jeffreys": lambda t: 1 / (2 * mp.pi * mp.sqrt(abs(t)) * (1 + abs(t))),
          "Pareto": lambda t: mp.mpf(1) / 4 if abs(t) <= 1 else 1 / (4 * t * t)}
cau = lambda t: 1 / (mp.pi * (1 + t * t))
offs = {n: max(abs(L2(f, yv) - f(mp.mpf(yv))) for yv in ["0.3333333333333333333333", "3"]) for n, f in rivals.items()}
c3_cau = max(abs(L2(cau, yv) - cau(mp.mpf(yv))) for yv in ["0.3333333333333333333333", "3", "0.7", "11"])
c3["no rival fixed by L_T2"] = all(v > mp.mpf(10)**-6 for v in offs.values()) and c3_cau < mp.mpf(10)**-45
say("C3: " + "; ".join(f"{n}: {v}" for n, v in c3.items()))
say("C3: |L_T2 f - f| for the rivals " + ", ".join(f"{n} {mp.nstr(v, 3)}" for n, v in offs.items())
    + f"; the Cauchy {mp.nstr(c3_cau, 3)}")
V["C3 rivals"] = all(c3.values())
# reciprocal closure on every interval
A, Bv = sp.symbols("A B", positive=True)
ch = (2 * A * Bv + A + Bv) / (A + Bv + 2)
chs = sp.simplify(ch.subs({A: 1 / Bv, Bv: 1 / A}, simultaneous=True) * ch - 1) == 0
mid = sp.simplify(1 / (1 + ch) - (1 / (1 + A) + 1 / (1 + Bv)) / 2) == 0
rng = np.random.default_rng(20261219)
pairs = []
while len(pairs) < 50:
    p, q = sorted(Fr(int(n), int(d)) for n, d in rng.integers(1, 200, size=(2, 2)))
    if p < q: pairs.append((p, q))
chord = lambda a, b: (2 * a * b + a + b) / (a + b + 2)
ex_ch = all(chord(1 / b, 1 / a) == 1 / chord(a, b) for a, b in pairs)
cm = lambda a, b: mp.tan((mp.atan(a) + mp.atan(b)) / 2)
ex_cm = max(abs(cm(1 / mp.mpf(b.numerator) * b.denominator, 1 / mp.mpf(a.numerator) * a.denominator)
                * cm(mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator) - 1) for a, b in pairs)
say(f"C3: chord bisection is the midpoint in h: {mid}; reciprocally closed, symbolic {chs}, 50 rational pairs exactly {ex_ch}; "
    f"the Cauchy's bisection, worst |m(1/b,1/a) m(a,b) - 1| over 50 pairs {mp.nstr(ex_cm, 3)}")
V["C3 closure"] = chs and mid and ex_ch and ex_cm < mp.mpf(10)**-45
KCA = V["C1"] and V["C2a"] and V["C2b"] and V["C3 rivals"]
say("")

# ================================================================ Part B
say("Part B: collapse and mixing, N = 1e5 a start, 50 steps (seed 20261219)")
N = 100_000
rng = np.random.default_rng(20261219)
sign = lambda n: np.where(rng.random(n) < 0.5, -1.0, 1.0)
starts = {}
starts["Uniform"] = rng.uniform(-1, 1, N)
U = rng.random(N); starts["Bayes-Laplace"] = sign(N) * U / (1 - U)
U = rng.random(N); inner = rng.random(N) < 0.5
starts["Pareto"] = sign(N) * np.where(inner, rng.random(N), 1 / U)
def ks_cauchy(x, gm):
    x = np.sort(x); n = len(x); Fc = 0.5 + np.arctan(x / gm) / np.pi
    return max(np.max(np.arange(1, n + 1) / n - Fc), np.max(Fc - np.arange(0, n) / n))
res = {}
for kv in [0.8, 1.0, 2.0, 5.0]:
    for nm, x0 in starts.items():
        xx = x0.copy(); first = None; snap = {}; bad = 0
        with np.errstate(all="ignore"):
            for n in range(1, 51):
                xx = kv * xx / (1 - xx * xx)
                fin = np.isfinite(xx); bad += int((~fin).sum()); xx = xx[fin]
                if kv in (2.0, 5.0) and first is None and ks_cauchy(xx, math.sqrt(kv - 1)) < 0.01: first = n
                if n in (10, 20, 50): snap[n] = xx.copy()
        gh = {n: float(np.median(np.abs(v))) for n, v in snap.items()}
        r = dict(gh=gh, first=first, bad=bad)
        if kv in (2.0, 5.0):
            r["ks20"] = ks_cauchy(snap[20], math.sqrt(kv - 1)); r["ks50"] = ks_cauchy(snap[50], math.sqrt(kv - 1))
        if kv == 1.0: r["ks50fit"] = ks_cauchy(snap[50], gh[50])
        res[(kv, nm)] = r
        extra = ""
        if kv in (2.0, 5.0): extra = f"; KS vs C(0, {math.sqrt(kv - 1):g}) at 20: {r['ks20']:.4f}, at 50: {r['ks50']:.4f}; first n with KS < 0.01: {first}"
        if kv == 1.0: extra = f"; gamma50/gamma10 = {gh[50] / gh[10]:.3f}; KS vs C(0, gamma50) at 50: {r['ks50fit']:.4f}"
        say(f"  k = {kv:g}, {nm}: median|s| at 10, 20, 50: {gh[10]:.3g}, {gh[20]:.3g}, {gh[50]:.3g}; dropped {bad}" + extra)
C4_08 = all(res[(0.8, n)]["gh"][50] < 1e-2 for n in starts)
C4_1 = all(0.3 <= res[(1.0, n)]["gh"][50] / res[(1.0, n)]["gh"][10] <= 0.75 for n in starts)
C4_2 = all(res[(2.0, n)]["ks20"] < 0.01 and abs(res[(2.0, n)]["gh"][50] - 1) <= 0.02 for n in starts)
C4_5 = all(res[(5.0, n)]["ks20"] < 0.01 and abs(res[(5.0, n)]["gh"][50] / 2 - 1) <= 0.02 for n in starts)
C4_fast = all(res[(2.0, n)]["first"] is not None and res[(5.0, n)]["first"] is not None
              and res[(2.0, n)]["first"] <= res[(5.0, n)]["first"] for n in starts)
say(f"C4: k = 0.8 collapse {C4_08}; k = 1 scale falls in band {C4_1}; k = 2 {C4_2}; k = 5 {C4_5}; k = 2 no slower than k = 5 {C4_fast}")
V["C4 k=0.8"], V["C4 k=1"], V["C4 k=2"], V["C4 k=5"], V["C4 k2<=k5"] = C4_08, C4_1, C4_2, C4_5, C4_fast
KCB = C4_08 and C4_2
say("")

# ================================================================ Part C
say("Part C: the iterative reader on BIT run 1's data")
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
COUNT = {"sqrt": 0, "calls": 0}
Lb = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say, COUNT=COUNT)
tree = ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read())
want = ("ligo", "kids", "lay", "counts_entropy", "ent", "instrument")
body = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want)
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("TRANS_MATH", "TRANS_NP") for t in n.targets))]
exec(compile(ast.Module(body=body, type_ignores=[]), "bit.py", "exec"), Lb)

def reader(sv, m):
    """m bits a sample by T_2 and B_2 = 1/2(s - 1/s): comparisons, divisions and multiplications only."""
    sv = np.array(sv, dtype=np.float64); idx = np.zeros(len(sv), dtype=np.int64)
    for _ in range(m):
        lo = sv < 1.0
        with np.errstate(divide="ignore", invalid="ignore"):
            a = (2.0 * sv) / ((1.0 - sv) * (1.0 + sv))
            b = 0.5 * (sv - 1.0 / sv)
        sv = np.where(lo, a, b)
        idx = (idx << 1) | (~lo).astype(np.int64)
    return idx

def scalar_reader(sv, m):
    idx = 0
    for _ in range(m):
        if sv < 1.0: bit = 0; sv = (2.0 * sv) / ((1.0 - sv) * (1.0 + sv))
        else: bit = 1; sv = 0.5 * (sv - 1.0 / sv)
        idx = (idx << 1) | bit
    return idx

TWO_OVER_PI = 2 / mp.pi
def ref_share(vals):
    """the writer's share (2/pi) arctan s, at 50 digits, for each float64 value"""
    return [TWO_OVER_PI * mp.atan(mp.mpf(float(v))) for v in vals]

KS_ = [2, 4, 8, 16, 32, 64]
E64 = np.array([float(mp.tan(j * mp.pi / 128)) for j in range(1, 64)])   # every edge at K <= 64
C5 = True; ties_all = {}
for label, get in [("LIGO", Lb["ligo"]), ("KiDS", Lb["kids"])]:
    sv = np.asarray(get(), dtype=np.float64)
    Nn = len(sv)
    # the band: relative distance from an edge
    pos = np.clip(np.searchsorted(E64, sv), 1, 62)
    rel = np.minimum(np.abs(sv - E64[pos - 1]) / E64[pos - 1], np.abs(sv - E64[np.minimum(pos, 62)]) / E64[np.minimum(pos, 62)])
    rel = np.minimum(rel, np.abs(sv - E64[np.clip(pos - 2, 0, 62)]) / E64[np.clip(pos - 2, 0, 62)])
    band = rel < 1e-12
    ties = int((sv == 1.0).sum())
    # the reference, at 50 digits: share g, slot floor(K g); done once at depth 6
    say(f"{label}: N = {Nn}; in the 1e-12 band {int(band.sum())} (exact ties at s = 1: {ties}); reference at 50 digits ...")
    G6 = np.array([int(mp.floor(64 * gg)) for gg in ref_share(sv)], dtype=np.int64)
    COUNT["sqrt"] = COUNT["calls"] = 0
    Lb["instrument"](True)
    idx6 = reader(sv, 6)
    Lb["instrument"](False)
    calls = dict(COUNT)
    sc = all(scalar_reader(float(v), 6) == int(i) for v, i in zip(sv[:2000], idx6[:2000]))
    for K in KS_:
        m = int(math.log2(K)); idx = idx6 >> (6 - m); ref = G6 >> (6 - m)
        mis = idx != ref; mis_out = int((mis & ~band).sum()); mis_in = int((mis & band).sum())
        edges, _ = Lb["lay"](K)
        Hb, cb = Lb["counts_entropy"](np.sort(sv), edges)
        cr = np.bincount(idx, minlength=K)
        dcount = int(np.abs(cr - cb).sum())
        Hr = Lb["ent"](cr / Nn)
        dd = abs((math.log2(K) - Hr) - (math.log2(K) - Hb))
        # count differences only from band samples?
        cband = np.bincount(idx[band], minlength=K) if band.any() else np.zeros(K, int)
        ok = mis_out == 0 and dcount <= 2 * int(band.sum()) and dd <= 1e-12
        C5 &= ok
        say(f"  K = {K:2d}: off the reference outside the band {mis_out}, inside {mis_in}; counts vs B5's laid edges differ by "
            f"{dcount}; deficit {math.log2(K) - Hr:.6f} (B5 {math.log2(K) - Hb:.6f}, off {dd:.1e}) {ok}")
    say(f"  reader under instrument: {calls['calls']} transcendental calls, {calls['sqrt']} square roots, no table; "
        f"vectorized = scalar on 2000 samples: {sc}")
    C5 &= calls["calls"] == 0 and calls["sqrt"] == 0 and sc
V["C5"] = C5; KCC = C5
say("")

# C6
say("C6: the precision ceiling, 1e5 C(0, 1) draws on s > 0, read to m = 55 (seed 20261220)")
rng = np.random.default_rng(20261220)
z = np.abs(rng.standard_normal(100_000) / rng.standard_normal(100_000))
G55 = [int(mp.floor(2**55 * gg)) for gg in ref_share(z)]
I55 = reader(z, 55)
wrong = []
for m in range(1, 56):
    w = sum(1 for i, r in zip(I55.tolist(), G55) if (i >> (55 - m)) != (r >> (55 - m)))
    wrong.append(w)
first = next((m for m, w in zip(range(1, 56), wrong) if w > 0), None)
say("  wrong indices by depth: " + ", ".join(f"m={m}: {w}" for m, w in zip(range(1, 56), wrong) if m >= 28))
fr = [w / len(z) for w in wrong]
ratios = [fr[m] / fr[m - 1] for m in range(1, 55) if 1e-3 <= fr[m - 1] <= 0.3 and 1e-3 <= fr[m] <= 0.3]
gm = math.exp(sum(math.log(r) for r in ratios) / len(ratios)) if ratios else float("nan")
say(f"  first wrong at m = {first}; growth a bit (share 1e-3 to 0.3): {['%.2f' % r for r in ratios]}, geometric mean {gm:.2f}; "
    f"share wrong at m = 55: {fr[54]:.3f}")
C6 = (all(w == 0 for w in wrong[:30]) and first is not None and 31 <= first <= 41
      and ratios and 1.5 <= gm <= 2.5 and fr[54] >= 0.9)
V["C6"] = C6
say("")
for kk, v in V.items(): say(f"{kk}: {'held' if v else 'KILLED'}")
for kk, v in [("KCA", KCA), ("KCB", KCB), ("KCC", KCC)]: say(f"{kk}: {'not killed' if v else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
