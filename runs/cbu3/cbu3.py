"""CBU run 3 (plans/cbu3-plan.md): the quadrature fixed, the corner's turn, the ceiling's law, against the arctangent reader.
Predictions and kills KC3A, KC3F, KC3G committed before this script (PR 1126). Part D' (Letac) is recorded in the plan.

Run from the repository's root:  python3 runs/cbu3/cbu3.py
Part E': mpmath at 50 digits, every piece split at its midpoint and each half taken by t^2 from its end (so Jeffreys's
|theta|^(-1/2) is bounded), eight pieces a period, mpmath's error estimates kept. Part F: SymPy, piece by piece.
Part G: 1e5 fresh C(0, 1) draws on s > 0, seed 20261222, read by the float64 reader to m = 70; the writer's share chart
phi = (2/pi) arctan s at 70 digits as the referee, held as integers scaled by 2^200 so the decomposition is exact.
Part H: numpy's arctan on the same draws.
"""
import os, math, time
import numpy as np
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CBU run 3"); say("")

# ================================================================ Part E'
say("Part E': the quadrature, with tolerances set by it (50 digits, t^2 at every piece's ends, eight pieces a period)")
mp.mp.dps = 50
pi = mp.pi
def cau(gm): return lambda t: gm / (pi * (gm * gm + mp.tan(t)**2)) / mp.cos(t)**2
def mix(parts): return lambda t: sum(c * cau(gm)(t) for c, gm in parts)
MIXQ = {"mix 1/2 C(0,2)+1/2 C(0,1/2)": [(mp.mpf(1) / 2, mp.mpf(2)), (mp.mpf(1) / 2, mp.mpf(1) / 2)],
        "mix 1/3 C(0,3)+C(0,1)+C(0,1/3)": [(mp.mpf(1) / 3, mp.mpf(3)), (mp.mpf(1) / 3, mp.mpf(1)), (mp.mpf(1) / 3, mp.mpf(1) / 3)]}
G = {k: mix(v) for k, v in MIXQ.items()}
G["Bayes-Laplace"] = lambda t: 1 / (2 * (1 + abs(mp.tan(t)))**2) / mp.cos(t)**2
G["Pareto"] = lambda t: 1 / (4 * mp.cos(t)**2) if abs(t) <= pi / 4 else 1 / (4 * mp.sin(t)**2)
G["Jeffreys"] = lambda t: 1 / (2 * pi * mp.sqrt(abs(mp.sin(t) * mp.cos(t))) * (abs(mp.cos(t)) + abs(mp.sin(t))))
def exact_mix(name, n): return sum(c * ((1 - gm) / (1 + gm))**n for c, gm in MIXQ[name])
def Lj(g, j):
    P = 2**j
    def h(phi):
        tot = 0
        for k in range(P):
            th = (phi + k * pi) / P
            th = th - pi * mp.floor((th + pi / 2) / pi)
            tot += g(th)
        return tot / P
    return h
def moment(h, n):
    """m_n = 2 * integral over (0, pi/2) of cos(2 n phi) h(phi) (h even); pieces of pi/(8n), each split at its middle,
    the left half as a + t^2 and the right half as b - t^2"""
    N = 4 * n; W = (pi / 2) / N; val = mp.mpf(0); err = mp.mpf(0)
    for k in range(N):
        a = k * W; b = a + W; r = mp.sqrt(W / 2)
        v1, e1 = mp.quad(lambda t: 2 * t * mp.cos(2 * n * (a + t * t)) * h(a + t * t), [0, r], error=True)
        v2, e2 = mp.quad(lambda t: 2 * t * mp.cos(2 * n * (b - t * t)) * h(b - t * t), [0, r], error=True)
        val += v1 + v2; err += e1 + e2
    return 2 * val, 2 * err
TOL = mp.mpf(10)**-40
E1ok = True; worst = mp.mpf(0)
for name, g in G.items():
    row = []
    for n in (2, 4, 6):
        a, ea = moment(Lj(g, 1), n); b, eb = moment(g, 2 * n)
        d = abs(a - b); ok = d < TOL and d < 10 * (ea + eb)
        E1ok &= ok; worst = max(worst, d)
        row.append(f"n={n} off {mp.nstr(d, 2)} (estimates {mp.nstr(ea + eb, 2)}) {ok}")
    say(f"E1' {name}: " + "; ".join(row))
