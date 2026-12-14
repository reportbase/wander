"""CBU run 4 (plans/cbu4-plan.md): the next read reads the last write.
Predictions and kills KC4J, KC4R, KC4K committed before this script (PR 1130).

Run from the repository's root:  python3 runs/cbu4/cbu4.py
Part J: BIT run 1's loaders (taken from runs/bit/bit.py by name, as CBU runs 1-2 did), run 2's tie-named reader to m = 6.
Part R: mpmath at 30 digits; the rivals' closed-form distribution functions at the slot edges tan(k pi / 2^(j+2)),
the writer's referee, named. Part P: Poisson pmfs summed in float64 over +-40 standard deviations; the slot of each
pair by numpy's arctan (the writer's referee). Part K: SymPy for the identities and the whole-line transfer (RootSum);
mpmath at 50 digits for the half-line check and the reference index.
"""
import ast, os, re, math, hashlib, urllib.request
import numpy as np
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CBU run 4"); say("")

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

def H(p):
    p = np.asarray(p, dtype=float); p = p[p > 0]; return float(-(p * np.log2(p)).sum())

# ================================================================ Part J
say("Part J: the cycle's bits on data (run 2's tie-named reader to m = 6)")
def bits_of(sv, m):
    sv = np.array(sv, dtype=np.float64); B = np.zeros((len(sv), m), dtype=np.int8)
    with np.errstate(divide="ignore", invalid="ignore"):
        for j in range(m):
            lo = sv < 1.0
            a = (2.0 * sv) / ((1.0 - sv) * (1.0 + sv)); b = 0.5 * (sv - 1.0 / sv)
            sv = np.where(lo, a, b); B[:, j] = (~lo)
    return B
J1 = True; J2 = True; J3 = True; J4 = True; BITS = {}
for label, sv in DATA.items():
    N = len(sv); B = bits_of(sv, 6); BITS[label] = B
    idx = np.zeros(N, dtype=np.int64)
    rows = []
    for m in range(1, 7):
        idx = (idx << 1) | B[:, m - 1]
        Hj = H(np.bincount(idx, minlength=2**m) / N)
        Hb = [H(np.bincount(B[:, j], minlength=2) / N) for j in range(m)]
        deficit = m - Hj; unfair = sum(1 - h for h in Hb); tc = sum(Hb) - Hj
        ok = abs(deficit - (unfair + tc)) <= 1e-12; J1 &= ok
        rows.append((m, deficit, unfair, tc))
        say(f"  {label} m = {m}: deficit {deficit:.3e} = unfairness {unfair:.3e} + total correlation {tc:.3e} (off {abs(deficit - unfair - tc):.1e}) {ok}")
    c = {}
    for b1 in (0, 1):
        sel = B[:, 0] == b1; c[b1] = float(B[sel, 1].mean()); n1 = int(sel.sum())
        se = math.sqrt(0.25 / n1); ok = abs(c[b1] - 0.5) <= 0.003; J2 &= ok
        say(f"  {label}: P(b2 = 1 given b1 = {b1}) = {c[b1]:.5f} (n = {n1}, standard error {se:.5f}; within 0.003 of 1/2: {ok})")
    worst = 0.0; worstp = None; npref = 0
    for j in range(1, 6):
        pref = np.zeros(N, dtype=np.int64)
        for q in range(j): pref = (pref << 1) | B[:, q]
        cnt = np.bincount(pref, minlength=2**j); ones = np.bincount(pref, weights=B[:, j], minlength=2**j)
        for p in range(2**j):
            if cnt[p] >= 10_000:
                npref += 1; d = abs(ones[p] / cnt[p] - 0.5)
                if d > worst: worst = d; worstp = (j, format(p, f"0{j}b"), int(cnt[p]))
    ok = worst <= 0.01; J3 &= ok
    say(f"  {label}: {npref} prefixes of j = 1..5 with >= 1e4 samples; worst |P(b_(j+1) = 1 given prefix) - 1/2| = {worst:.5f} at {worstp}: {ok}")
    m6 = rows[-1]; okj4 = m6[2] <= m6[1] + 1e-15 and m6[3] <= m6[1] + 1e-15; J4 &= okj4
    say(f"  {label} J4: at m = 6 deficit {m6[1]:.3e}, unfairness {m6[2]:.3e}, total correlation {m6[3]:.3e}: "
        f"each at most the deficit {okj4}; the larger part: {'unfairness' if m6[2] > m6[3] else 'total correlation'}")
