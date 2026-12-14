"""HPX run 4 (plans/hpx-plan.md, "Run 4's prediction", committed before this script; run 3 with the layout chosen whole by dynamic programming): an igloo whose rings carry
different numbers of bearings, 3072 cells, root-free from a vector. Kills KHG1, KHG3, KHG5, KHG6.

Run from the repository's root:  python3 runs/hpx/hpx3.py   (needs healpy, python-flint, sympy, astropy, scipy)
It takes run 2's data loading and simulated directions (the same seeds) from runs/hpx/hpx2.py, unchanged.
"""
import os, math, time
from fractions import Fraction
import numpy as np
import sympy as sp
import flint
from scipy.stats import chi2 as CHI2

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "hpx2.py")).read()
exec(src.split("# ================================================================ Part H")[0])   # helpers, data, S
out.clear(); V.clear(); T0 = time.time()
say("HPX run 4"); say("")
S4 = rng.standard_normal((4 * 10**6, 3))                 # the same 4*10^6 directions as run 2's Parts H3 and S

# ---------------------------------------------------------------- the layout, fixed once (a writer's rule, the angle once)
NF = 1536; N = 3072
OM = 4 * math.pi / N
import functools
def score(u, n):                                          # ring from u cells used to u + n: |ln(width / bearing width)|
    t0 = math.acos(1 - u / NF); t1 = math.acos(1 - (u + n) / NF)
    return abs(math.log((t1 - t0) / (2 * math.pi * math.sin((t0 + t1) / 2) / n)))
@functools.lru_cache(maxsize=None)
def best(u):                                              # (largest score, rings, counts) for the cells from u to NF
    if u == NF: return (0.0, 0, ())
    opts = []
    for m in range(8):
        n = 4 * 2**m
        if u + n > NF: break
        s_, r_, c_ = best(u + n)
        opts.append((max(score(u, n), s_), r_ + 1, (n,) + c_))
    return min(opts)