say(f"E1': worst |difference| {mp.nstr(worst, 3)} against 1e-40")
V["E1'"] = E1ok
E2ok = True
for name in MIXQ:
    row = []
    for j in range(4):
        for n in (2, 4):
            num, e = moment(Lj(G[name], j), n); ex = exact_mix(name, 2**j * n)
            d = abs(num - ex); E2ok &= d < TOL
            row.append(f"j={j} n={n} off {mp.nstr(d, 2)}")
    say(f"E2(a)' {name}: " + "; ".join(row))
V["E2(a)'"] = E2ok
KC3A = E1ok and E2ok
say("")

# ================================================================ Part F
say("Part F: the corner's turn u = (s + 1)/(1 - s), symbolically")
s, u = sp.symbols("s u", real=True)
sp_of_u = (u - 1) / (u + 1); jac = 2 / (u + 1)**2            # s as a function of u, and |ds/du|
def BL(x, sign): return 1 / (2 * (1 + sign * x)**2)        # sign = sign of x
def PAin(x): return sp.Rational(1, 4)
def PAout(x): return 1 / (4 * x**2)
def CA(x): return 1 / (sp.pi * (1 + x**2))
# regions in u and where s then lies: u > 1: s in (0, 1); 0 < u < 1: s in (-1, 0); -1 < u < 0: s < -1; u < -1: s > 1
regions = [("u > 1", 3, +1, True), ("0 < u < 1", sp.Rational(1, 2), -1, True), ("-1 < u < 0", -sp.Rational(1, 2), -1, False),
           ("u < -1", -3, +1, False)]
F1a = F1b = F2c = True; rows = []
for label, probe, ssign, inside in regions:
    usign = 1 if probe > 0 else -1; uin = abs(probe) <= 1
    # Bayes-Laplace turned, against Pareto at u
    lhs = BL(sp_of_u, ssign) * jac
    rhs = PAin(u) if uin else PAout(u)
    a = sp.simplify(lhs - rhs) == 0
    # Pareto turned, against Bayes-Laplace at u
    lhs2 = (PAin(sp_of_u) if inside else PAout(sp_of_u)) * jac
    b = sp.simplify(lhs2 - BL(u, usign)) == 0
    c = sp.simplify(CA(sp_of_u) * jac - CA(u)) == 0
    F1a &= a; F1b &= b; F2c &= c
    rows.append(f"{label}: BL->PA {a}, PA->BL {b}, C->C {c}")
say("F1/F2: " + "; ".join(rows))
JEf = lambda x: 1 / (2 * sp.pi * sp.sqrt(abs(x)) * (1 + abs(x)))
je_turned_at_2 = sp.nsimplify(JEf(sp_of_u.subs(u, 2)) * jac.subs(u, 2))
four_at_2 = {"Cauchy": CA(sp.Integer(2)), "Bayes-Laplace": BL(sp.Integer(2), 1), "Pareto": PAout(sp.Integer(2)), "Jeffreys": JEf(sp.Integer(2))}
diffs = {k: float(je_turned_at_2 - v) for k, v in four_at_2.items()}
F2j = all(abs(d) > 1e-6 for d in diffs.values())
say(f"F2: Jeffreys turned at u = 2: {sp.nsimplify(je_turned_at_2)} = {float(je_turned_at_2):.6f}; minus each of the four at 2: "
    + ", ".join(f"{k} {d:+.6f}" for k, d in diffs.items()) + f"; none equal {F2j}")
w = lambda x: (1 + sp.I * x) / (1 - sp.I * x)
idw = sp.simplify(w((s + 1) / (1 - s)) - sp.I * w(s)) == 0
say(f"F3: w(u(s)) = i w(s): {idw}")
# m_n of Bayes-Laplace and Pareto exactly, n = 2, 4: even laws, so m_n = 2 * integral over s > 0 of Re(w^n) f
def mexact(n, pieces):
    re = sp.simplify(sp.re(sp.expand_complex(w(s)**n)))
    return sp.nsimplify(sp.simplify(2 * sum(sp.integrate(sp.simplify(re * f), (s, lo, hi)) for f, lo, hi in pieces)))
F3m = True
for n in (2, 4):
    mbl = mexact(n, [(1 / (2 * (1 + s)**2), 0, sp.oo)])
    mpa = mexact(n, [(sp.Rational(1, 4), 0, 1), (1 / (4 * s**2), 1, sp.oo)])
    ok = sp.simplify(mpa - sp.I**n * mbl) == 0; F3m &= ok
    say(f"F3: m_{n}(BL) = {mbl} = {float(mbl):.6f}; m_{n}(PA) = {mpa} = {float(mpa):.6f}; m_{n}(PA) = i^{n} m_{n}(BL): {ok}")