V["J1"] = J1; V["J2"] = J2; V["J3"] = J3; V["J4"] = J4
KC4J = J1 and J2
say("")

# ================================================================ Part R
say("Part R: the rivals' lean, exactly (30 digits; slot edges tan(k pi / 2^(j+2)) the writer's referee)")
mp.mp.dps = 30
CDF = {"Cauchy": lambda x: 2 / mp.pi * mp.atan(x),
       "Bayes-Laplace": lambda x: x / (1 + x),
       "Pareto": lambda x: x / 2 if x <= 1 else 1 - 1 / (2 * x),
       "Jeffreys": lambda x: 2 / mp.pi * mp.atan(mp.sqrt(x))}
def Fat(name, k, n):          # F at edge k of n slots, edges tan(k pi / 2n), the last at infinity
    if k == 0: return mp.mpf(0)
    if k == n: return mp.mpf(1)
    if 2 * k == n: e = mp.mpf(1)
    else: e = mp.tan(k * mp.pi / (2 * n))
    return CDF[name](e)
def lean(name, j):
    n = 2**(j + 1); F = [Fat(name, k, n) for k in range(n + 1)]
    c = [F[k + 1] - F[k] for k in range(n)]
    return sum(abs(c[2 * p + 1] - c[2 * p]) / 2 for p in range(2**j)), c
TAB = {"Cauchy": (mp.mpf(1) / 2, mp.mpf(1) / 2), "Bayes-Laplace": (mp.sqrt(2) - 1, 2 - mp.sqrt(2)),
       "Pareto": (2 - mp.sqrt(2), mp.sqrt(2) - 1),
       "Jeffreys": (1 - 4 / mp.pi * mp.atan(mp.sqrt(mp.sqrt(2) - 1)), 4 / mp.pi * mp.atan(mp.sqrt(mp.sqrt(2) - 1)))}
R1 = True; LEAN = {}
for name in CDF:
    _, c = lean(name, 1)
    p0 = c[1] / (c[0] + c[1]); p1 = c[3] / (c[2] + c[3])
    d = max(abs(p0 - TAB[name][0]), abs(p1 - TAB[name][1])); ok = d < mp.mpf(10)**-20; R1 &= ok
    say(f"R1 {name}: P(b2 = 1 given b1 = 0) = {mp.nstr(p0, 8)}, given b1 = 1 = {mp.nstr(p1, 8)}; off the table {mp.nstr(d, 2)} {ok}")
    LEAN[name] = [lean(name, j)[0] for j in range(1, 11)]
    say(f"  lean lambda_j, j = 1..10: " + ", ".join(mp.nstr(v, 4) for v in LEAN[name]))
R2 = True
for name, (a, tol) in {"Bayes-Laplace": (-2, 0.4), "Pareto": (-2, 0.4), "Jeffreys": (-0.5, 0.2)}.items():
    js = np.arange(2, 9); ys = np.log2([float(LEAN[name][j - 1]) for j in js])
    sl = float(np.polyfit(js, ys, 1)[0]); ok = abs(sl - a) <= tol; R2 &= ok
    say(f"R2 {name}: slope of log2 lambda_j over j = 2..8: {sl:.3f} (predicted {a} +- {tol}) {ok}")
