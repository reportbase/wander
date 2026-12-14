"""OBP run 1: the read-write cycle, one bit a pass (plans/obp-plan.md).

L: the stretch a pass, by the rational coboundary T'(s) = 2(1 + T(s)^2)/(1 + s^2).
V: rival laws lean by their relative entropy to the Cauchy; the passes drive them to it.
E: what a pass forgets, H(b1 | T(s)), and its identity with the drop in lean.

Data: LIGO and KiDS through runs/bit/bit.py's loaders (cache in BIT_CACHE, sha256 checked there).
Logarithms, entropies and quadratures are a writer's measures of the cycle; the maps themselves are rational
(and the undo needs one root, rational on the image, CNS).
"""
import os, sys, math, random, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.special import ndtr

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bit"))
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)

VERDICT = {}
def verdict(name, ok, note=""):
    VERDICT[name] = bool(ok); say(f"  {name}: {'held' if ok else 'FAILED'}{(' - ' + note) if note else ''}")

T0 = time.time()
LN2 = math.log(2.0)

# ---------- the cycle's maps (tie named: s = 1 goes up, to bit 1) ----------
def T_np(s):
    s = np.asarray(s, dtype=np.float64); out = np.empty_like(s); b = s >= 1.0
    lo = ~b; x = s[lo]; out[lo] = 2.0 * x / ((1.0 - x) * (1.0 + x))
    x = s[b]; out[b] = 0.5 * (x - 1.0 / x)
    return out
def lnTp_np(s):
    """ln T'(s) from the derivative itself (not the coboundary)."""
    s = np.asarray(s, dtype=np.float64); out = np.empty_like(s); b = s >= 1.0
    lo = ~b; x = s[lo]; out[lo] = np.log(2.0 * (1.0 + x * x)) - 2.0 * np.log((1.0 - x) * (1.0 + x))
    x = s[b]; out[b] = np.log(1.0 + x * x) - np.log(2.0 * x * x)
    return out
def undo_np(y, bit):
    r = np.sqrt(1.0 + y * y)
    return np.where(bit == 1, y + r, y / (1.0 + r))

def T_fr(s):
    return (2 * s / (1 - s * s), 0) if s < 1 else ((s - 1 / s) / 2, 1)
def Tp_fr(s):
    return 2 * (1 + s * s) / (1 - s * s) ** 2 if s < 1 else (1 + s * s) / (2 * s * s)

# =====================================================================================
say("OBP run 1: the read-write cycle, one bit a pass")
say(f"numpy {np.__version__}, sympy {sp.__version__}, mpmath {mp.__version__}")
say("")
say("== Part L: one bit a pass ==")

# L1 (a): the coboundary, symbolically on each branch
s = sp.symbols("s", positive=True)
br0 = 2 * s / (1 - s**2); br1 = (s - 1 / s) / 2
c0 = sp.simplify(sp.diff(br0, s) - 2 * (1 + br0**2) / (1 + s**2))
c1 = sp.simplify(sp.diff(br1, s) - 2 * (1 + br1**2) / (1 + s**2))
say(f"L1a: T'(s) - 2(1 + T(s)^2)/(1 + s^2) on bit 0: {c0}; on bit 1: {c1}")
l1a = (c0 == 0) and (c1 == 0)

# L1 (b): the two integrals under the Cauchy, 40 digits
mp.mp.dps = 50
mu = lambda x: 2 / mp.pi / (1 + x * x)
I_ln = mp.quad(lambda x: mp.log(1 + x * x) * mu(x), [0, 1, mp.inf])
I0 = mp.quad(lambda x: mp.log(2 * (1 + x * x) / (1 - x * x) ** 2) * mu(x), [0, 1])
I1 = mp.quad(lambda x: mp.log((1 + x * x) / (2 * x * x)) * mu(x), [1, mp.inf])
d_ln = abs(I_ln - 2 * mp.log(2)); d_T = abs(I0 + I1 - mp.log(2))
say(f"L1b: int ln(1 + s^2) dmu = {mp.nstr(I_ln, 40)}; minus 2 ln 2 = {mp.nstr(d_ln, 5)}")
say(f"     int ln T' dmu = {mp.nstr(I0, 25)} (below the corner) + {mp.nstr(I1, 25)} (above) = {mp.nstr(I0 + I1, 40)};"
    f" minus ln 2 = {mp.nstr(d_T, 5)}")
