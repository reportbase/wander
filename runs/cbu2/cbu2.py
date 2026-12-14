"""CBU run 2 (plans/cbu2-plan.md): uniqueness through the Cayley variable, the corner's tie named, the ceiling to m = 62.
Predictions and kills KC2A, KC2C committed before this script (PR 1121). Part D (the prior art) is recorded in the plan.

Run from the repository's root:  python3 runs/cbu2/cbu2.py
Part E: SymPy for the identities; mpmath (40-60 digits) for E1 and the mixtures; numpy Gauss-Legendre for the rivals'
high moments, in the turn's share chart (w^n = e^(2 i n theta)), the writer's route for the number, named.
Part C': BIT run 1's loaders, lay() and ent() taken from runs/bit/bit.py by name, as run 1 did. C6': seed 20261221.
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

# ================================================================ Part E
say("CBU run 2"); say(""); say("Part E: uniqueness in the Cayley variable")
s = sp.symbols("s", real=True)
w = lambda x: (1 + sp.I * x) / (1 - sp.I * x)
idT = sp.simplify(w(2 * s / (1 - s**2)) - w(s)**2) == 0
idB = sp.simplify(w((s - 1 / s) / 2) + w(s)**2) == 0
say(f"E1: w(T2(s)) = w(s)^2: {idT}; w(B2(s)) = -w(s)^2: {idB}")

# densities in the share chart: g(theta) = f(tan theta) sec^2 theta on (-pi/2, pi/2); all five are even and A2-symmetric
def mk(M):
    pi = M.pi
    def cau(gm): return lambda t: gm / (pi * (gm * gm + M.tan(t)**2)) / M.cos(t)**2
    def mix(parts): return lambda t: sum(c * cau(gm)(t) for c, gm in parts)
    BL = lambda t: 1 / (2 * (1 + abs(M.tan(t)))**2) / M.cos(t)**2
    PA = lambda t: (M.mpf(1) / 4 if M is mp else 0.25) / M.cos(t)**2 if abs(t) <= pi / 4 else 1 / (4 * M.sin(t)**2)
    JE = lambda t: 1 / (2 * pi * M.sqrt(abs(M.sin(t) * M.cos(t))) * (abs(M.cos(t)) + abs(M.sin(t))))
    return {"mix 1/2 C(0,2)+1/2 C(0,1/2)": mix([(M.mpf(1) / 2 if M is mp else .5, 2), (M.mpf(1) / 2 if M is mp else .5, M.mpf(1) / 2 if M is mp else .5)]),
            "mix 1/3 C(0,3)+C(0,1)+C(0,1/3)": mix([(M.mpf(1) / 3 if M is mp else 1 / 3, 3), (M.mpf(1) / 3 if M is mp else 1 / 3, 1),
                                                   (M.mpf(1) / 3 if M is mp else 1 / 3, M.mpf(1) / 3 if M is mp else 1 / 3)]),
            "Bayes-Laplace": BL, "Pareto": PA, "Jeffreys": JE}
MIXQ = {"mix 1/2 C(0,2)+1/2 C(0,1/2)": [(mp.mpf(1) / 2, mp.mpf(2)), (mp.mpf(1) / 2, mp.mpf(1) / 2)],
        "mix 1/3 C(0,3)+C(0,1)+C(0,1/3)": [(mp.mpf(1) / 3, mp.mpf(3)), (mp.mpf(1) / 3, mp.mpf(1)), (mp.mpf(1) / 3, mp.mpf(1) / 3)]}
def exact_mix(name, n):
    return sum(c * ((1 - gm) / (1 + gm))**n for c, gm in MIXQ[name])

mp.mp.dps = 45
G = mk(mp)
def Lj(g, j):
    """L^j in the share chart: the 2^j preimages of phi under theta -> 2^j theta (mod pi), each weighted 2^-j"""
    P = 2**j
    def h(phi):
        tot = 0
        for k in range(P):
            th = (phi + k * mp.pi) / P
            th = th - mp.pi * mp.floor((th + mp.pi / 2) / mp.pi)
            tot += g(th)
        return tot / P
    return h
def moment_mp(h, n, pieces=8):
    """m_n = integral over (-pi/2, pi/2) of cos(2 n phi) h(phi) (h even, so the sine part vanishes), split evenly"""
    pts = [-mp.pi / 2 + k * mp.pi / (pieces * max(1, n)) for k in range(pieces * max(1, n) + 1)]
    return mp.quad(lambda t: mp.cos(2 * n * t) * h(t), pts)
E1num = {}; worst = mp.mpf(0)
for name, g in G.items():
    for n in (2, 4, 6):
        a = moment_mp(Lj(g, 1), n); b = moment_mp(g, 2 * n)
        d = abs(a - b); worst = max(worst, d); E1num[(name, n)] = d
say(f"E1: m_n(L g) against m_2n(g), n = 2, 4, 6, five starts: worst |difference| {mp.nstr(worst, 3)}")
V["E1"] = idT and idB and worst < mp.mpf(10)**-30

# E2(a): the mixtures, exact by the Poisson formula
mp.mp.dps = 60; G = mk(mp)
E2a = True
for name in MIXQ:
    g = G[name]; rows = []
    for j in range(4):
        for n in (2, 4):
            num = moment_mp(Lj(g, j), n, pieces=4); ex = exact_mix(name, 2**j * n)
            d = abs(num - ex); E2a &= d < mp.mpf(10)**-25; rows.append(f"j={j} n={n} off {mp.nstr(d, 2)}")
    m2 = [exact_mix(name, 2**(j + 1)) for j in range(8)]
    num6 = moment_mp(g, 2**7, pieces=4)               # m_2(L^6 g) = m_128(g), by the identity, computed directly
    E2a &= abs(m2[6]) < mp.mpf(10)**-30 and abs(num6 - m2[6]) < mp.mpf(10)**-40
    say(f"E2(a) {name}: numeric against exact: " + "; ".join(rows))
    say(f"  m2(L^j g), j = 0..7, exact: " + ", ".join(mp.nstr(v, 3) for v in m2) + f"; m_128 computed directly {mp.nstr(num6, 3)}")
V["E2a"] = E2a

# E2(b): the rivals' m_{2^(j+1)} in double precision, m_n = 4 * integral_0^{pi/4} cos(2 n theta) g(theta) for even n
xg, wg = np.polynomial.legendre.leggauss(16)
def gnp(name, t):
    t = np.asarray(t, dtype=float)
    if name == "Bayes-Laplace": return 1 / (2 * (1 + np.tan(t))**2) / np.cos(t)**2
    if name == "Pareto": return 0.25 / np.cos(t)**2
    if name == "Jeffreys": return 1 / (2 * np.pi * np.sqrt(np.sin(t) * np.cos(t)) * (np.cos(t) + np.sin(t)))
    raise KeyError
def moment_np(name, n):
    """pieces of a quarter period of cos(2 n theta) on [0, pi/4]; phase at each piece's start is k pi/2, held exactly"""
    P = n; L = np.pi / (4 * n); k = np.arange(P)
    tot = 0.0
    u = (xg + 1) / 2                                 # nodes on [0, 1]
    for start in range(0, P, 200000):
        kk = k[start:start + 200000]
        th = L * (kk[:, None] + u[None, :])
        delta = 2 * n * L * u[None, :]               # 2 n delta, in [0, pi/2]
        ph = (kk % 4)[:, None]
        c = np.where(ph == 0, np.cos(delta), np.where(ph == 1, -np.sin(delta), np.where(ph == 2, -np.cos(delta), np.sin(delta))))
        vals = c * gnp(name, th) * (wg / 2)[None, :] * L
        if name == "Jeffreys" and start == 0:
            th0 = L * u**2; c0 = np.cos(2 * n * th0)
            vals[0] = c0 * gnp(name, th0) * (wg / 2) * L * 2 * u
        tot += vals.sum()
    return 4 * tot