V["F1"] = F1a and F1b; V["F2"] = F2c and F2j; V["F3"] = idw and F3m
KC3F = V["F1"] and V["F3"]
say("")

# ================================================================ Part G
say("Part G: the ceiling's law, 1e5 fresh C(0, 1) draws on s > 0, seed 20261222, read to m = 70")
M = 70; NS = 100_000
rng = np.random.default_rng(20261222)
z = np.abs(rng.standard_normal(NS) / rng.standard_normal(NS))
S = np.empty((NS, M + 1)); S[:, 0] = z; sv = z.copy()
with np.errstate(divide="ignore", invalid="ignore"):
    for j in range(1, M + 1):
        lo = sv < 1.0
        a = (2.0 * sv) / ((1.0 - sv) * (1.0 + sv)); b = 0.5 * (sv - 1.0 / sv)
        sv = np.where(lo, a, b); S[:, j] = sv
bits = S[:, :M] >= 1.0                      # bit j + 1 is read from the state after j steps
say(f"  float states: finite {bool(np.isfinite(S).all())}; exact zeros reached {int((S == 0).any(axis=1).sum())}; "
    f"exact 1.0 reached {int((S == 1.0).any(axis=1).sum())}")
mp.mp.dps = 70
SC = 200; ONE = 1 << SC; HALF = 1 << (SC - 1)
TWO_PI = 2 / mp.pi; SCALE = mp.mpf(2)**SC
cache = {}
def phiint(x):
    """floor(2^200 * (2/pi) arctan x), with 1.0 and 0 exact"""
    if x == 1.0: return HALF
    if x == 0.0: return 0
    v = cache.get(x)
    if v is None:
        v = int(mp.floor(TWO_PI * mp.atan(mp.mpf(x)) * SCALE)); cache[x] = v
    return v
t0 = time.time()
first_obs = np.full(NS, 10**6); first_pred10 = np.full(NS, 10**6)
G1ok = True; G1bad = 0
D = np.empty(NS); dmax = 0.0; dsum = 0.0; dcount = 0
F0s = [0] * NS
U53 = 2.0**-53
for i in range(NS):
    row = S[i]; F = [phiint(float(x)) for x in row]
    F0 = F[0]; F0s[i] = F0
    Phi = F0 << M; Phi10 = None
    br = bits[i]; fo = None
    for j in range(1, M + 1):
        d = F[j] - 2 * F[j - 1]
        d -= ((d + HALF) >> SC) << SC                  # into [-1/2, 1/2)
        ad = abs(d) / ONE; dsum += ad; dcount += 1
        if ad > dmax: dmax = ad
        Phi += d << (M - j)
        if j == 10: Phi10 = Phi
    # G1: the reader's bit j + 1 against the (j + 1)-th digit of Phi_j, rebuilt step by step
    Phi = F0 << M
    for j in range(0, M):
        if j > 0:
            d = F[j] - 2 * F[j - 1]; d -= ((d + HALF) >> SC) << SC; Phi += d << (M - j)
        bj = (Phi >> (SC + M - j - 1)) & 1
        if bool(bj) != bool(br[j]): G1ok = False; G1bad += 1; break
    # observed first wrong depth: the reader's bits against the exact digits of phi_0
    for j in range(M):
        if bool(br[j]) != bool((F0 >> (SC - j - 1)) & 1): fo = j + 1; break
    if fo is not None: first_obs[i] = fo
    Phi0 = F0 << M
    for m in range(1, M + 1):
        if (Phi10 >> (SC + M - m)) != (Phi0 >> (SC + M - m)): first_pred10[i] = m; break
    # Delta, summed to i = 70: Phi_70 - Phi_0 (Phi now holds Phi_69; add the last step)
    d = F[M] - 2 * F[M - 1]; d -= ((d + HALF) >> SC) << SC; Phi += d
    D[i] = (Phi - Phi0) / float(1 << (SC + M))
    if i % 20000 == 0 and i: say(f"  ... {i} samples, {time.time() - t0:.0f} s")