l1b = d_ln < mp.mpf("1e-35") and d_T < mp.mpf("1e-35")

# L1 (c): three passes exactly, 10^4 seeded rationals
rng = random.Random(20261214)
bad = 0
for _ in range(10000):
    x = Fr(rng.randint(0, 10**6), rng.randint(1, 10**6)); x0 = x; prod = Fr(1)
    for _k in range(3):
        prod *= Tp_fr(x); x, _b = T_fr(x)
    if prod != 8 * (1 + x * x) / (1 + x0 * x0): bad += 1
say(f"L1c: 10^4 rational slopes, three passes in fractions: product of T' = 8(1 + (T^3 s)^2)/(1 + s^2) fails on {bad}")
l1c = bad == 0
verdict("L1", l1a and l1b and l1c)

# L2: orbits from fair words, written back from the corner (CNS's undo), float64
NO, NL, DEP = 1000, 10000, 60
g = np.random.default_rng(20261214)
bits = g.integers(0, 2, size=(NO, NL + 1 + DEP), dtype=np.int8)
y = np.ones((NO, NL + 1))
for j in range(DEP - 1, -1, -1):
    y = undo_np(y, bits[:, j:j + NL + 1])
orb = y                                         # orb[:, k] has digits k .. k+59 of the word, then the corner
lt = lnTp_np(orb[:, :NL].ravel()).reshape(NO, NL)
tmean = lt.mean(axis=1)
tele = LN2 + (np.log1p(orb[:, NL] ** 2) - np.log1p(orb[:, 0] ** 2)) / NL
dmax = float(np.max(np.abs(tmean - tele)))
allm = float(lt.mean()); sig = float(lt.std()); bound = 4 * sig / math.sqrt(NO * NL)
say(f"L2: {NO} orbits of {NL} passes; time mean of ln T' against the telescoped form: max |diff| = {dmax:.3e}")
say(f"    mean over all {NO * NL} points = {allm:.9f}, ln 2 = {LN2:.9f}, diff = {allm - LN2:+.3e};"
    f" sigma = {sig:.4f}, 4 sigma/sqrt(N) = {bound:.3e}")
say(f"    orbit means: min {tmean.min():.6f}, max {tmean.max():.6f}")
verdict("L2", dmax < 1e-9 and abs(allm - LN2) <= bound)

# L3: the data
from bit import ligo, kids
data = {"LIGO": ligo(), "KiDS": kids()}
l3 = True
for name, x in data.items():
    x = x[np.isfinite(x)]
    lt = lnTp_np(x); Tx = T_np(x)
    lhs = float(lt.mean()); rhs = LN2 + float(np.log1p(Tx * Tx).mean()) - float(np.log1p(x * x).mean())
    rel = abs(lhs - rhs) / abs(lhs)
    ties = int((x == 1.0).sum())
    say(f"L3 {name}: N = {len(x)} ({ties} at s = 1 exactly, bit 1); mean ln T' = {lhs:.6f};"
        f" ln 2 + mean ln(1 + T^2) - mean ln(1 + s^2) = {rhs:.6f} (relative diff {rel:.2e});"
        f" mean - ln 2 = {lhs - LN2:+.5f} nats ({(lhs - LN2) / LN2 * 100:+.3f}%)")
    l3 = l3 and rel < 1e-10 and abs(lhs - LN2) < 0.01
verdict("L3", l3)

# L4: the rivals, pushed in float64
SIG = float(mp.asinh(1) / (mp.sqrt(2) * mp.erfinv(mp.mpf(1) / 2)))
say(f"log-normal sigma = asinh(1)/Phi^-1(3/4) = {SIG:.6f}")
g = np.random.default_rng(42)
p = g.random(10**6); bl = p / (1.0 - p)
ln_ = np.exp(SIG * g.standard_normal(10**6))
l4 = True
for name, x in (("Bayes-Laplace", bl), ("log-normal", ln_)):
    x = x.copy()
    lt = lnTp_np(x); Tx = T_np(x)
    dev0 = float(lt.mean()) - LN2; cob = float(np.log1p(Tx * Tx).mean()) - float(np.log1p(x * x).mean())
    say(f"L4 {name}: n = 0: mean ln T' - ln 2 = {dev0:+.6f}; change in mean ln(1 + s^2) = {cob:+.6f};"
        f" diff {abs(dev0 - cob):.2e}")
    ok = abs(dev0 - cob) < 1e-10
    for n in range(1, 11):
        x = T_np(x); lt = lnTp_np(x); m = float(lt.mean()); sg = float(lt.std()); b = 4 * sg / 1000.0
        flag = ""
        if n >= 6:
            ok = ok and abs(m - LN2) <= b; flag = " (in bound)" if abs(m - LN2) <= b else " (OUT of bound)"
        say(f"    n = {n:2d}: mean ln T' - ln 2 = {m - LN2:+.6f}, 4 sigma/sqrt(N) = {b:.6f}{flag}")
    l4 = l4 and ok