A = {"Bayes-Laplace": 2.0, "Pareto": 2.0, "Jeffreys": 0.5}
E2b = True; E2c = True; KfallOK = True; m2_0 = {}
for name in ["mix 1/2 C(0,2)+1/2 C(0,1/2)", "mix 1/3 C(0,3)+C(0,1)+C(0,1/3)"]:
    m2_0[name] = float(exact_mix(name, 2))
for name in A:
    ms = []
    for j in range(0, 25):
        n = 2**(j + 1)
        if n > 2**22: break
        ms.append(moment_np(name, n))
        if abs(ms[-1]) < 1e-3 and j >= 13: break
    m2_0[name] = ms[0]
    js = np.arange(4, 13); ys = np.log2(np.abs(np.array(ms[4:13])))
    slope = np.polyfit(js, ys, 1)[0]
    ok = abs(-slope - A[name]) <= 0.35; E2b &= ok
    fell = next((j for j, v in enumerate(ms) if abs(v) < 1e-3), None)
    KfallOK &= fell is not None and fell <= 24
    say(f"E2(b) {name}: m2(L^j g) = m_(2^(j+1))(g), j = 0..{len(ms) - 1}: " + ", ".join(f"{v:.3g}" for v in ms)
        + f"; slope of log2|m| over j = 4..12: {slope:.3f} (predicted -{A[name]}) {ok}; below 1e-3 first at j = {fell}")
