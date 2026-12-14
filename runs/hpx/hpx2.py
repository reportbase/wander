"""HPX run 2 (plans/hpx-plan.md; run 1 killed by KHPH, a fault in the bearing's bit count, fixed here): CBU run 7's plane word against HEALPix, head to head.
Predictions and kills KHPH, KHPD, KHPC, KHPF, KHPS committed before this script (PR 1146).

Run from the repository's root:  python3 runs/hpx/hpx.py   (needs healpy, python-flint, sympy, astropy, scipy)
Referees at 170 bits in python-flint's arb: the word's by 1 - cos theta and atan2 (the writer's, named, as in CBU run 7);
HEALPix's by Gorski et al.'s ring-scheme formulas from z = cos theta and phi = atan2. Each grid is judged against its own
referee only. The bursts from HEASARC's TAP service, frozen to names up to GRB261213999 as in CBU run 7.
"""
import os, math, hashlib, urllib.request, urllib.parse, io, time
import numpy as np
import sympy as sp
import flint
import healpy as hp
from scipy.stats import chi2 as CHI2

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
T0 = time.time()
say("HPX run 2"); say(f"healpy {hp.__version__}, numpy {np.__version__}"); say("")

RES = {48: dict(nside=2, KR=3, KA=8), 3072: dict(nside=16, KR=12, KA=128)}

# ---------------------------------------------------------------- calls, counted per element
NAMES = ["sqrt", "arctan", "arctan2", "cos", "sin", "tan", "arccos", "arcsin", "exp", "log", "hypot"]
COUNT = {"n": 0}
_saved = {}
def counting(on):
    if on:
        for nm in NAMES:
            f = getattr(np, nm); _saved[nm] = f
            def wrap(*a, _f=f, **k):
                r = _f(*a, **k); COUNT["n"] += int(np.size(r)); return r
            setattr(np, nm, wrap)
    else:
        for nm in NAMES: setattr(np, nm, _saved[nm])