verdict("L4", l4)
say("Kill KRL: " + ("not killed" if all(VERDICT[k] for k in ("L1", "L2", "L3", "L4")) else "KILLED"))
say(f"[{time.time() - T0:.0f} s]")

# =====================================================================================
say("")
say("== Part V: the rivals lean, and the cycle drives them to the Cauchy ==")

# edges by the undo recursion from the corner, float64 and mpmath
def edges_float(m):
    e = np.array([1.0])
    for _ in range(m - 1):
        r = np.sqrt(1.0 + e * e)
        e = np.concatenate([e / (1.0 + r), [1.0], e + r])
    return e
def edges_mp(m):
    e = [mp.mpf(1)]
    for _ in range(m - 1):
        lo = [x / (1 + mp.sqrt(1 + x * x)) for x in e]; hi = [x + mp.sqrt(1 + x * x) for x in e]
        e = lo + [mp.mpf(1)] + hi
    return e
MV = 16
mp.mp.dps = 40
E16 = edges_mp(MV)
tanE = [mp.tan(j * mp.pi / 2 ** (MV + 1)) for j in range(1, 2 ** MV)]
emp = max(abs(a - b) / b for a, b in zip(E16, tanE))
ef = edges_float(MV); efr = float(np.max(np.abs(ef - np.array([float(t) for t in tanE])) / np.array([float(t) for t in tanE])))
say(f"edges at depth {MV} ({len(E16)}): mpmath against tan(j pi/2^17) max relative {mp.nstr(emp, 3)};"
    f" float64 {efr:.2e}")
v_edges = emp < mp.mpf("1e-30") and efr < 1e-12

