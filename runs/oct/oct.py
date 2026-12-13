"""OCT run 1 (plans/oct-plan.md): the chord in three dimensions. Predictions O1-O6, kills KOA and KOB, committed before
this script.

Run from the repository's root:  python3 runs/oct/oct.py
Part A is exact mathematics (sympy, mpmath, scipy's Sobol points, float64 Gauss-Legendre). Part B fetches the Fermi GBM
burst catalogue (HEASARC TAP, table fermigbrst) into OCT_CACHE (outside the repo) and records its sha256.
BIT run 1's lay of the Cauchy edges with no pi is taken from runs/bit/bit.py by name.
"""
import ast, os, math, hashlib, urllib.request
import numpy as np, mpmath as mp, sympy as sp
from scipy.stats import qmc

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
mp.mp.dps = 30
verdict = {}
def mark(code, ok):
    verdict[code] = verdict.get(code, True) and ok
    return "holds" if ok else "KILLED"

# ================================================================ A1 the parity
say("OCT run 1: the chord in three dimensions (plans/oct-plan.md)")
say("")
say("A1, the simplex weight: radial projection of sum h_i = 1 onto the unit sphere")
ok1 = True
for d in range(2, 7):
    hs = sp.symbols(f"h1:{d}")
    x = list(hs) + [1 - sum(hs)]
    cols = [sp.Matrix(x)] + [sp.Matrix([sp.diff(xi, hk) for xi in x]) for hk in hs]
    det = sp.simplify(sp.Matrix.hstack(*cols).det())
    # solid-angle element of a parametrized hypersurface seen from the origin: |det(x, dx/dh)| / |x|^d
    ok = abs(det) == 1
    ok1 &= ok
    say(f"  d = {d}: det(x, dx/dh) = {det}, so dOmega = dh / (sum h^2)^({d}/2): "
        f"{'rational, root-free' if d % 2 == 0 else 'a square root'}")
EXACT_TOT = {2: mp.pi / 2, 3: mp.pi / 2, 4: mp.pi ** 2 / 8, 5: mp.pi ** 2 / 12, 6: mp.pi ** 3 / 64}
for d in (2, 3):
    if d == 2:
        v = mp.quad(lambda h: 1 / (h * h + (1 - h) ** 2), [0, 0.5, 1])
    else:
        v = mp.quad(lambda h: mp.quad(lambda w: 1 / (h * h + w * w + (1 - h - w) ** 2) ** 1.5, [0, 1 - h]), [0, 1])
    err = abs(v - EXACT_TOT[d]); ok1 &= err < 1e-12
    say(f"  d = {d}: total {mp.nstr(v, 16)} against {mp.nstr(EXACT_TOT[d], 16)}, off {mp.nstr(err, 3)} (1e-12 allowed)")