# ---------------------------------------------------------------- the word (CBU run 7's, K_r and K_a general)
def qedges(K): return [sp.Rational(2 * K * j - j * j, (K - j)**2) for j in range(1, K)]
def word(x, y, z, KR, KA):
    """face, ring, bearing from a vector: divisions, comparisons and the bit cycle; no root, no call."""
    QE = [float(e) for e in qedges(KR)]
    m = int(round(math.log2(KA // 4)))
    face = (z < 0).astype(np.int64)
    az = np.abs(z)
    with np.errstate(divide="ignore", invalid="ignore"):
        xi = x / az; eta = y / az
    qq = xi * xi + eta * eta
    ring = np.zeros(len(x), dtype=np.int64)
    for e in QE: ring += (qq >= e)
    Q0 = (xi > 0) & (eta >= 0); Q1 = (xi <= 0) & (eta > 0); Q2 = (xi < 0) & (eta <= 0)
    quad = np.where(Q0, 0, np.where(Q1, 1, np.where(Q2, 2, 3)))
    a = np.where(quad == 0, xi, np.where(quad == 1, eta, np.where(quad == 2, -xi, -eta)))
    b = np.where(quad == 0, eta, np.where(quad == 1, -xi, np.where(quad == 2, -eta, xi)))
    with np.errstate(divide="ignore", invalid="ignore"):
        rr = np.where(a > 0, b / a, 0.0)
    idx = np.zeros(len(x), dtype=np.int64)
    for i in range(m):                                   # m bits within the quadrant, m - 1 doublings (run 1 read m + 1)
        bit = rr >= 1.0                                  # the tie up
        idx = idx * 2 + bit
        if i < m - 1:
            with np.errstate(divide="ignore", invalid="ignore"):
                rr = np.where(bit, 0.5 * (rr - 1.0 / rr), 2.0 * rr / ((1.0 - rr) * (1.0 + rr)))
    return (face * KR + ring) * KA + quad * (2 ** m) + idx

flint.ctx.prec = 170
PI = flint.arb.pi()
def fl(v):
    f = v.floor().unique_fmpz()
    return None if f is None else int(f)
def ref_word(x, y, z, KR, KA):
    X, Y, Z = flint.arb(float(x)), flint.arb(float(y)), flint.arb(float(z))
    n = (X * X + Y * Y + Z * Z).sqrt()
    ri = fl(KR * (1 - abs(Z) / n))
    ang = flint.arb.atan2(Y, X)
    if ang < 0: ang = ang + 2 * PI
    elif not (ang >= 0): return None
    bi = fl(KA * ang / (2 * PI))
    if ri is None or bi is None: return None
    ri = min(ri, KR - 1); bi %= KA
    face = 1 if float(z) < 0 else 0
    return (face * KR + ri) * KA + bi
TWO3 = flint.arb(2) / 3
def ref_hpx(x, y, z, nside):
    X, Y, Z = flint.arb(float(x)), flint.arb(float(y)), flint.arb(float(z))
    n = (X * X + Y * Y + Z * Z).sqrt()
    nz = Z / n; za = abs(nz)
    phi = flint.arb.atan2(Y, X)
    if phi < 0: phi = phi + 2 * PI
    elif not (phi >= 0): return None
    tt = phi / (PI / 2)
    npix = 12 * nside * nside; nl4 = 4 * nside; ncap = 2 * nside * (nside - 1)
    if za <= TWO3:
        t1 = nside * (flint.arb(0.5) + tt); t2 = nside * nz * flint.arb(0.75)
        jp = fl(t1 - t2); jm = fl(t1 + t2)
        if jp is None or jm is None: return None
        ir = nside + 1 + jp - jm; kshift = 1 - (ir & 1)
        ip = ((jp + jm - nside + kshift + 1 + 2 * nl4) >> 1) % nl4
        return ncap + (ir - 1) * nl4 + ip
    if not (za > TWO3): return None
    itt = fl(tt)
    if itt is None: return None
    tp = tt - itt
    tmp = nside * (3 * (1 - za)).sqrt()
    jp = fl(tp * tmp); jm = fl((1 - tp) * tmp)
    if jp is None or jm is None: return None
    ir = jp + jm + 1
    ip = fl(tt * ir)
    if ip is None: return None
    ip %= 4 * ir
    return 2 * ir * (ir - 1) + ip if float(z) > 0 else npix - 2 * ir * (ir + 1) + ip

# ---------------------------------------------------------------- HEALPix in numpy, to count its calls
INV_HALFPI = 0.6366197723675814
def fmodulo(v, m):
    r = np.where(v >= 0, np.where(v < m, v, np.fmod(v, m)), np.fmod(v, m) + m)
    return np.where(r == m, 0.0, r)
def loc2pix(nside, z, phi, sth, have):
    za = np.abs(z); tt = fmodulo(phi * INV_HALFPI, 4.0)
    npix = 12 * nside * nside; nl4 = 4 * nside; ncap = 2 * nside * (nside - 1)
    pix = np.zeros(len(z), dtype=np.int64)
    eq = za <= 2.0 / 3.0
    t1 = nside * (0.5 + tt[eq]); t2 = nside * z[eq] * 0.75
    jp = (t1 - t2).astype(np.int64); jm = (t1 + t2).astype(np.int64)
    ir = nside + 1 + jp - jm; ks = 1 - (ir & 1)
    ip = ((jp + jm - nside + ks + 1 + nl4 + nl4) >> 1) & (nl4 - 1)
    pix[eq] = ncap + (ir - 1) * nl4 + ip
    po = ~eq
    zp, zap, ttp = z[po], za[po], tt[po]
    tp = ttp - ttp.astype(np.int64)
    use = (zap >= 0.99) & have[po]
    tmp = np.empty(len(zp))
    if (~use).any(): tmp[~use] = nside * np.sqrt(3 * (1 - zap[~use]))
    if use.any(): tmp[use] = nside * sth[po][use] / np.sqrt((1.0 + zap[use]) / 3.0)
    jp = (tp * tmp).astype(np.int64); jm = ((1.0 - tp) * tmp).astype(np.int64)
    ir = jp + jm + 1; ip = (ttp * ir).astype(np.int64); ip = np.mod(ip, 4 * ir)
    pix[po] = np.where(zp > 0, 2 * ir * (ir - 1) + ip, npix - 2 * ir * (ir + 1) + ip)
    return pix
def vec2pix(nside, x, y, z):
    xl = 1.0 / np.sqrt(x * x + y * y + z * z)
    phi = np.arctan2(y, x); nz = z * xl
    near = np.abs(nz) > 0.99
    sth = np.zeros(len(x))
    if near.any(): sth[near] = np.sqrt(x[near] * x[near] + y[near] * y[near]) * xl[near]
    return loc2pix(nside, nz, phi, sth, near)
def ang2pix(nside, theta, phi):
    near = (theta < 0.01) | (theta > math.pi - 0.01)
    sth = np.zeros(len(theta))
    if near.any(): sth[near] = np.sin(theta[near])
    return loc2pix(nside, np.cos(theta), phi, sth, near)

# ---------------------------------------------------------------- data
say("Data")
from astropy.io.votable import parse_single_table
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable",
    "QUERY": "SELECT name, ra, dec, error_radius FROM fermigbrst"})
raw = urllib.request.urlopen(url, timeout=120).read()
t = parse_single_table(io.BytesIO(raw)).to_table()
rows = sorted((str(nm), float(ra), float(de)) for nm, ra, de in zip(t["name"], t["ra"], t["dec"]) if str(nm) <= "GRB261213999")
text = "".join(f"{nm},{ra!r},{de!r}\n" for nm, ra, de in rows)
sha = hashlib.sha256(text.encode()).hexdigest()
RUN7 = "e1212f14640e2724a0267637ca426fd91d0c2cb4ebc6d136a93827a4d93e7546"
say(f"  {len(rows)} bursts to GRB261213999; sha256 {sha} ({'the same as CBU run 7' if sha == RUN7 else 'CHANGED from CBU run 7'})")
RAd = np.array([r_[1] for r_ in rows]); DEd = np.array([r_[2] for r_ in rows])
RA = np.radians(RAd); DE = np.radians(DEd)
TH = np.radians(90.0 - DEd); PH = RA
GX = np.stack([np.cos(DE) * np.cos(RA), np.cos(DE) * np.sin(RA), np.sin(DE)], axis=1)
rng = np.random.default_rng(20261214)
S = rng.standard_normal((10**6, 3))
say("")

# ================================================================ Part H
say("Part H: the referees and the code")
H1 = True
for N, P in RES.items():
    ns = P["nside"]
    for lab, A in (("sim", S), ("bursts", GX)):
        mine = vec2pix(ns, A[:, 0].copy(), A[:, 1].copy(), A[:, 2].copy())
        theirs = hp.vec2pix(ns, A[:, 0], A[:, 1], A[:, 2])
        d1 = int((mine != theirs).sum())
        if lab == "sim":
            th, ph = hp.vec2ang(A / np.linalg.norm(A, axis=1)[:, None])
        else:
            th, ph = TH, PH
        d2 = int((ang2pix(ns, th, ph) != hp.ang2pix(ns, th, ph)).sum())
        H1 &= d1 == 0 and d2 == 0
        say(f"  H1 {N} cells, {lab}: vec2pix off healpy {d1}, ang2pix off healpy {d2}")
say(f"H1: the counting reproduction of HEALPix agrees with healpy everywhere: {H1}")

def check_ref(A, N, P, label):
    W = word(A[:, 0], A[:, 1], A[:, 2], P["KR"], P["KA"])
    Hh = hp.vec2pix(P["nside"], A[:, 0], A[:, 1], A[:, 2])
    bw = bh = uw = uh = 0
    for i in range(len(A)):
        rw = ref_word(*A[i], P["KR"], P["KA"]); rh = ref_hpx(*A[i], P["nside"])
        if rw is None: uw += 1
        elif rw != W[i]: bw += 1
        if rh is None: uh += 1
        elif rh != Hh[i]: bh += 1
    return W, Hh, bw, uw, bh, uh
H2 = True; SIMW = {}
NREF = 10**6
for N, P in RES.items():
    W, Hh, bw, uw, bh, uh = check_ref(S[:NREF], N, P, "sim")
    H2 &= bw == 0 and bh == 0
    say(f"  H2 {N} cells, 10^6 simulated: the word off its referee {bw} (+ {uw} undecided), HEALPix off its referee "
        f"{bh} (+ {uh} undecided)  [{time.time() - T0:.0f} s]")
say(f"H2: each grid's float64 cell agrees with its referee: {H2}")

E1 = True
for K in (3, 12):
    for j, qj in enumerate(qedges(K), start=1):
        if sp.simplify(1 - (1 + qj)**sp.Rational(-1, 2) - sp.Rational(j, K)) != 0: E1 = False
say(f"  H3a: 1 - (1 + q_j)^(-1/2) = j/K_r exactly at the rational edges, K_r = 3 and 12: {E1}")
S4 = rng.standard_normal((4 * 10**6, 3))
H3 = E1; CELLS = {}
for N, P in RES.items():
    W = word(S4[:, 0], S4[:, 1], S4[:, 2], P["KR"], P["KA"])
    Hh = hp.vec2pix(P["nside"], S4[:, 0], S4[:, 1], S4[:, 2])
    CELLS[N] = (W, Hh)
    for lab, C in (("word", W), ("HEALPix", Hh)):
        cnt = np.bincount(C, minlength=N); e = len(C) / N
        c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, N - 1))
        H3 &= p > 0.001 and len(cnt) == N
        say(f"  H3b {N} cells, {lab}: 4*10^6 simulated, counts {cnt.min()} to {cnt.max()}, chi^2 = {c2:.1f} on {N - 1} df, p = {p:.4f}")