counts = list(best(0)[2])
say(f"  the layout chosen whole: largest ring score |ln(w/b)| = {best(0)[0]:.4f}")
CUM = [Fraction(sum(counts[:j + 1]), NF) for j in range(len(counts))]        # c_j after ring j
EDGES = [1 / (1 - c)**2 - 1 for c in CUM[:-1]]                                # rational q edges
MS = np.array([int(round(math.log2(n // 4))) for n in counts])
OFF = np.array([0] + list(np.cumsum(counts)[:-1]))
say(f"Layout: {len(counts)} rings a face, bearings {counts}")
say(f"  cumulative shares c_j = {[str(c) for c in CUM]}")
say(f"  edges q_j = {[str(e) for e in EDGES]}")
say("")

QE = np.array([float(e) for e in EDGES])
def gword(x, y, z):
    face = (z < 0).astype(np.int64)
    az = np.abs(z)
    with np.errstate(divide="ignore", invalid="ignore"):
        xi = x / az; eta = y / az
    qq = xi * xi + eta * eta
    ring = np.zeros(len(x), dtype=np.int64)
    for e in QE: ring += (qq >= e)
    m = MS[ring]
    Q0 = (xi > 0) & (eta >= 0); Q1 = (xi <= 0) & (eta > 0); Q2 = (xi < 0) & (eta <= 0)
    quad = np.where(Q0, 0, np.where(Q1, 1, np.where(Q2, 2, 3)))
    a = np.where(quad == 0, xi, np.where(quad == 1, eta, np.where(quad == 2, -xi, -eta)))
    b = np.where(quad == 0, eta, np.where(quad == 1, -xi, np.where(quad == 2, -eta, xi)))
    with np.errstate(divide="ignore", invalid="ignore"):
        rr = np.where(a > 0, b / a, 0.0)
    idx = np.zeros(len(x), dtype=np.int64)
    for i in range(int(MS.max())):
        act = i < m
        bit = rr >= 1.0
        idx = np.where(act, idx * 2 + bit, idx)
        more = act & (i < m - 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            nxt = np.where(bit, 0.5 * (rr - 1.0 / rr), 2.0 * rr / ((1.0 - rr) * (1.0 + rr)))
        rr = np.where(more, nxt, rr)
    return face * NF + OFF[ring] + quad * (2 ** m) + idx

CUMA = [flint.arb(c.numerator) / c.denominator for c in CUM[:-1]]
def gref_arb(X, Y, Z, near=None):
    n = (X * X + Y * Y + Z * Z).sqrt()
    c = 1 - abs(Z) / n
    ring = 0
    for e in CUMA:
        if c >= e: ring += 1
        elif c < e: break
        else: return None
    if near is not None and any(abs(float((c - e).mid())) < 1e-10 for e in CUMA): near[0] = True
    ang = flint.arb.atan2(Y, X)
    if ang < 0: ang = ang + 2 * PI
    elif not (ang >= 0): return None
    bv = counts[ring] * ang / (2 * PI)
    bi = fl(bv)
    if bi is None: return None
    if near is not None:
        f = float(bv.mid()); near[0] = near[0] or abs(f - round(f)) < 1e-10
    if not (Z < 0 or Z >= 0): return None
    face = 1 if Z < 0 else 0
    return face * NF + int(OFF[ring]) + bi % counts[ring]
def gref(x, y, z, near=None):
    return gref_arb(flint.arb(float(x)), flint.arb(float(y)), flint.arb(float(z)), near)

# ================================================================ G1
say("G1: equal area, exactly")
c = sp.symbols("c")
G1a = all(sp.simplify(1 - (1 + sp.Rational(e.numerator, e.denominator))**sp.Rational(-1, 2)
                      - sp.Rational(cj.numerator, cj.denominator)) == 0 for e, cj in zip(EDGES, CUM[:-1]))
say(f"  1 - (1 + q_j)^(-1/2) = c_j at every edge: {G1a}; every ring's share {[str(Fraction(n, NF)) for n in counts]} over its n_j bearings, 1/1536 a cell a face")
W4 = gword(S4[:, 0], S4[:, 1], S4[:, 2])
cnt = np.bincount(W4, minlength=N); e = len(W4) / N
c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, N - 1))
G1b = p > 0.001 and len(cnt) == N
say(f"  4*10^6 simulated: counts {cnt.min()} to {cnt.max()}, chi^2 = {c2:.1f} on {N - 1} df, p = {p:.4f}: {G1b}")
G1 = G1a and G1b
say(f"G1: {G1}")

say("G2: the word against its referee, 10^6 simulated")
Wg = gword(S[:, 0], S[:, 1], S[:, 2]); bad = und = 0
for i in range(len(S)):
    r = gref(*S[i])
    if r is None: und += 1
    elif r != Wg[i]: bad += 1
G2 = bad == 0
say(f"G2: off {bad} (+ {und} undecided): {G2}  [{time.time() - T0:.0f} s]")

say("G3: the bursts")
Wb = gword(GX[:, 0], GX[:, 1], GX[:, 2]); bad = und = 0; nearl = []
for i in range(len(GX)):
    nr = [False]; r = gref(*GX[i], near=nr)
    if nr[0]: nearl.append(rows[i][0]); continue
    if r is None: und += 1
    elif r != Wb[i]: bad += 1
G3 = bad == 0
say(f"G3: off {bad} (+ {und} undecided; set apart within 1e-10 of an edge: {len(nearl)} {nearl}): {G3}")

say("G4: calls")
COUNT["n"] = 0; counting(True); gword(GX[:, 0].copy(), GX[:, 1].copy(), GX[:, 2].copy()); counting(False)
cg = COUNT["n"] / len(GX)
COUNT["n"] = 0; counting(True); gword(S[:, 0].copy(), S[:, 1].copy(), S[:, 2].copy()); counting(False)
cs = COUNT["n"] / len(S)
G4 = cg == 0 and cs == 0
say(f"G4: calls a point from a vector, bursts {cg}, simulated {cs}: {G4}")
KHG1 = G1 and G2 and G4; KHG3 = G3

# ================================================================ G5
say("G5: float64 depth at the edges")
rngE = np.random.default_rng(20261215)
KS = list(range(20, 61)); NEDGE = 4000                 # as run 2
def to_arb3(p): return [flint.arb(float(c)) for c in p]
eps = 0.5 * math.sqrt(OM)
pts = []; found = 0; tries = 0
while found < NEDGE:
    tries += 1
    p0 = rngE.standard_normal(3); p0 /= np.linalg.norm(p0)
    d = rngE.standard_normal(3); d -= d.dot(p0) * p0; d /= np.linalg.norm(d)
    q0 = p0 + eps * d
    cp, cq = gref(*p0), gref(*q0)
    if cp is None or cq is None or cp == cq: continue
    P0, Q0 = to_arb3(p0), to_arb3(q0)
    lo, hi = flint.arb(0), flint.arb(1); ok = True
    for _ in range(80):
        mid = (lo + hi) / 2
        cm = gref_arb(*[P0[i] + mid * (Q0[i] - P0[i]) for i in range(3)])
        if cm is None: ok = False; break
        if cm == cp: lo = mid
        else: hi = mid
    if not ok: continue
    tm = (lo + hi) / 2
    E = [P0[i] + tm * (Q0[i] - P0[i]) for i in range(3)]
    nE = (E[0] * E[0] + E[1] * E[1] + E[2] * E[2]).sqrt(); E = [x / nE for x in E]
    D = [Q0[i] - P0[i] for i in range(3)]
    dE = D[0] * E[0] + D[1] * E[1] + D[2] * E[2]
    U = [D[i] - dE * E[i] for i in range(3)]
    nU = (U[0] * U[0] + U[1] * U[1] + U[2] * U[2]).sqrt(); U = [x / nU for x in U]
    for k in KS:
        dl = flint.arb(2) ** (-k)
        for s in (1, -1):
            pts.append((k, [float((E[i] + s * dl * U[i]).mid()) for i in range(3)]))
    found += 1
ks = np.array([k for k, _ in pts]); A = np.array([p_ for _, p_ in pts])
C = gword(A[:, 0], A[:, 1], A[:, 2])
mis = {k: 0 for k in KS}; und = 0
for i in range(len(A)):
    r = gref(*A[i])
    if r is None: und += 1
    elif r != C[i]: mis[ks[i]] += 1
badk = [k for k in KS if mis[k] > 0]
depth = (min(badk) - 1) if badk else 60
G5 = depth >= 47
say(f"  {NEDGE} edges ({tries} tries), {len(A)} points, {und} undecided; mismatches by k: "
    + ", ".join(f"{k}:{mis[k]}" for k in KS if mis[k]) + f"; depth {depth} bits  [{time.time() - T0:.0f} s]")
say(f"G5: depth at least 47: {G5}")

# ================================================================ G6
say("G6: the cells' shape")
U4 = S4 / np.linalg.norm(S4, axis=1)[:, None]
mm = np.zeros((N, 3))
for i in range(3): mm[:, i] = np.bincount(W4, weights=U4[:, i], minlength=N)
mm /= np.linalg.norm(mm, axis=1)[:, None]
ang = np.arccos(np.clip((U4 * mm[W4]).sum(axis=1), -1, 1))
mx = np.zeros(N); np.maximum.at(mx, W4, ang)
r = mx / math.sqrt(OM)
ringof = np.searchsorted(np.cumsum(counts), np.arange(N) % NF, side="right")
worst = int(np.argmax(r))
say(f"  reach / sqrt(Omega): median {np.median(r):.3f}, largest {r.max():.3f} (cell {worst}, ring {ringof[worst]} of {len(counts)})")
for j in range(len(counts)):
    sel = ringof == j
    say(f"    ring {j}: {counts[j]} bearings, reach median {np.median(r[sel]):.3f}, largest {r[sel].max():.3f}")
G6 = r.max() <= 1.0 and abs(float(np.median(r)) - 0.758) <= 0.1
say(f"G6: largest at most 1.0 and median within 0.1 of HEALPix's 0.758: {G6}")
say("")
for nm, v in (("G1", G1), ("G2", G2), ("G3", G3), ("G4", G4), ("G5", G5), ("G6", G6)): say(f"{nm}: {'held' if v else 'KILLED'}")
for nm, v in (("KHG1", KHG1), ("KHG3", KHG3), ("KHG5", G5), ("KHG6'", G6)): say(f"{nm}: {'not killed' if v else 'KILLED'}")
say(f"({time.time() - T0:.0f} s)")
open(os.path.join(HERE, "run4.txt"), "w").write("\n".join(out) + "\n")