CDF = {
    "Cauchy": lambda x: 2 / mp.pi * mp.atan(x),
    "Bayes-Laplace": lambda x: x / (1 + x),
    "Jeffreys": lambda x: 2 / mp.pi * mp.atan(mp.sqrt(x)),
    "log-normal": lambda x: mp.ncdf(mp.log(x) / mp.mpf(SIG_MP)) if x > 0 else mp.mpf(0),
}
SIG_MP = mp.asinh(1) / (mp.sqrt(2) * mp.erfinv(mp.mpf(1) / 2))
DENS = {
    "Bayes-Laplace": lambda x: 1 / (1 + x) ** 2,
    "Jeffreys": lambda x: 1 / (mp.pi * mp.sqrt(x) * (1 + x)),
    "log-normal": lambda x: mp.npdf(mp.log(x) / SIG_MP) / (SIG_MP * x),
}
def masses_mp(name, m):
    F = CDF[name]; v = [mp.mpf(0)] + [F(x) for x in E16] + [mp.mpf(1)]
    p = [v[i + 1] - v[i] for i in range(len(v) - 1)]
    while len(p) > 2 ** m: p = [p[2 * i] + p[2 * i + 1] for i in range(len(p) // 2)]
    return p
def Dbits(p):
    m = int(round(math.log2(len(p)))); return mp.fsum(q * mp.log(q * 2 ** m, 2) for q in p if q > 0)
def KL_quad(name):
    f = DENS[name]
    lo = mp.quad(lambda x: f(x) * mp.log(f(x) / mu(x)), [0, 1], maxdegree=10)
    hi = mp.quad(lambda u: f(1 / u) * mp.log(f(1 / u) / mu(1 / u)) / u**2, [0, 1], maxdegree=10)
    return lo, hi

v1 = v_edges
KLs = {}
for name in ("Cauchy", "Bayes-Laplace", "Jeffreys", "log-normal"):
    p16 = masses_mp(name, MV); D = []
    p = p16
    for m in range(MV, 0, -1):
        D.append(Dbits(p)); p = [p[2 * i] + p[2 * i + 1] for i in range(len(p) // 2)]
    D = D[::-1]  # D[m-1] for m = 1..16
    if name == "Cauchy":
        mx = max(abs(d) for d in D)
        say(f"V1 Cauchy: max |D_m|, m = 1..16: {mp.nstr(mx, 3)} bits")
        v1 = v1 and mx < mp.mpf("1e-25"); continue
    lo, hi = KL_quad(name); KL = lo + hi; KLs[name] = KL; KLb = KL / mp.log(2)
    inc = all(D[i + 1] > D[i] for i in range(1, MV - 1))
    tol = mp.mpf("0.05") if name == "Jeffreys" else mp.mpf("0.01")
    rel = abs(D[-1] - KLb) / KLb
    say(f"V1 {name}: D_1 = {mp.nstr(D[0], 3)}; D_2..D_16 = " + ", ".join(mp.nstr(d, 6) for d in D[1:]))
    say(f"    KL(nu||mu) = {mp.nstr(KL, 20)} nats (below the corner {mp.nstr(lo, 12)}, above {mp.nstr(hi, 12)})"
        f" = {mp.nstr(KLb, 12)} bits; D_16 short of it by {mp.nstr(rel * 100, 4)}% (bound {mp.nstr(tol * 100, 2)}%);"
        f" strictly increasing from m = 2: {inc}")
    v1 = v1 and abs(D[0]) < mp.mpf("1e-25") and inc and rel <= tol
verdict("V1", v1)

# V2: the drive, float64, depth n + 10 up to 22
def phi_bits(x):
    """(1 + x) ln(1 + x) - x, in bits, stable for small x."""
    x = np.asarray(x, dtype=np.float64); out = np.empty_like(x); sm = np.abs(x) < 1e-4
    xs = x[sm]; out[sm] = xs**2 / 2 - xs**3 / 6 + xs**4 / 12 - xs**5 / 20
    xl = x[~sm]; out[~sm] = (1 + xl) * np.log1p(xl) - xl
    return out / LN2
CDF_NP = {
    "Bayes-Laplace": lambda x: x / (1.0 + x),
    "Jeffreys": lambda x: 2.0 / np.pi * np.arctan(np.sqrt(x)),
    "log-normal": lambda x: ndtr(np.log(x) / SIG),
}
E22 = edges_float(22)
W = 10; v2 = True
for name, F in CDF_NP.items():
    v = np.concatenate([[0.0], F(E22), [1.0]]); p22 = np.diff(v)
    D = []
    for n in range(0, 13):
        d = n + W
        pd = p22.reshape(2 ** d, 2 ** (22 - d)).sum(axis=1)
        P = pd.reshape(2 ** n, 2 ** W).sum(axis=0)
        q = 2.0 ** -W; x = (P - q) / q
        D.append(float(np.sum(q * phi_bits(x))))
    dec = all(D[i + 1] < D[i] for i in range(12))
    if name == "Jeffreys":
        ok = dec and D[10] <= D[0] / 10; extra = f"D(10)/D(0) = {D[10] / D[0]:.4f}"
    else:
        ok = dec and D[6] < 1e-6; extra = f"D(6) = {D[6]:.3e}"
    say(f"V2 {name}: D_10 after n passes, n = 0..12: " + ", ".join(f"{d:.3e}" for d in D))
    say(f"    strictly decreasing: {dec}; {extra}")
    v2 = v2 and ok
verdict("V2", v2)
say("Kill KRV: " + ("not killed" if VERDICT["V1"] and VERDICT["V2"] else "KILLED"))
say(f"[{time.time() - T0:.0f} s]")

# =====================================================================================
say("")
say("== Part E: what one pass forgets ==")
t = sp.symbols("t", positive=True)        # y = (t - 1/t)/2, t >= 1, sqrt(1 + y^2) = (t + 1/t)/2
yv = (t - 1 / t) / 2; rv = (t + 1 / t) / 2
a0 = yv / (1 + rv); a1 = yv + rv
h = lambda x: 1 / (1 + x**2)
Tp0 = lambda x: 2 * (1 + x**2) / (1 - x**2) ** 2
Tp1 = lambda x: (1 + x**2) / (2 * x**2)
e0 = sp.simplify(h(a0) / Tp0(a0) - h(yv) / 2); e1 = sp.simplify(h(a1) / Tp1(a1) - h(yv) / 2)
say(f"E1: with y = (t - 1/t)/2 (every y >= 0 once, t >= 1): a0 = {sp.simplify(a0)}, a1 = {sp.simplify(a1)};"
    f" h(a0)/T'(a0) - h(y)/2 = {e0}; h(a1)/T'(a1) - h(y)/2 = {e1}")
mp.mp.dps = 40; rr = random.Random(7); spot = mp.mpf(0)
for _ in range(200):
    Y = mp.mpf(rr.random()) * 10 ** rr.randint(-6, 6); R = mp.sqrt(1 + Y * Y)
    A0 = (R - 1) / Y; A1 = Y + R
    spot = max(spot, abs(1 / (1 + A0**2) / Tp0(A0) - 1 / (1 + Y**2) / 2), abs(1 / (1 + A1**2) / Tp1(A1) - 1 / (1 + Y**2) / 2))
say(f"    the plan's root forms at 200 random y, 40 digits: max |diff| = {mp.nstr(spot, 3)}")
verdict("E1", e0 == 0 and e1 == 0 and spot < mp.mpf("1e-35"))

def pushed(f):
    def w(Y):
        R = mp.sqrt(1 + Y * Y); A0 = Y / (1 + R); A1 = Y + R
        return f(A0) / Tp0(A0), f(A1) / Tp1(A1)
    return w
def h2(q): return -(q * mp.log(q, 2) + (1 - q) * mp.log(1 - q, 2)) if 0 < q < 1 else mp.mpf(0)
e2 = True
for name, f in DENS.items():
    w = pushed(f)
    def Hint(Y):
        w0, w1 = w(Y); tot = w0 + w1; return tot * h2(w0 / tot)
    def KLint(Y):
        w0, w1 = w(Y); tot = w0 + w1; return tot * mp.log(tot / mu(Y))
    def both(fun):
        lo = mp.quad(fun, [0, 1], maxdegree=10); hi = mp.quad(lambda u: fun(1 / u) / u**2, [0, 1], maxdegree=10)
        return lo + hi
    H = both(Hint); KL1 = both(KLint); KL0 = KLs[name]
    viaid = 1 - (KL0 - KL1) / mp.log(2)
    tot1 = both(lambda Y: sum(w(Y)))
    say(f"E2 {name}: pushed law's total {mp.nstr(tot1, 25)}; H(b1|T(s)) directly = {mp.nstr(H, 25)} bits;"
        f" through the identity = {mp.nstr(viaid, 25)}; diff {mp.nstr(abs(H - viaid), 3)};"
        f" KL before {mp.nstr(KL0, 12)}, after {mp.nstr(KL1, 12)} nats; short of a bit by {mp.nstr(1 - H, 6)}")
    e2 = e2 and abs(H - viaid) < mp.mpf("1e-20") and H < 1 - mp.mpf("1e-3")
verdict("E2", e2)

# E3: the data, word counts at m = 6
def word_entropies(x, m):
    ed = edges_float(m + 1)
    j = np.searchsorted(ed, x, side="right")            # a value on an edge goes up
    def H(idx, K):
        c = np.bincount(idx, minlength=K).astype(np.float64); p = c[c > 0] / c.sum(); return float(-(p * np.log2(p)).sum())
    return H(j, 2 ** (m + 1)), H(j % 2 ** m, 2 ** m)
e3 = True
for name, x in data.items():
    x = x[np.isfinite(x)]
    sets = [("", x)] if name == "LIGO" else [(" without the ties", x[x != 1.0]), (" with the ties (reported)", x)]
    for lab, xx in sets:
        Hm1, HmT = word_entropies(xx, 6); Hc = Hm1 - HmT
        say(f"E3 {name}{lab}: N = {len(xx)}; H_7 = {Hm1:.6f}, H_6(T#) = {HmT:.6f}; H(b1 | digits 2..7) = {Hc:.6f} bits"
            f" (short of a bit by {1 - Hc:.2e})")
        if "reported" not in lab: e3 = e3 and Hc >= 1 - 1e-3
verdict("E3", e3)
say("Kill KRE: " + ("not killed" if all(VERDICT[k] for k in ("E1", "E2", "E3")) else "KILLED"))
say("")
say("Verdicts: " + ", ".join(f"{k} {'held' if v else 'failed'}" for k, v in VERDICT.items()))
say(f"[{time.time() - T0:.0f} s]")

out = os.environ.get("OBP_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"))
open(out, "w").write("\n".join(OUT) + "\n")