say(f"H3: both grids equal-area: {H3}")
KHPH = H1 and H2 and H3
V.update(H1=H1, H2=H2, H3=H3)
say("")

# ================================================================ Part D
say("Part D: the bursts")
D1 = True; D2 = True
for N, P in RES.items():
    W, Hh, bw, uw, bh, uh = check_ref(GX, N, P, "bursts")
    D1 &= bw == 0 and bh == 0
    say(f"  D1 {N} cells: the word off its referee {bw} (+ {uw} undecided), HEALPix off its referee {bh} (+ {uh} undecided)")
    if N == 48:
        for lab, C in (("word", W), ("HEALPix", Hh)):
            cnt = np.bincount(C, minlength=N); e = len(C) / N
            c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, N - 1))
            D2 &= p > 0.01
            say(f"  D2 {lab}: 48 cells, counts {cnt.min()} to {cnt.max()} (expected {e:.1f}), chi^2 = {c2:.1f} on 47 df, p = {p:.4f}")
say(f"D1: every burst's cell agrees with its referee in both grids: {D1}")
say(f"D2 (reported, not a kill): both grids' 48 counts even at p > 0.01: {D2}")
KHPD = D1
V.update(D1=D1)
say("")

# ================================================================ Part C
say("Part C: calls per point")
C1 = True; C2 = True; CALLS = {}
for N, P in RES.items():
    for lab, A in (("bursts", GX), ("sim", S)):
        x, y, z = A[:, 0].copy(), A[:, 1].copy(), A[:, 2].copy()
        COUNT["n"] = 0; counting(True); word(x, y, z, P["KR"], P["KA"]); counting(False); cw = COUNT["n"] / len(A)
        COUNT["n"] = 0; counting(True); vec2pix(P["nside"], x, y, z); counting(False); ch = COUNT["n"] / len(A)
        C1 &= cw == 0 and 2.30 <= ch <= 2.40
        say(f"  C1 {N} cells, {lab}, from a vector: the word {cw:.4f} calls a point, HEALPix vec2pix {ch:.4f}")
        if lab == "bursts":
            th, ph = TH, PH
        else:
            th, ph = hp.vec2ang(A / np.linalg.norm(A, axis=1)[:, None])
        COUNT["n"] = 0; counting(True); ang2pix(P["nside"], th, ph); counting(False); ca = COUNT["n"] / len(A)
        COUNT["n"] = 0; counting(True)
        cd, sd = np.cos(np.pi / 2 - th), np.sin(np.pi / 2 - th); cr, sr = np.cos(ph), np.sin(ph)
        counting(False); cv = COUNT["n"] / len(A)
        C2 &= 1.30 <= ca <= 1.40 and cv == 4
        say(f"  C2 {N} cells, {lab}, from angles: HEALPix ang2pix {ca:.4f} calls a point; the word's turn to a vector {cv:.4f}, then 0")
