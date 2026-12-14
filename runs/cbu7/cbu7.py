"""CBU run 7 (plans/cbu7-plan.md): a word on the plane, equal-area with no root.
Predictions and kills KC7E, KC7N, KC7D committed before this script (PR 1139).

Run from the repository's root:  python3 runs/cbu7/cbu7.py   (needs python-flint, astropy, scipy)
Part E: SymPy for E1-E2; E3 a simulation (seed 20261216), the reference cell at 170 bits in python-flint's arb (ring by
1 - cos theta, bearing by atan2: the writer's referee, named). Part N: mpmath at 50 digits, cells' solid angles by Van
Oosterom and Strackee's formula on the gnomonic rectangles (edges tan(k pi / 2^(m+1)), the writer's referee). Part D: the
Fermi GBM Burst Catalog from HEASARC's TAP service, frozen to triggers named up to GRB261213999; RA and Dec turned to a
unit vector once (the writer's angles, counted); the word after it with no call or root.
"""
import os, math, hashlib, urllib.request, urllib.parse, io
import numpy as np
import sympy as sp
import mpmath as mp
import flint
from scipy.stats import chi2 as CHI2

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CBU run 7"); say("")

KR, KA = 4, 8                                  # rings, bearings per face: 64 cells over the sphere
def qedges(K): return [sp.Rational(2 * K * j - j * j, (K - j)**2) for j in range(1, K)]

# ================================================================ Part E
say("Part E: the word, exactly")
E1 = True
for K in range(2, 17):
    for j, qj in enumerate(qedges(K), start=1):
        if sp.simplify(1 - (1 + qj)**sp.Rational(-1, 2) - sp.Rational(j, K)) != 0: E1 = False
say(f"E1: 1 - (1 + q_j)^(-1/2) = j/K_r exactly at the rational edges q_j = (2Kj - j^2)/(K - j)^2, K_r = 2..16: {E1}")
q, r = sp.symbols("q r", nonnegative=True)
radial = sp.Rational(1, 2) * (1 + q)**sp.Rational(-3, 2)          # the 2D Cauchy's radial share per unit q
bearing = 2 / (sp.pi * (1 + r**2))                                # the bearing's share per unit ratio, in a quadrant
E2 = True; notes = []
for ka in (8, 16):
    m = int(math.log2(ka // 4)); edges_r = [sp.Integer(0)] + [sp.tan(sp.pi * i / 2**(m + 1)) for i in range(1, 2**m)] + [sp.oo]
    qe = [sp.Integer(0)] + qedges(KR) + [sp.oo]
    for j in range(KR):
        Mr = sp.integrate(radial, (q, qe[j], qe[j + 1]))
        for k in range(2**m):
            Mb = sp.integrate(bearing, (r, edges_r[k], edges_r[k + 1]))
            cell = sp.nsimplify(sp.simplify(Mr * Mb / 4))              # per face: the quadrant is a quarter
            ok = sp.simplify(Mr * Mb / 4 - sp.Rational(1, KR * ka)) == 0
            if not ok:
                val = mp.mpf(sp.N(Mr * Mb / 4 - sp.Rational(1, KR * ka), 60))
                notes.append((ka, j, k, mp.nstr(val, 3))); ok = abs(val) < mp.mpf(10)**-45
            E2 &= ok
say(f"E2: each (ring, bearing) cell's 2D Cauchy mass per face = 1/(K_r K_a), K_r = 4, K_a = 8 and 16: {E2}"
    + (f" (cells SymPy left unsimplified, checked at 60 digits: {notes})" if notes else ""))

QE = np.array([float(x) for x in qedges(KR)])    # 7/9, 3, 15: rational, floats exact enough to compare
def word(x, y, z):
    """face, ring, bearing from a vector; comparisons and the bit cycle only."""
    face = (z < 0).astype(np.int64)
    az = np.abs(z)
    with np.errstate(divide="ignore", invalid="ignore"):
        xi = x / az; eta = y / az
    qq = xi * xi + eta * eta
    ring = (qq >= QE[0]).astype(np.int64) + (qq >= QE[1]) + (qq >= QE[2])
    Q0 = (xi > 0) & (eta >= 0); Q1 = (xi <= 0) & (eta > 0); Q2 = (xi < 0) & (eta <= 0)
    quad = np.where(Q0, 0, np.where(Q1, 1, np.where(Q2, 2, 3)))
    a = np.where(quad == 0, xi, np.where(quad == 1, eta, np.where(quad == 2, -xi, -eta)))
    b = np.where(quad == 0, eta, np.where(quad == 1, -xi, np.where(quad == 2, -eta, xi)))
    with np.errstate(divide="ignore", invalid="ignore"):
        rr = np.where(a > 0, b / a, 0.0)
    half = (rr >= 1.0).astype(np.int64)              # one bit of the bearing within the quadrant (K_a = 8), the tie up
    return (face * KR + ring) * KA + quad * 2 + half, xi, eta
flint.ctx.prec = 170
PI = flint.arb.pi()
def ref_cell(x, y, z):
    X, Y, Z = flint.arb(float(x)), flint.arb(float(y)), flint.arb(float(z))
    n = (X * X + Y * Y + Z * Z).sqrt()
    c = abs(Z) / n
    ringv = KR * (1 - c)
    ang = flint.arb.atan2(Y, X)
    if ang < 0: ang = ang + 2 * PI
    bv = KA * ang / (2 * PI)
    face = 1 if float(z) < 0 else 0
    rf, bf = float(ringv.mid()), float(bv.mid())
    ri, bi = int(math.floor(rf)), int(math.floor(bf)) % KA
    edge = min(abs(rf - round(rf)), abs(bf - round(bf))) < 1e-10
    return (face * KR + ri) * KA + bi, edge
def compare(X, label):
    W, xi, eta = word(X[:, 0], X[:, 1], X[:, 2])
    bad = 0; edges = 0
    for i in range(len(X)):
        rc, e = ref_cell(*X[i])
        if e: edges += 1; continue
        if rc != W[i]: bad += 1
    return W, xi, eta, bad, edges
rng = np.random.default_rng(20261216)
S = rng.standard_normal((10**6, 3))
W, _, _, bad, edges = compare(S, "sim")
cnt = np.bincount(W, minlength=64); e = len(S) / 64
c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, 63))
E3 = bad == 0 and p > 0.001
say(f"E3 (a simulation, a check of the code): 10^6 uniform directions, words off the reference {bad} (+ {edges} within 1e-10 of an edge); "
    f"64 cells chi^2 = {c2:.1f} on 63 df, p = {p:.3f}: {E3}")