for d in (4, 5, 6):
    m = d - 1; ests = []
    for seed in range(8):
        U = qmc.Sobol(m, scramble=True, seed=seed).random_base2(20)
        h = np.empty((U.shape[0], d)); rest = np.ones(U.shape[0]); J = np.ones(U.shape[0])
        for k in range(m):                      # Duffy's collapse: smooth map of the cube onto the simplex
            h[:, k] = rest * U[:, k]; J *= rest; rest = rest * (1 - U[:, k])
        h[:, m] = rest
        r2 = (h * h).sum(1)
        w = r2 ** (-d / 2) if d % 2 else 1 / r2 ** (d // 2)
        ests.append(float(np.mean(w * J)))
    est = float(np.mean(ests)); se = float(np.std(ests, ddof=1) / math.sqrt(len(ests)))
    err = abs(est - float(EXACT_TOT[d])); ok1 &= err < 1e-5
    say(f"  d = {d}: total {est:.9f} against {float(EXACT_TOT[d]):.9f}, off {err:.1e} (1e-5 allowed; "
        f"8 scrambles of 2^20 Sobol points, se {se:.1e})")
say(f"  O1: {mark('O1', ok1)}")
say("")

# ================================================================ A2-A4 routes
class Counter:
    def __init__(self): self.calls = 0; self.roots = 0
    def sqrt(self, a): self.roots += 1; return np.sqrt(a)
    def sin(self, a): self.calls += 1; return np.sin(a)
    def cos(self, a): self.calls += 1; return np.cos(a)
NP = Counter()   # counts per array call; a node's count is taken on one-node arrays

H = math.pi / 2
def route_sph(pay, M, a, b):        # a = theta, b = phi, both on [0, pi/2]; weight sin(theta)
    st = M.sin(a)
    if pay == "1": return st
    if pay == "z2": c = M.cos(a); return c * c * st
    if pay == "x": return st * M.cos(b) * st
    if pay == "xyz": c = M.cos(a); return st * M.cos(b) * st * M.sin(b) * c * st
def route_half(pay, M, r, q):       # half-slope chart, t = r*(azimuth pair of q); 4/(1+t^2)^2 * r * 2/(1+q^2)
    w = 8 * r / ((1 + r * r) ** 2 * (1 + q * q))
    if pay == "1": return w
    c = (1 - q * q) / (1 + q * q); s = 2 * q / (1 + q * q); D = 1 + r * r
    X = 2 * r * c / D; Y = 2 * r * s / D; Z = (1 - r * r) / D
    return w * {"z2": Z * Z, "x": X, "xyz": X * Y * Z}[pay]
def route_arch(pay, M, z, q):       # Archimedes: z uniform, the azimuth by its half-slope q; dz * 2/(1+q^2)
    w = 2 / (1 + q * q)
    if pay == "1": return w + 0 * z
    c = (1 - q * q) / (1 + q * q); s = 2 * q / (1 + q * q)
    if pay == "z2": return w * z * z
    if pay == "x": return w * M.sqrt(1 - z * z) * c
    if pay == "xyz": return w * (1 - z * z) * z * c * s
def route_simp(pay, M, u, w):       # simplex chord through Duffy's collapse: h = u, v = (1-u) w, v2 = (1-u)(1-w)
    h = u; v = (1 - u) * w; v2 = (1 - u) * (1 - w); J = 1 - u
    r2 = h * h + v * v + v2 * v2
    if pay == "1": return J / (r2 * M.sqrt(r2))                 # |x|^-3
    if pay == "z2": return J * v2 * v2 / (r2 * r2 * M.sqrt(r2))  # z^2 |x|^-3 = v2^2 |x|^-5
    if pay == "x": return J * h / (r2 * r2)                     # x |x|^-3 = h |x|^-4: rational
    if pay == "xyz": return J * h * v * v2 / (r2 * r2 * r2)     # xyz |x|^-3 = h v v2 |x|^-6: rational
ROUTES = [("spherical", route_sph, (0, H)), ("half-slope", route_half, (0, 1)),
          ("Archimedes", route_arch, (0, 1)), ("simplex", route_simp, (0, 1))]
EXACT = {"1": mp.pi / 2, "z2": mp.pi / 6, "x": mp.pi / 4, "xyz": mp.mpf(1) / 8}

def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return lo + (hi - lo) * (x + 1) / 2, w * (hi - lo) / 2
def integrate(f, pay, n, lo, hi):
    a, wa = gl(n, lo, hi)
    A, B = np.meshgrid(a, a, indexing="ij"); W = np.outer(wa, wa)
    return float(np.sum(W * f(pay, np, A, B)))
def ulps(v, ex):
    e = float(ex); return abs(v - e) / np.spacing(e)

NMAX = 40
res = {}
for pay in ("1", "z2", "x", "xyz"):
    say(f"A{'2' if pay == '1' else '3'}, payload {pay if pay != '1' else '1 (the total, pi/2)'}"
        f" = {mp.nstr(EXACT[pay], 17)}: tensor Gauss-Legendre, n nodes a dimension")
    for name, f, (lo, hi) in ROUTES:
        errs = []
        for n in range(1, NMAX + 1):
            errs.append(abs(integrate(f, pay, n, lo, hi) - float(EXACT[pay])))
        u = [ulps(float(EXACT[pay]) + e, EXACT[pay]) for e in errs]
        first = next((n for n in range(1, NMAX + 1) if u[n - 1] <= 4), None)
        geo = [(n, e) for n, e in zip(range(1, NMAX + 1), errs) if 1e-14 < e < 1e-3]
        rate = math.exp(np.polyfit([g[0] for g in geo], np.log([g[1] for g in geo]), 1)[0]) if len(geo) >= 3 else float("nan")
        ll = np.polyfit(np.log(np.arange(10, NMAX + 1)), np.log(np.maximum(errs[9:], 1e-300)), 1)[0]
        c = Counter(); f(pay, c, np.array([0.3]), np.array([0.6]))
        res[(pay, name)] = dict(first=first, rate=rate, e40=errs[-1], ll=ll, calls=c.calls, roots=c.roots)
        say(f"  {name:10s} within 4 ulps first at n = {first}; rate a node {rate:.4f} over {len(geo)} points;"
            f" error at n = 40 {errs[-1]:.1e}; log-log slope n = 10..40 {ll:.2f}; a node: {c.calls} transcendental"
            f" calls, {c.roots} square roots")
    say("")

# O2
r = {k: res[("1", k)] for k in ("spherical", "half-slope", "Archimedes", "simplex")}
o2 = (r["spherical"]["first"] is not None and r["spherical"]["first"] <= 8
      and all(r[k]["first"] is not None and r[k]["first"] <= 14 and 0.035 <= r[k]["rate"] <= 0.06 for k in ("half-slope", "Archimedes"))
      and r["simplex"]["first"] is not None and 18 <= r["simplex"]["first"] <= 28 and 0.15 <= r["simplex"]["rate"] <= 0.21)
order = (r["spherical"]["first"] <= min(r["half-slope"]["first"], r["Archimedes"]["first"])
         and max(r["half-slope"]["first"], r["Archimedes"]["first"]) < r["simplex"]["first"])
say(f"O2 bands (spherical <= 8; root-free <= 14 at 0.035-0.06; simplex 18-28 at 0.15-0.21): {mark('O2', o2)}")
say(f"O2 order (spherical, then the root-free charts, then the chord): {mark('O2order', order)}")
# O3
o3 = True; notes = []
for pay in ("z2", "xyz", "x"):
    for k, lim in (("spherical", 10), ("half-slope", 16), ("simplex", 30)) + ((("Archimedes", 16),) if pay != "x" else ()):
        fz = res[(pay, k)]["first"]
        if fz is None or fz > lim: o3 = False; notes.append(f"{pay} {k} first {fz} > {lim}")
ax = res[("x", "Archimedes")]
if not (1e-10 <= ax["e40"] <= 1e-4 and abs(ax["ll"] + 3) <= 0.5): o3 = False; notes.append(
    f"x Archimedes e40 {ax['e40']:.1e}, slope {ax['ll']:.2f}")
say(f"O3: {'all in band' if o3 else '; '.join(notes)}  {mark('O3', o3)}")
# O4
o4n = []
for pay in ("1", "z2", "x", "xyz"):
    if (res[(pay, "half-slope")]["calls"], res[(pay, "half-slope")]["roots"]) != (0, 0): o4n.append(f"half-slope {pay}")
    want = (0, 1) if pay == "x" else (0, 0)
    if (res[(pay, "Archimedes")]["calls"], res[(pay, "Archimedes")]["roots"]) != want: o4n.append(f"Archimedes {pay}")
    if (res[(pay, "simplex")]["calls"], res[(pay, "simplex")]["roots"]) != (0, 1): o4n.append(
        f"simplex {pay} ({res[(pay, 'simplex')]['calls']}, {res[(pay, 'simplex')]['roots']})")
    if res[(pay, "spherical")]["calls"] < 1: o4n.append(f"spherical {pay}")
say(f"O4: {'as predicted' if not o4n else 'differs: ' + ', '.join(o4n)}  {mark('O4', not o4n)}")
# A5
rr, zz, qq = sp.symbols("r z q", positive=True)
I1 = sp.integrate(4 * rr / (1 + rr ** 2) ** 2, (rr, 0, 1)); I2 = sp.integrate(1, (zz, 0, 1)); I3 = sp.integrate(2 / (1 + qq ** 2), (qq, 0, 1))
say(f"A5, the separation (sympy): radial factor {I1}, axial factor {I2}, the line's total {I3}  "
    f"O5: {mark('O5', I1 == 1 and I2 == 1)}")
# Lambert, reported
def lam(pay, M, uu, q):
    rr_ = uu / (1 - uu); return rr_ / (1 + rr_ * rr_) ** 2 / (1 - uu) ** 2 * 2 / (1 + q * q)
le = [abs(integrate(lam, "1", n, 0, 1 - 1e-300) - math.pi / 4) for n in range(1, NMAX + 1)]
lf = next((n for n in range(1, NMAX + 1) if ulps(math.pi / 4 + le[n - 1], mp.pi / 4) <= 4), None)
say(f"Lambert's screen (the face's law, R1564; reported): quarter-plane total pi/4 within 4 ulps first at n = {lf}, no root, no call")
say("")

# ================================================================ Part B
say("Part B: the Fermi GBM bursts' directions in slots")
CACHE = os.environ.get("OCT_CACHE", "/tmp/oct-cache"); os.makedirs(CACHE, exist_ok=True)
path = os.path.join(CACHE, "fermigbrst.xml")
if not os.path.exists(path):
    url = ("https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?REQUEST=doQuery&LANG=ADQL&MAXREC=100000&QUERY="
           "SELECT%20name,ra,dec%20FROM%20fermigbrst")
    with urllib.request.urlopen(url, timeout=600) as rsp: open(path, "wb").write(rsp.read())
from astropy.io.votable import parse_single_table
import warnings; warnings.simplefilter("ignore")
t = parse_single_table(path).to_table()
rows = sorted(zip([str(s) for s in t["name"]], [float(v) for v in t["ra"]], [float(v) for v in t["dec"]]))
text = "\n".join(f"{a},{b:.4f},{c:.4f}" for a, b, c in rows).encode()
say(f"  {len(rows)} bursts, {rows[0][0]} .. {rows[-1][0]}; sha256 of the sorted name,ra,dec text {hashlib.sha256(text).hexdigest()}")
ra = np.radians([r_[1] for r_ in rows]); de = np.radians([r_[2] for r_ in rows])
V = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
N = len(V)
say(f"  dipole |sum n|/N = {np.linalg.norm(V.sum(0)) / N:.4f} (isotropic expectation about {math.sqrt(8 / (3 * math.pi * N)):.4f})")

G = {}
exec(compile(ast.Module(body=[n for n in ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read()).body
                              if isinstance(n, ast.FunctionDef) and n.name == "lay"], type_ignores=[]), "bit.py", "exec"),
     {"math": math}, G)
