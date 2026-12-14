"""GRC: the model's numbers for plans/grc-plan.md, computed before the plan was written. No burst is read here.

Three readings of an arriving direction (x, y, z), a unit vector in equatorial coordinates:
  A = |y/x| = |tan RA|           the Cauchy whatever the declinations (the exposure depends on declination only);
  B = |z/x|                      the Cauchy for an even sky; the exposure moves it;
  C = |z|/sqrt(x^2 + y^2) = |tan dec|   for an even sky density (1 + s^2)^(-3/2), CDF s/sqrt(1 + s^2): not the Cauchy.
Under a sky with declination density proportional to cos(dec) T(dec) and RA even:
  C:  CDF(s) = G(arctan s),   G(u) = P(|dec| <= u);
  B:  CDF(s) = (2/pi) int_0^{pi/2} G(arctan(s cos a)) da.
Three skies: the even sky; GBM's exposure from EXP's model (runs/exp/exp.py's main model: limb 68.9 deg, GBM's SAA,
the same seed and times); BATSE's published 4B exposure (as runs/bxp/bxp.py, sha256 c87c344f...). Each reading's lean
D_m, its lean after n passes D_6(n) and what a pass forgets H_1, by OBP's cycle (masses between the undo recursion's
edges, depth 12). And the estimator's spread at each catalogue's size: 400 seeded skies of N directions drawn from the
model, each read exactly as the data will be (tie-named float64 cycle, plug-in with Miller-Madow).
"""
import os, math, hashlib, urllib.request, time
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from matplotlib.path import Path
from gdt.missions.fermi.gbm.saa import GbmSaa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time(); LN2 = math.log(2.0)
NB = 400; edgesd = np.linspace(-1, 1, NB + 1); mids = (edgesd[:-1] + edgesd[1:]) / 2   # bands of sin(dec)

# ---------------- the skies' T(dec) over the 400 bands of sin(dec)
def gbm_T():                     # runs/exp/exp.py's main model, unchanged in substance
    INC = math.radians(25.6); saa = GbmSaa(); poly = Path(np.stack([saa.longitude, saa.latitude], axis=1))
    rng = np.random.default_rng(20261214); NS = 10 ** 7
    u = rng.uniform(0, 2 * math.pi, NS); node = rng.uniform(0, 2 * math.pi, NS); glon = rng.uniform(-180, 180, NS)
    px = np.cos(node) * np.cos(u) - np.sin(node) * np.sin(u) * math.cos(INC)
    py = np.sin(node) * np.cos(u) + np.cos(node) * np.sin(u) * math.cos(INC)
    pz = np.sin(u) * math.sin(INC)
    in_saa = poly.contains_points(np.stack([glon, np.degrees(np.arcsin(pz))], axis=1))
    nt = 400000; live = ~in_saa[:nt]; P = np.stack([px[:nt], py[:nt], pz[:nt]], axis=1)[live]
    NR = 64; ra = (np.arange(NR) + 0.5) * 2 * math.pi / NR; cr = math.cos(math.radians(68.9)); T = np.zeros(NB)
    for b, sd in enumerate(mids):
        cd = math.sqrt(1 - sd * sd); D = np.stack([cd * np.cos(ra), cd * np.sin(ra), np.full(NR, sd)], axis=1)
        T[b] = 1 - ((D @ (-P.T)) > cr).mean()
    return T
def batse_T():
    raw = urllib.request.urlopen("https://gammaray.nsstc.nasa.gov/batse/grb/catalog/4b/tables/4br_grossc.exposure",
                                 timeout=60).read()
    sha = hashlib.sha256(raw).hexdigest(); say(f"BATSE 4B exposure table sha256 {sha}"); assert sha.startswith("c87c344f")
    dec_t, t4b = [], []
    for line in raw.decode().splitlines():
        p = line.split()
        if not p or p[0].startswith("#"): continue
        try: d = float(p[0])
        except ValueError: continue
        if len(p) >= 7: dec_t.append(d); t4b.append(float(p[6]))
    return np.interp(np.degrees(np.arcsin(mids)), np.array(dec_t), np.array(t4b))
TG = gbm_T()
def quad_of(T):
    w = T / T.sum(); return float((w * (mids ** 2 - 1 / 3)).sum())
# GBM's sky as EXP run 1 measured it: EXP's model's shape, its departure from even scaled so that the quadrupole is
# the bursts' published +0.0138 (EXP run 1, runs/exp/run1.txt); one number from an earlier run, named
QG = 0.0138; Tn = TG / TG.mean(); TH = 1 + (Tn - 1) * QG / quad_of(Tn)
SKIES = {"even": np.ones(NB), "GBM (EXP's model)": TG, "GBM (EXP's shape at the measured quadrupole)": TH,
         "BATSE (4B exposure)": batse_T()}
for k, T in SKIES.items():
    w = T / T.sum(); say(f"sky {k}: <sin^2 dec - 1/3> = {float((w * (mids ** 2 - 1 / 3)).sum()):+.5f}")

# ---------------- the readings' laws
def Gfun(T):                     # P(|dec| <= u) from the band weights (piecewise even within a band of sin dec)
    w = T / T.sum(); cum = np.concatenate([[0.0], np.cumsum(w)])           # P(sin dec <= edge)
    def G(u):
        a = math.sin(u); return float(np.interp(a, edgesd, cum) - np.interp(-a, edgesd, cum))
    return G
def cdfs(T):
    G = Gfun(T)
    return {"A": lambda s: 2 / math.pi * math.atan(s),
            "B": lambda s: 2 / math.pi * quad(lambda a: G(math.atan(s * math.cos(a))), 0, math.pi / 2, limit=200)[0],
            "C": lambda s: G(math.atan(s))}