say(f"C1: from a vector the word 0, HEALPix 2.30 to 2.40: {C1}")
say(f"C2: from angles HEALPix 1.30 to 1.40, the word 4: {C2}")
KHPC = C1 and C2
V.update(C1=C1, C2=C2)
say("")

# ================================================================ Part F
say("Part F: float64 depth at the edges")
KS = list(range(20, 61))
NEDGE = 4000
rngE = np.random.default_rng(20261215)
def to_arb3(p): return [flint.arb(float(c)) for c in p]
def edge_points(N, P, which):
    ref = (lambda p: ref_word(*p, P["KR"], P["KA"])) if which == "word" else (lambda p: ref_hpx(*p, P["nside"]))
    eps = 0.5 * math.sqrt(4 * math.pi / N)
    pts = []; found = 0; tries = 0
    while found < NEDGE:
        tries += 1
        p = rngE.standard_normal(3); p /= np.linalg.norm(p)
        d = rngE.standard_normal(3); d -= d.dot(p) * p; d /= np.linalg.norm(d)
        q = p + eps * d
        cp, cq = ref(p), ref(q)
        if cp is None or cq is None or cp == cq: continue
        P0, Q0 = to_arb3(p), to_arb3(q)
        lo, hi = flint.arb(0), flint.arb(1); clo = cp; ok = True
        for _ in range(80):
            mid = (lo + hi) / 2
            pm = [P0[i] + mid * (Q0[i] - P0[i]) for i in range(3)]
            # the referee on the arb point itself, not rounded
            cm = ref_point(pm, P, which)
            if cm is None: ok = False; break
            if cm == clo: lo = mid
            else: hi = mid
        if not ok: continue
        tm = (lo + hi) / 2
        E = [P0[i] + tm * (Q0[i] - P0[i]) for i in range(3)]
        nE = (E[0] * E[0] + E[1] * E[1] + E[2] * E[2]).sqrt(); E = [c / nE for c in E]
        D = [Q0[i] - P0[i] for i in range(3)]
        dE = D[0] * E[0] + D[1] * E[1] + D[2] * E[2]
        U = [D[i] - dE * E[i] for i in range(3)]
        nU = (U[0] * U[0] + U[1] * U[1] + U[2] * U[2]).sqrt(); U = [c / nU for c in U]
        for k in KS:
            dl = flint.arb(2) ** (-k)
            for s in (1, -1):
                pts.append((k, [float((E[i] + s * dl * U[i]).mid()) for i in range(3)]))
        found += 1
    return pts, tries