dR3 = max(abs(a - b) for a, b in zip(LEAN["Bayes-Laplace"], LEAN["Pareto"]))
R3 = dR3 < mp.mpf(10)**-20
say(f"R3: |lambda_j(BL) - lambda_j(PA)|, j = 1..10, worst {mp.nstr(dR3, 2)}: {R3}")
V["R1"] = R1; V["R2"] = R2; V["R3"] = R3
KC4R = R1 and R3
say("")

# ================================================================ Part P
say("Part P: a split of two Poisson totals, s = n1/n2 (n2 > 0), the tie named (n1 = n2 goes up)")
P2ok = {}; P1ok = True; P3ok = True
for lam in (10, 100, 1000):
    sd = math.sqrt(lam); lo = max(0, int(lam - 40 * sd)); hi = int(lam + 40 * sd) + 1
    n = np.arange(lo, hi)
    logp = n * math.log(lam) - lam - np.array([math.lgamma(k + 1) for k in n]); p = np.exp(logp)
    p0 = math.exp(-lam)                           # P(n2 = 0)
    tie = float((p * p).sum())
    N1, N2 = np.meshgrid(n, n, indexing="ij"); W = np.outer(p, p)
    pos = N2 > 0; Wp = W * pos; Z = Wp.sum()       # conditioned on n2 > 0
    b1zero = float((Wp * (N1 < N2)).sum() / Z)
    formula = (1 - tie) / (2 * (1 - p0))
    ok1 = abs(b1zero - formula) <= 1e-12; P1ok &= ok1
    near = (N1 < N2) & pos
    b2 = float((Wp * near * (N1 >= (math.sqrt(2) - 1) * N2)).sum() / (Wp * near).sum())
    P2ok[lam] = b2
    S = np.where(pos, N1 / np.where(pos, N2, 1), 0.0)
    phi = np.arctan(S) * (2 / np.pi)
    slot = np.where(S == 1.0, 32, np.minimum(63, np.floor(64 * phi).astype(int)))
    cells = np.bincount(slot[pos].ravel(), weights=Wp[pos].ravel(), minlength=64) / Z
    dfc = 6 - H(cells)
    if lam == 100: P3ok = dfc > 1
    say(f"  lambda = {lam}: P(b1 = 0) = {b1zero:.12f}, formula {formula:.12f} {ok1}; P(n1 = n2) = {tie:.5f}; "
        f"P(b2 = 1 given b1 = 0) = {b2:.6f}; deficit at K = 64: {dfc:.3f} bits")
V["P1"] = P1ok; V["P2"] = P2ok[100] > 0.9 and P2ok[1000] > 0.99; V["P3"] = P3ok
say("")

# ================================================================ Part K
say("Part K: three values a cycle")
s, y = sp.symbols("s y", real=True)
w = lambda x: (1 + sp.I * x) / (1 - sp.I * x)
T3 = (3 * s - s**3) / (1 - 3 * s**2)
k1a = sp.simplify(w(T3) - w(s)**3) == 0
k1b = sp.simplify(w(-1 / T3) + w(s)**3) == 0
dT3 = sp.simplify(sp.diff(T3, s))
say(f"K1: w(T3) = w^3: {k1a}; w(-1/T3) = -w^3: {k1b}; T3' = {sp.factor(dT3)}")
cau = lambda x: 1 / (sp.pi * (1 + x**2))
poly = sp.expand((3 * s - s**3) - y * (1 - 3 * s**2))
Lf = sp.simplify(sp.RootSum(sp.Poly(poly, s), sp.Lambda(s, cau(s) / dT3)))
k1c = sp.simplify(Lf - cau(y)) == 0
say(f"K1: the whole-line transfer of T3 (three preimages, RootSum) keeps C(0, 1): {k1c}")
mp.mp.dps = 50
def half_transfer(yv):
    yv = mp.mpf(yv); tot = 0
    for target, lo_, hi_ in [(yv, 0, 1 / mp.sqrt(3)), (yv, mp.sqrt(3), mp.inf), (-1 / yv, 1 / mp.sqrt(3), mp.sqrt(3))]:
        for r in mp.polyroots([-1, 3 * target, 3, -target], maxsteps=200, extraprec=200):
            if abs(mp.im(r)) < mp.mpf(10)**-40 and lo_ < mp.re(r) < hi_:
                x = mp.re(r)
                d = 3 * (1 + x * x)**2 / (1 - 3 * x * x)**2
                if target is not yv: d = d / target**2      # d/ds of -1/T3 = T3'/T3^2, T3 = target
                tot += 2 / (mp.pi * (1 + x * x)) / d
    return tot