lay = G["lay"]

def cells(V, tiling, K):
    A = np.abs(V); octi = (V[:, 0] < 0) * 4 + (V[:, 1] < 0) * 2 + (V[:, 2] < 0) * 1
    x, y, z = A[:, 0], A[:, 1], A[:, 2]
    if tiling in ("E", "C"):
        nz = na = int(round(math.sqrt(K)))
        zb = np.minimum((z * nz).astype(int), nz - 1)
        edges = lay(na)[0] if tiling == "E" else [j / (na - j) for j in range(1, na)]
        with np.errstate(divide="ignore"):
            s = np.where(x > 0, y / x, np.inf)
        ab = np.searchsorted(np.asarray(edges, float), s, side="right")
        c = zb * na + ab
    else:
        m = int(round(math.sqrt(K))); S = x + y + z; h = x / S; v = y / S
        i = np.minimum((h * m).astype(int), m - 1); j = np.minimum((v * m).astype(int), m - 1 - i)
        up = (h * m - i) + (v * m - j) >= 1
        c = (i * m + j) * 2 + up
    return octi * 1000 + c
def deficit(c, K):
    _, cnt = np.unique(c, return_counts=True); p = cnt / cnt.sum()
    Hh = -(p * np.log2(p)).sum() + (K - 1) / (2 * len(c) * math.log(2))
    return math.log2(K) - Hh