DEPTH = 12
def edges(m):
    mp.mp.dps = 30; e = [mp.mpf(1)]
    for _ in range(m - 1):
        e = [x / (1 + mp.sqrt(1 + x * x)) for x in e] + [mp.mpf(1)] + [x + mp.sqrt(1 + x * x) for x in e]
    return [float(x) for x in e]
E = edges(DEPTH)
def leans(cdf):
    v = np.array([0.0] + [cdf(x) for x in E] + [1.0]); p = np.clip(np.diff(v), 0, None); p /= p.sum()
    lev = {DEPTH: p}
    for m in range(DEPTH - 1, 0, -1): lev[m] = lev[m + 1].reshape(-1, 2).sum(1)
    def D(q):
        m = round(math.log2(len(q))); q = q[q > 0]; return float((q * np.log2(q * 2 ** m)).sum())
    return ({m: D(lev[m]) for m in range(1, 9)}, {n: D(lev[n + 6].reshape(2 ** n, 64).sum(0)) for n in range(5)},
            1 - D(lev[7]) + D(lev[7].reshape(2, 64).sum(0)))
# exact check: C under the even sky, closed form
c_even = Gfun(np.ones(NB))
assert max(abs(c_even(math.atan(s)) - s / math.sqrt(1 + s * s)) for s in (0.1, 0.7, 1, 3, 40)) < 1e-12

# ---------------- the estimator, as the run will use it
def digits(s, depth=DEPTH):
    s = np.asarray(s, dtype=np.float64).copy(); out = np.zeros((depth, len(s)), dtype=np.uint8)
    for k in range(depth):
        b = s >= 1.0; out[k] = b
        lo = ~b; x = s[lo]; s[lo] = 2.0 * x / ((1.0 - x) * (1.0 + x))
        x = s[b]; s[b] = 0.5 * (x - 1.0 / x)
    return out
def word(dg, start, m):
    w = np.zeros(dg.shape[1], dtype=np.int64)
    for k in range(start, start + m): w = (w << 1) | dg[k]
    return w
def Hmm(idx, K, N):
    c = np.bincount(idx, minlength=K); nz = c[c > 0]; p = nz / N
    return float(-(p * np.log2(p)).sum()) + (len(nz) - 1) / (2 * N * LN2)
def estimates(s):
    s = s[np.isfinite(s) & (s > 0)]; N = len(s); dg = digits(s)
    return ({m: m - Hmm(word(dg, 0, m), 2 ** m, N) for m in range(1, 9)},
            {n: 6 - Hmm(word(dg, n, 6), 64, N) for n in range(5)},
            Hmm(word(dg, 0, 7), 128, N) - Hmm(word(dg, 1, 6), 64, N))
def readings(sd, ra):
    cd = np.sqrt(1 - sd * sd); x, y, z = cd * np.cos(ra), cd * np.sin(ra), sd
    return {"A": np.abs(y / x), "B": np.abs(z / x), "C": np.abs(z) / np.sqrt(x * x + y * y)}
def draw(T, N, rng):             # declinations with density cos(dec) T(dec): sin dec weighted by T, even within a band
    w = T / T.sum(); b = rng.choice(NB, size=N, p=w)
    sd = edgesd[b] + rng.uniform(0, 1, N) * (edgesd[1] - edgesd[0]); return sd, rng.uniform(0, 2 * math.pi, N)
def spread(T, N, reps=400, seed=1):
    rng = np.random.default_rng(seed); acc = {r: [] for r in "ABC"}
    for _ in range(reps):
        R = readings(*draw(T, N, rng))
        for r in "ABC":
            Dm, pu, H1 = estimates(R[r]); acc[r].append([Dm[m] for m in range(1, 9)] + [pu[n] for n in range(5)] + [H1])
    out = {}
    for r in "ABC":
        a = np.array(acc[r]); mu, sd = a.mean(0), a.std(0)
        chk = list(range(0, 6)) + list(range(8, 14))       # D_1..D_6, D_6(0..4), H_1
        out[r] = (mu, sd, float(np.mean(np.all(np.abs(a[:, chk] - mu[chk]) <= 3.5 * sd[chk], axis=1))))
    return out

def line(v, sd=None):
    a = ", ".join(f"{x:.5f}" for x in v[:8]) + " | " + ", ".join(f"{x:.2e}" for x in v[8:13]) + f" | {v[13]:.5f}"
    return a if sd is None else a + "\n        sd: " + ", ".join(f"{x:.5f}" for x in sd[:8]) + " | " + ", ".join(f"{x:.2e}" for x in sd[8:13]) + f" | {sd[13]:.5f}"
say("\neach line: D_m, m = 1..8 | D_6(n), n = 0..4 | H_1")
for k, T in SKIES.items():
    say(f"\n== sky: {k} ==")
    C = cdfs(T)
    for r in "ABC":
        Dm, pu, H1 = leans(C[r]); say(f"  {r} model: " + line([Dm[m] for m in range(1, 9)] + [pu[n] for n in range(5)] + [H1]))
    for cat, N in (("GBM", 4441), ("BATSE", 1637)):
        if (cat == "GBM" and k.startswith("BATSE")) or (cat == "BATSE" and k.startswith("GBM")): continue
        S = spread(T, N)
        for r in "ABC": say(f"  {r} drawn at N = {N} ({cat}), mean of 400: " + line(S[r][0], S[r][1])
                            + f"\n        share of the 400 skies within 3.5 sd at every check: {S[r][2]:.3f}")
    say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "model.txt"), "w").write("\n".join(OUT) + "\n")