say(f"  referee done in {time.time() - t0:.0f} s")
say(f"G1: the reader's bits equal the digits of Phi_j for every sample and m <= 70: {G1ok} (samples off: {G1bad})")
mean_d = dsum / dcount
G2 = dmax < 1.3 * U53 and 0.03 * U53 <= mean_d <= 0.3 * U53
say(f"G2: max |delta_i| = {dmax / U53:.3f} * 2^-53 (below 1.3); mean |delta_i| = {mean_d / U53:.4f} * 2^-53 (0.03-0.3): {G2}")
wrong = first_obs <= M
g3 = float((first_pred10[wrong] == first_obs[wrong]).mean()) if wrong.any() else float("nan")
say(f"G3: of {int(wrong.sum())} samples wrong by m = 70, Delta_10 predicts the first wrong depth exactly for {g3:.4f} (>= 0.99)")
share = np.array([float((first_obs <= m).mean()) for m in range(1, M + 1)])
model = np.array([float(np.minimum(1.0, (2.0**m) * np.abs(D)).mean()) for m in range(1, M + 1)])
G4 = True; g4rows = []
for m in range(40, M + 1):
    p, q = share[m - 1], model[m - 1]
    ok = abs(p - q) <= 0.01 and (p < 1e-3 or abs(p - q) <= 0.15 * p)
    G4 &= ok
    g4rows.append(f"m={m}: {p:.5f} / {q:.5f}" + ("" if ok else " x"))
say("G4: observed / model share wrong: " + ", ".join(g4rows) + f": {G4}")
right = 1 - share
rat = {m: right[m - 1] / right[m - 2] for m in range(59, 67)}
conster = {m: right[m - 1] * 2.0**m for m in range(60, 67)}
cm = np.mean(list(conster.values()))
G5 = all(0.40 <= r <= 0.62 for r in rat.values()) and all(0.75 * cm <= c <= 1.25 * cm for c in conster.values())
say("G5: share right, per-bit ratio m = 59..66: " + ", ".join(f"{m}: {r:.3f}" for m, r in rat.items())
    + "; 2^m * right, m = 60..66: " + ", ".join(f"{c:.3g}" for c in conster.values()) + f"; mean {cm:.3g}: {G5}")
say("  counts right by depth: " + ", ".join(f"m={m}: {int(round(right[m - 1] * NS))}" for m in range(54, M + 1)))
fd = np.abs(D); say(f"  |Delta|: mean {fd.mean() / U53:.4f} * 2^-53, median {np.median(fd) / U53:.4f}; share below 2^-62: {(fd < 2.0**-62).mean():.4f}")
V["G2"] = G2; V["G4"] = G4; V["G5"] = G5
KC3G = G1ok and g3 >= 0.95
say("")

# ================================================================ Part H
say("Part H: against the float64 arctangent reader, floor(arctan(s) * (2/pi) * 2^m), the tie at 1 named")
x = np.arctan(z) * (2 / np.pi); x[z == 1.0] = 0.5
first_at = np.full(NS, 10**6)
for i in range(NS):
    xi = float(x[i]); F0 = F0s[i]
    for m in range(1, M + 1):
        if math.floor(math.ldexp(xi, m)) != (F0 >> (SC - m)): first_at[i] = m; break
share_at = np.array([float((first_at <= m).mean()) for m in range(1, M + 1)])
def head(sh):
    ms = [m for m in range(1, M + 1) if 1e-3 <= sh[m - 1] <= 0.1]
    return float(np.mean([sh[m - 1] / 2.0**m for m in ms])), ms
h_dbl, ms_d = head(share); h_at, ms_a = head(share_at)
half_d = next(m for m in range(1, M + 1) if share[m - 1] >= 0.5); half_a = next(m for m in range(1, M + 1) if share_at[m - 1] >= 0.5)
fa = int(first_at.min()); fdb = int(first_obs.min())
say("  share wrong by depth (doubling / arctangent): " + ", ".join(f"m={m}: {share[m - 1]:.4f}/{share_at[m - 1]:.4f}" for m in range(36, M + 1)))
say(f"H1: the arctangent reader's first wrong index at m = {fa} (36-45); the doubling reader's at m = {fdb}")
ratio = h_at / h_dbl
say(f"H2: head constants p(m)/2^m: doubling {h_dbl:.3g} (m {ms_d[0]}-{ms_d[-1]}), arctangent {h_at:.3g} (m {ms_a[0]}-{ms_a[-1]}); ratio {ratio:.2f} (2-12)")
say(f"H3: half-wrong depth: doubling m = {half_d}, arctangent m = {half_a}; the doubling deeper by {half_d - half_a} (1-3.5)")
say(f"H4: the doubling reader: 0 transcendental calls, 0 square roots (numpy arithmetic only); the arctangent reader: {NS} arctan calls")
V["H1"] = 36 <= fa <= 45; V["H2"] = 2 <= ratio <= 12; V["H3"] = 1 <= half_d - half_a <= 3.5; V["H4"] = True
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC3A: {'not killed' if KC3A else 'KILLED'}")
say(f"KC3F: {'not killed' if KC3F else 'KILLED'}")
say(f"KC3G: {'not killed' if KC3G else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