V["E1"] = E1; V["E2"] = E2; V["E3"] = E3
KC7E = E1 and E2 and E3
say("")

# ================================================================ Part N
say("Part N: the naive word's lean (two bytes of |xi| and |eta|), 50 digits")
mp.mp.dps = 50
def vec(a, c):                                   # the gnomonic point (a, c, 1) as a direction; infinities to the horizon
    if a == mp.inf and c == mp.inf: return None
    if a == mp.inf: return mp.matrix([1, 0, 0])
    if c == mp.inf: return mp.matrix([0, 1, 0])
    return mp.matrix([a, c, 1])
def tri(A, B, C):
    na, nb, nc = mp.norm(A), mp.norm(B), mp.norm(C)
    cr = mp.matrix([B[1] * C[2] - B[2] * C[1], B[2] * C[0] - B[0] * C[2], B[0] * C[1] - B[1] * C[0]])
    num = abs(A[0] * cr[0] + A[1] * cr[1] + A[2] * cr[2])
    dot = lambda U, W_: U[0] * W_[0] + U[1] * W_[1] + U[2] * W_[2]
    den = na * nb * nc + dot(A, B) * nc + dot(A, C) * nb + dot(B, C) * na
    return 2 * mp.atan2(num, den)
def cellmass(a0, a1, c0, c1):
    pts = []
    for P in [(a0, c0), (a1, c0), (a1, c1), (a0, c1)]:
        v = vec(*P)
        if v is None: continue
        if pts and mp.norm(pts[-1] - v) == 0: continue
        pts.append(v)
    om = sum(tri(pts[0], pts[i], pts[i + 1]) for i in range(1, len(pts) - 1))
    return om / (mp.pi / 2)                      # share of the quadrant
def H2(P):
    return -sum(p * mp.log(p, 2) for row in P for p in row if p > 0)
MI = {}; N2fair = True
for m in range(1, 5):
    n = 2**m
    E = [mp.mpf(0)] + [mp.mpf(1) if 2 * k == n else mp.tan(k * mp.pi / (2 * n)) for k in range(1, n)] + [mp.inf]
    P = [[cellmass(E[i], E[i + 1], E[j], E[j + 1]) for j in range(n)] for i in range(n)]
    tot = sum(sum(row) for row in P)
    rows = [sum(row) for row in P]
    fair = max(abs(x - mp.mpf(1) / n) for x in rows) < mp.mpf(10)**-40
    N2fair &= fair
    MI[m] = 2 * m - H2(P)
    say(f"  m = {m}: total {mp.nstr(tot, 45)}; marginal cells each 1/{n} to 1e-40: {fair}; mutual information {mp.nstr(MI[m], 10)} bits"
        + (f"; cells {[mp.nstr(x, 8) for row in P for x in row]}" if m == 1 else ""))