EXP = {("E", 4): 0.0, ("E", 16): 0.0, ("C", 4): 0.0, ("C", 16): 0.0236755, ("S", 4): 0.036373, ("S", 9): 0.0510987, ("S", 16): 0.0639913}
rng = np.random.default_rng(20261213)
sims = rng.normal(size=(200, N, 3))
o6 = True; got = {}
for (tl, K), ex in EXP.items():
    d = deficit(cells(V, tl, K), 8 * K)
    sd = np.std([deficit(cells(sv / np.linalg.norm(sv, axis=1, keepdims=True), tl, K), 8 * K) for sv in sims])
    got[(tl, K)] = d; ok = abs(d - ex) <= 0.01; o6 &= ok
    say(f"  {tl} K_oct = {K:2d} (K = {8 * K:3d}): deficit {d:+.4f} bits, exact {ex:.4f}, off {d - ex:+.4f}; "
        f"isotropic sampling sd {sd:.4f}  {'in band' if ok else 'OUT'}")
ordr = got[("S", 16)] > got[("C", 16)] > got[("E", 16)]
say(f"  order at K_oct = 16, S > C > E: {got[('S', 16)]:.4f} > {got[('C', 16)]:.4f} > {got[('E', 16)]:.4f}: {ordr}")
say(f"  O6: {mark('O6', o6 and ordr)}")
say("")
say("Verdicts: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in verdict.items()))
koa = verdict["O1"] and verdict["O5"] and verdict["O2order"]
say(f"Kill KOA (O1, O5 or O2's order failing): {'not killed' if koa else 'KILLED'}")
say(f"Kill KOB (O6 failing): {'not killed' if verdict['O6'] else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