def ref_point(pm, P, which):
    """the referee on an arb point (not rounded): the same formulas, the inputs as balls."""
    X, Y, Z = pm
    if which == "word":
        n = (X * X + Y * Y + Z * Z).sqrt()
        ri = fl(P["KR"] * (1 - abs(Z) / n))
        ang = flint.arb.atan2(Y, X)
        if ang < 0: ang = ang + 2 * PI
        elif not (ang >= 0): return None
        bi = fl(P["KA"] * ang / (2 * PI))
        if ri is None or bi is None: return None
        if not (Z < 0 or Z >= 0): return None
        return ((1 if Z < 0 else 0) * P["KR"] + min(ri, P["KR"] - 1)) * P["KA"] + bi % P["KA"]
    if not (Z < 0 or Z > 0): return None
    return ref_hpx_arb(X, Y, Z, P["nside"])
def ref_hpx_arb(X, Y, Z, nside):
    n = (X * X + Y * Y + Z * Z).sqrt()
    nz = Z / n; za = abs(nz)
    phi = flint.arb.atan2(Y, X)
    if phi < 0: phi = phi + 2 * PI
    elif not (phi >= 0): return None
    tt = phi / (PI / 2)
    npix = 12 * nside * nside; nl4 = 4 * nside; ncap = 2 * nside * (nside - 1)
    if za <= TWO3:
        t1 = nside * (flint.arb(0.5) + tt); t2 = nside * nz * flint.arb(0.75)
        jp = fl(t1 - t2); jm = fl(t1 + t2)
        if jp is None or jm is None: return None
        ir = nside + 1 + jp - jm; kshift = 1 - (ir & 1)
        ip = ((jp + jm - nside + kshift + 1 + 2 * nl4) >> 1) % nl4
        return ncap + (ir - 1) * nl4 + ip
    if not (za > TWO3): return None
    itt = fl(tt)
    if itt is None: return None
    tp = tt - itt
    tmp = nside * (3 * (1 - za)).sqrt()
    jp = fl(tp * tmp); jm = fl((1 - tp) * tmp)
    if jp is None or jm is None: return None
    ir = jp + jm + 1
    ip = fl(tt * ir)
    if ip is None: return None
    ip %= 4 * ir
    return 2 * ir * (ir - 1) + ip if Z > 0 else npix - 2 * ir * (ir + 1) + ip
