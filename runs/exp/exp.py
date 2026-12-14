"""EXP run 1 (plans/exp-plan.md, predictions and kills KEXM, KEXD committed before this script, PR 1149).

Run from the repository's root:  python3 runs/exp/exp.py   (needs astro-gdt-fermi, astropy, scipy, matplotlib for nothing)
GBM's sky exposure from the orbit's geometry (Earth's limb, inclination, GBM's SAA polygon), sampled evenly in time,
against the bursts' declination bands (CBU run 7's 8 rings) and their moments.
"""
import os, math, hashlib, urllib.request, urllib.parse, io
import numpy as np
from scipy.stats import chi2 as CHI2
from matplotlib.path import Path
from gdt.missions.fermi.gbm.saa import GbmSaa
import gdt.missions.fermi as gdtf

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
say("EXP run 1"); say("")

# ---------------------------------------------------------------- the model
R_E, H_ALT, INC = 6371.0, 565.0, math.radians(25.6)
saa = GbmSaa()
say(f"GBM SAA polygon (astro-gdt-fermi {getattr(gdtf, '__version__', '?')}): "
    f"{list(zip(saa.longitude.tolist(), saa.latitude.tolist()))}")
poly = Path(np.stack([saa.longitude, saa.latitude], axis=1))
NS = 10**7
rng = np.random.default_rng(20261214)
u = rng.uniform(0, 2 * math.pi, NS)                        # argument of latitude, even in time
node = rng.uniform(0, 2 * math.pi, NS)                     # the node, spread by precession
glon = rng.uniform(-180, 180, NS)                          # geographic longitude, spread by the Earth's turn
# position in the inertial frame (unit vector), orbit inclined by INC about the node line
px = np.cos(node) * np.cos(u) - np.sin(node) * np.sin(u) * math.cos(INC)
py = np.sin(node) * np.cos(u) + np.cos(node) * np.sin(u) * math.cos(INC)
pz = np.sin(u) * math.sin(INC)
glat = np.degrees(np.arcsin(pz))
in_saa = poly.contains_points(np.stack([glon, glat], axis=1))
fsaa = float(in_saa.mean())
say(f"time in the SAA: {fsaa:.4f}")
NB = 400                                                   # bands of sin(dec), equal area
edges = np.linspace(-1, 1, NB + 1); mids = (edges[:-1] + edges[1:]) / 2
# sky directions: for each band, sample many RA; T = fraction of (live) time the direction is above the limb
NR = 64
ra = (np.arange(NR) + 0.5) * 2 * math.pi / NR
def exposure(rho_deg, use_saa, nt=400000):
    sel = np.arange(nt)                                    # a fixed subsample of the 10^7 times (the first nt)
    live = ~in_saa[sel] if use_saa else np.ones(nt, bool)
    P = np.stack([px[sel], py[sel], pz[sel]], axis=1)[live]
    cr = math.cos(math.radians(rho_deg))
    T = np.zeros(NB)
    for b, sd in enumerate(mids):
        cd = math.sqrt(1 - sd * sd)
        D = np.stack([cd * np.cos(ra), cd * np.sin(ra), np.full(NR, sd)], axis=1)
        # blocked if the angle to the nadir (-P) is below rho:  D . (-P) > cos(rho)
        blocked = (D @ (-P.T)) > cr
        T[b] = 1 - blocked.mean()
    return T * live.mean()                                 # time watched, as a share of all time
def bands8(T):
    """the 8 shares (north rings pole to equator, then south), from T over the 400 sin(dec) bands."""
    w = T / T.sum()
    sd = mids; ring = np.minimum((4 * (1 - np.abs(sd))).astype(int), 3)
    face = (sd < 0).astype(int)
    return np.array([w[(face == f) & (ring == r)].sum() for f in (0, 1) for r in range(4)])
def moments(T):
    w = T / T.sum()
    m1 = float((w * mids).sum()); m2 = float((w * (mids**2 - 1 / 3)).sum())
    v1 = float((w * mids**2).sum()) - m1**2; v2 = float((w * (mids**2 - 1 / 3)**2).sum()) - m2**2
    return m1, m2, v1, v2

MODELS = {"main (limb 68.9, SAA)": (68.9, True), "solid Earth (66.7, SAA)": (66.7, True),
          "no SAA (68.9)": (68.9, False), "even sky": None}