hw = max(abs(half_transfer(v) - 2 / (mp.pi * (1 + mp.mpf(v)**2))) for v in ["0.1", "0.5", "1", "1.7", "3", "11"])
k1d = hw < mp.mpf(10)**-40
say(f"K1: the half-line three-branch transfer keeps 2/(pi(1 + s^2)) at six points: worst off {mp.nstr(hw, 2)} {k1d}")
def tern(sv, m):
    sv = np.array(sv, dtype=np.float64); idx = np.zeros(len(sv), dtype=np.int64)
    with np.errstate(divide="ignore", invalid="ignore"):
        for _ in range(m):
            q = sv * sv
            slot = np.where(3.0 * q < 1.0, 0, np.where(q >= 3.0, 2, 1))
            t = (3.0 * sv - sv * q) / (1.0 - 3.0 * q)
            sv = np.where(slot == 1, -1.0 / t, t); idx = idx * 3 + slot
    return idx
TWO_OVER_PI = 2 / mp.pi
K2 = True; K3 = True
for label, sv in DATA.items():
    N = len(sv)
    COUNT["sqrt"] = COUNT["calls"] = 0
    Lb["instrument"](True); I4 = tern(sv, 4); Lb["instrument"](False); calls = dict(COUNT)
    R4 = np.array([int(mp.floor(81 * TWO_OVER_PI * mp.atan(mp.mpf(float(v))))) for v in sv], dtype=np.int64)
    E = np.array([float(mp.tan(k * mp.pi / 162)) for k in range(1, 81)])
    pos = np.clip(np.searchsorted(E, sv), 0, 79)
    rel = np.minimum(np.abs(sv - E[pos]) / E[pos], np.abs(sv - E[np.maximum(pos - 1, 0)]) / E[np.maximum(pos - 1, 0)])
    nearedge = rel < 1e-14
    for K in (3, 9, 27, 81):
        dv = 81 // K; a = I4 // dv; r = R4 // dv
        off = a != r; bad = int((off & ~nearedge).sum()); rep = int((off & nearedge).sum())
        dfc = math.log2(K) - H(np.bincount(a, minlength=K) / N)
        band = 4e-4 if label == "KiDS" else 1e-4
        ok = bad == 0; K2 &= ok
        if K == 81: K3 &= dfc <= band
        say(f"  {label} K = {K:2d}: off the reference {bad} (+ {rep} within 1e-14 of an edge); deficit {dfc:.3e}" + (f" (band {band:g})" if K == 81 else "") + f" {ok}")
    say(f"  {label}: slopes within 1e-14 (relative) of a K = 81 edge: {int(nearedge.sum())}; reader: {calls['calls']} transcendental calls, {calls['sqrt']} square roots")
    K2 &= calls["calls"] == 0 and calls["sqrt"] == 0
V["K1"] = k1a and k1b and k1c and k1d; V["K2"] = K2; V["K3"] = K3
KC4K = V["K1"] and K2
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC4J: {'not killed' if KC4J else 'KILLED'}")
say(f"KC4R: {'not killed' if KC4R else 'KILLED'}")
say(f"KC4K: {'not killed' if KC4K else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