DEPTH = {}
for N, P in RES.items():
    for which in ("word", "HEALPix"):
        pts, tries = edge_points(N, P, "word" if which == "word" else "hpx")
        ks = np.array([k for k, _ in pts]); A = np.array([p for _, p in pts])
        if which == "word": C = word(A[:, 0], A[:, 1], A[:, 2], P["KR"], P["KA"])
        else: C = hp.vec2pix(P["nside"], A[:, 0], A[:, 1], A[:, 2])
        mis = {k: 0 for k in KS}; und = 0
        for i in range(len(A)):
            r = ref_word(*A[i], P["KR"], P["KA"]) if which == "word" else ref_hpx(*A[i], P["nside"])
            if r is None: und += 1
            elif r != C[i]: mis[ks[i]] += 1
        bad = [k for k in KS if mis[k] > 0]
        depth = (min(bad) - 1) if bad else 60
        DEPTH[(N, which)] = depth
        say(f"  F {N} cells, {which}: {NEDGE} edges ({tries} tries), {len(A)} points, {und} undecided; mismatches by k "
            f"(offset 2^-k): " + ", ".join(f"{k}:{mis[k]}" for k in KS if mis[k]) + f"; depth {depth} bits"
            + (" (no mismatch to k = 60)" if not bad else "") + f"  [{time.time() - T0:.0f} s]")
F1 = all(d >= 46 for d in DEPTH.values())
F2 = abs(DEPTH[(48, "word")] - DEPTH[(48, "HEALPix")]) <= 3
F3 = DEPTH[(48, "word")] - DEPTH[(3072, "word")] <= 6 and abs(DEPTH[(3072, "word")] - DEPTH[(3072, "HEALPix")]) <= 6
say(f"F1: every depth at least 46 bits: {F1}")
say(f"F2: at 48 cells the word within 3 bits of HEALPix: {F2}")
say(f"F3: at 3072 cells the word loses at most 6 bits to its 48-cell depth and is within 6 of HEALPix: {F3}")
KHPF = F1 and F2 and F3
V.update(F1=F1, F2=F2, F3=F3)
say("")

# ================================================================ Part S
say("Part S: the cells' shape")
U4 = S4 / np.linalg.norm(S4, axis=1)[:, None]
R = {}
for N, (W, Hh) in CELLS.items():
    for lab, C in (("word", W), ("HEALPix", Hh)):
        m = np.zeros((N, 3))
        for i in range(3): m[:, i] = np.bincount(C, weights=U4[:, i], minlength=N)
        m /= np.linalg.norm(m, axis=1)[:, None]
        ang = np.arccos(np.clip((U4 * m[C]).sum(axis=1), -1, 1))
        mx = np.zeros(N); np.maximum.at(mx, C, ang)
        r = mx / math.sqrt(4 * math.pi / N)
        R[(N, lab)] = float(r.max())
        say(f"  S {N} cells, {lab}: reach / sqrt(Omega) median {np.median(r):.3f}, largest {r.max():.3f}")
S1 = R[(48, "HEALPix")] <= 1.0 and R[(3072, "HEALPix")] <= 1.0
S2 = R[(48, "word")] <= 1.3 and R[(3072, "word")] >= 3
say(f"S1: HEALPix's largest at most 1.0 at both: {S1}")
say(f"S2: the word's largest at most 1.3 at 48 cells and at least 3 at 3072: {S2}")
KHPS = S1 and S2
V.update(S1=S1, S2=S2)
say("")

for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
for nm, v in (("KHPH", KHPH), ("KHPD", KHPD), ("KHPC", KHPC), ("KHPF", KHPF), ("KHPS", KHPS)):
    say(f"{nm}: {'not killed' if v else 'KILLED'}")
say(f"({time.time() - T0:.0f} s)")
open(os.path.join(HERE, "run2.txt"), "w").write("\n".join(out) + "\n")