TS = {}
for name, spec in MODELS.items():
    TS[name] = np.ones(NB) if spec is None else exposure(*spec)
T = TS["main (limb 68.9, SAA)"]
def at(Tx, s):
    return float(Tx[np.argmin(np.abs(mids - s))])
pole_eq = ((at(T, 0.9975) + at(T, -0.9975)) / 2) / at(T, 0.0025)
s_n = at(T, -0.9975) / at(T, 0.9975)
say(f"main model: T at the north pole {at(T, 0.9975):.4f}, equator {at(T, 0.0025):.4f}, south pole {at(T, -0.9975):.4f} (shares of all time)")
M1 = 1.10 <= pole_eq <= 1.35 and 0.80 <= s_n <= 0.97 and 0.10 <= fsaa <= 0.20
say(f"M1: pole-to-equator {pole_eq:.4f} (1.10 to 1.35), south-to-north {s_n:.4f} (0.80 to 0.97), SAA time {fsaa:.4f} "
    f"(0.10 to 0.20): {M1}")
sh = bands8(T)
M2 = sh[0] > 1 / 8 and sh[4] > 1 / 8 and sh[4] < sh[0]
say(f"M2: the 8 band shares {np.round(sh, 5).tolist()}; both polar bands above 1/8 and the south's below the north's: {M2}")
KEXM = M1 and M2
say("")

# ---------------------------------------------------------------- the bursts
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable",
    "QUERY": "SELECT name, ra, dec, error_radius FROM fermigbrst"})
from astropy.io.votable import parse_single_table
t = parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
rows = sorted((str(nm), float(r_), float(d_)) for nm, r_, d_ in zip(t["name"], t["ra"], t["dec"]) if str(nm) <= "GRB261213999")
text = "".join(f"{nm},{r_!r},{d_!r}\n" for nm, r_, d_ in rows)
sha = hashlib.sha256(text.encode()).hexdigest()
say(f"{len(rows)} bursts; sha256 {sha} ({'as CBU run 7' if sha.startswith('e1212f14') else 'CHANGED'})")
sd = np.sin(np.radians([r_[2] for r_ in rows])); N = len(sd)
ring = np.minimum((4 * (1 - np.abs(sd))).astype(int), 3); face = (sd < 0).astype(int)
cnt = np.array([int(((face == f) & (ring == r)).sum()) for f in (0, 1) for r in range(4)])
say(f"the 8 counts (north pole to equator, south pole to equator): {cnt.tolist()}")
res = {}
for name, Tx in TS.items():
    e = N * bands8(Tx); c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, 7))
    m1, m2, v1, v2 = moments(Tx)
    o1 = float(sd.mean()); o2 = float((sd**2 - 1 / 3).mean())
    z1 = (o1 - m1) / math.sqrt(v1 / N); z2 = (o2 - m2) / math.sqrt(v2 / N)
    res[name] = (c2, p, z1, z2)
    say(f"  {name}: expected {np.round(e, 1).tolist()}; chi^2 = {c2:.2f} on 7 df, p = {p:.4f}; "
        f"<sin d> {o1:+.4f} against {m1:+.4f} ({z1:+.2f} sigma); <sin^2 d - 1/3> {o2:+.4f} against {m2:+.4f} ({z2:+.2f} sigma)")
c2m, pm, z1m, z2m = res["main (limb 68.9, SAA)"]
D1 = pm > 0.05 and c2m < res["even sky"][0]
D2 = abs(z1m) <= 2 and abs(z2m) <= 2
say(f"D1: the main model's chi^2 {c2m:.2f}, p = {pm:.4f} (> 0.05), below the even sky's {res['even sky'][0]:.2f}: {D1}")
say(f"D2: both moments within 2 sigma of the main model ({z1m:+.2f}, {z2m:+.2f}): {D2}")
KEXD = D1 and D2
say("")
for nm, v in (("M1", M1), ("M2", M2), ("D1", D1), ("D2", D2)): say(f"{nm}: {'held' if v else 'KILLED'}")
say(f"KEXM: {'not killed' if KEXM else 'KILLED'}")
say(f"KEXD: {'not killed' if KEXD else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