for name, v in m2_0.items():
    E2c &= abs(v) > 1e-3
say("E2(c): m2 at j = 0: " + ", ".join(f"{k} {v:.4g}" for k, v in m2_0.items()) + f": all above 1e-3 {E2c}")
V["E2b"] = E2b; V["E2c"] = E2c
KC2A = V["E1"] and V["E2a"] and KfallOK
say("")

# ================================================================ Part C'
say("Part C': the corner's tie named (half-open slots, a value on an edge goes up)")
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
COUNT = {"sqrt": 0, "calls": 0}
Lb = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say, COUNT=COUNT)
tree = ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read())
want = ("ligo", "kids", "lay", "ent", "instrument")
body = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in want)
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("TRANS_MATH", "TRANS_NP") for t in n.targets))]
exec(compile(ast.Module(body=body, type_ignores=[]), "bit.py", "exec"), Lb)

def reader(sv, m):
    sv = np.array(sv, dtype=np.float64); idx = np.zeros(len(sv), dtype=np.int64)
    for _ in range(m):
        lo = sv < 1.0
        with np.errstate(divide="ignore", invalid="ignore"):
            a = (2.0 * sv) / ((1.0 - sv) * (1.0 + sv)); b = 0.5 * (sv - 1.0 / sv)
        sv = np.where(lo, a, b); idx = (idx << 1) | (~lo).astype(np.int64)
    return idx