closed = mp.mpf(2) / 3 * mp.log(mp.mpf(4) / 3, 2) + mp.mpf(1) / 3 * mp.log(mp.mpf(2) / 3, 2)
N1 = abs(MI[1] - closed) < mp.mpf(10)**-40
say(f"N1: m = 1 mutual information against (2/3) log2(4/3) + (1/3) log2(2/3) = {mp.nstr(closed, 12)}: off {mp.nstr(abs(MI[1] - closed), 2)}: {N1}")
N2 = all(MI[m + 1] > MI[m] for m in range(1, 4)) and MI[4] < 0.5 and N2fair
say(f"N2: mutual information rising with m and below 0.5 at m = 4, marginals fair: {N2}")
V["N1"] = N1; V["N2"] = N2
KC7N = N1
say("")

# ================================================================ Part D
say("Part D: the Fermi GBM bursts")
from astropy.io.votable import parse_single_table
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable",
    "QUERY": "SELECT name, ra, dec, error_radius FROM fermigbrst"})
raw = urllib.request.urlopen(url, timeout=120).read()
t = parse_single_table(io.BytesIO(raw)).to_table()
rows = sorted((str(nm), float(ra), float(de)) for nm, ra, de in zip(t["name"], t["ra"], t["dec"]) if str(nm) <= "GRB261213999")
text = "".join(f"{nm},{ra!r},{de!r}\n" for nm, ra, de in rows)
SCR = os.environ.get("CBU7_SCRATCH", "/tmp/cbu7"); os.makedirs(SCR, exist_ok=True)
open(os.path.join(SCR, "gbm-frozen.csv"), "w").write(text)
say(f"  fetched {len(t)} rows; frozen to names <= GRB261213999: {len(rows)} bursts; sha256 of the sorted (name, ra, dec) list "
    f"{hashlib.sha256(text.encode()).hexdigest()}")
RA = np.radians([r_[1] for r_ in rows]); DE = np.radians([r_[2] for r_ in rows])
CALLS = {"writer": 0}
X = np.stack([np.cos(DE) * np.cos(RA), np.cos(DE) * np.sin(RA), np.sin(DE)], axis=1); CALLS["writer"] = 4 * len(rows)
saved = {}
NAMES = ["sqrt", "arctan", "arctan2", "cos", "sin", "tan", "arccos", "arcsin", "exp", "log", "hypot"]
COUNT = {"calls": 0}
for nm in NAMES:
    f = getattr(np, nm); saved[nm] = f
    def wrap(*a, _f=f, **k): COUNT["calls"] += 1; return _f(*a, **k)
    setattr(np, nm, wrap)
Wd, xi, eta = word(X[:, 0], X[:, 1], X[:, 2])[0:3]
for nm in NAMES: setattr(np, nm, saved[nm])
calls = COUNT["calls"]
bad = 0; edges = 0
for i in range(len(X)):
    rc, e_ = ref_cell(*X[i])
    if e_: edges += 1; continue
    if rc != Wd[i]: bad += 1
D1 = bad == 0 and calls == 0
say(f"D1: words off the 50-digit reference {bad} (+ {edges} within 1e-10 of an edge, reported); the writer's turn to vectors "
    f"{CALLS['writer']} calls (4 a burst); the word after it {calls} calls or roots: {D1}")
N = len(X); cnt = np.bincount(Wd, minlength=64); e = N / 64
c2 = float(((cnt - e)**2 / e).sum()); p2 = float(CHI2.sf(c2, 63))
D2 = p2 > 0.01
say(f"D2: 64 cells, counts {cnt.min()} to {cnt.max()} (expected {e:.1f}); chi^2 = {c2:.1f} on 63 df, p = {p2:.4f}: {D2}")
D3 = True
for fc, nm in ((0, "north"), (1, "south")):
    sel = (Wd // (KR * KA)) == fc
    share = float(((np.abs(xi[sel]) < 1) & (np.abs(eta[sel]) < 1)).mean())
    ok = abs(share - 1 / 3) <= 0.03; D3 &= ok
    say(f"D3 {nm}: {int(sel.sum())} bursts; the near square's share {share:.4f} (1/3 +- 0.03): {ok}")
fr = Wd // KA; c8 = np.bincount(fr, minlength=8); e8 = N / 8
c2r = float(((c8 - e8)**2 / e8).sum()); p4 = float(CHI2.sf(c2r, 7)); D4 = p4 > 0.01
say(f"D4: the 8 (face, ring) counts {c8.tolist()} (expected {e8:.1f}); chi^2 = {c2r:.1f} on 7 df, p = {p4:.4f}: {D4}")
V["D1"] = D1; V["D2"] = D2; V["D3"] = D3; V["D4"] = D4
KC7D = D1
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC7E: {'not killed' if KC7E else 'KILLED'}")
say(f"KC7N: {'not killed' if KC7N else 'KILLED'}")
say(f"KC7D: {'not killed' if KC7D else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