mp.mp.dps = 50
TWO_OVER_PI = 2 / mp.pi
def ref_index(vals, m):
    """the writer's slot at depth m, the tie at 1 named: s = 1.0 goes to slot 2^(m-1)"""
    K = 2**m; o = []
    for v in vals:
        v = float(v)
        o.append(K // 2 if v == 1.0 else int(mp.floor(K * TWO_OVER_PI * mp.atan(mp.mpf(v)))))
    return np.array(o, dtype=np.int64)

E64 = np.array([float(mp.tan(j * mp.pi / 128)) for j in range(1, 64)])
C5p = True
for label, get in [("LIGO", Lb["ligo"]), ("KiDS", Lb["kids"])]:
    sv = np.asarray(get(), dtype=np.float64); Nn = len(sv); srt = np.sort(sv)
    pos = np.clip(np.searchsorted(E64, sv), 0, 62)
    near = np.minimum(np.abs(sv - E64[pos]) / E64[pos], np.abs(sv - E64[np.maximum(pos - 1, 0)]) / E64[np.maximum(pos - 1, 0)])
    nb = int(((near < 1e-12) & (sv != 1.0)).sum()); ties = int((sv == 1.0).sum())
    say(f"{label}: N = {Nn}; exact ties at 1.0: {ties}; other slopes within 1e-12 of an edge: {nb}; reference at 50 digits ...")
    R6 = ref_index(sv, 6)
    COUNT["sqrt"] = COUNT["calls"] = 0
    Lb["instrument"](True); I6 = reader(sv, 6); Lb["instrument"](False); calls = dict(COUNT)
    for K in [2, 4, 8, 16, 32, 64]:
        m = int(math.log2(K)); idx = I6 >> (6 - m); ref = R6 >> (6 - m)
        mis = int((idx != ref).sum())
        edges, _ = Lb["lay"](K)
        cut = np.searchsorted(srt, np.asarray(edges), side="left")      # samples below each edge: an equal value goes up
        cb = np.diff(np.concatenate([[0], cut, [Nn]]))
        cr = np.bincount(idx, minlength=K)
        dc = int(np.abs(cr - cb).sum())
        dd = abs(Lb["ent"](cr / Nn) - Lb["ent"](cb / Nn))
        ok = mis == 0 and dc == 0 and dd <= 1e-12; C5p &= ok
        say(f"  K = {K:2d}: off the tie-named reference {mis}; counts off B5's (side left) {dc}; deficit {math.log2(K) - Lb['ent'](cr / Nn):.6f}, off {dd:.1e} {ok}")
    say(f"  reader: {calls['calls']} transcendental calls, {calls['sqrt']} square roots")
    C5p &= calls["calls"] == 0 and calls["sqrt"] == 0
V["C5'"] = C5p; KC2C = C5p
say("")

# ================================================================ C6'
say("C6': 1e5 fresh C(0, 1) draws on s > 0, read to m = 62 (seed 20261221)")
rng = np.random.default_rng(20261221)
z = np.abs(rng.standard_normal(100_000) / rng.standard_normal(100_000))
R62 = ref_index(z, 62); I62 = reader(z, 62)
share = [float(((I62 >> (62 - m)) != (R62 >> (62 - m))).mean()) for m in range(1, 63)]
cnt = [int(round(x * len(z))) for x in share]
first = next((m for m in range(1, 63) if cnt[m - 1] > 0), None)
rat = [share[m] / share[m - 1] for m in range(1, 62) if 1e-3 <= share[m - 1] <= 0.3 and 1e-3 <= share[m] <= 0.3]
gm = math.exp(sum(map(math.log, rat)) / len(rat)) if rat else float("nan")
f90 = next((m for m in range(1, 63) if share[m - 1] >= 0.9), None)
say("  wrong by depth: " + ", ".join(f"m={m}: {cnt[m - 1]}" for m in range(30, 63)))
say(f"  first wrong m = {first}; growth {['%.2f' % r for r in rat]}, geometric mean {gm:.2f}; share at 55 {share[54]:.3f}; "
    f"first >= 0.9 at m = {f90}; share at 62 {share[61]:.4f}")
V["C6' first 35-43"] = first is not None and 35 <= first <= 43
V["C6' growth 1.8-2.2"] = bool(rat) and 1.8 <= gm <= 2.2
V["C6' share55 0.15-0.40"] = 0.15 <= share[54] <= 0.40
V["C6' 0.9 at 57-60"] = f90 is not None and 57 <= f90 <= 60
V["C6' share62 >= 0.99"] = share[61] >= 0.99
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC2A: {'not killed' if KC2A else 'KILLED'}")
say(f"KC2C: {'not killed' if KC2C else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
