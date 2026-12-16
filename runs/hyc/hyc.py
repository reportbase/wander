"""HYC run 1 (plans/hyc-plan.md): the Hyades' convergent point from bearings alone, each star's distance from v_r and
tan(lambda), against the DHV's route (every star placed by its parallax, then the mean velocity). Predictions H1-H4
and kills KHA-KHD committed before the data were fetched. Data from runs/hyc/fetch.py (HYC_CACHE).
Run from the repository's root:  python3 runs/hyc/hyc.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("HYC_CACHE", "/tmp/hyc-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("HYC run 1: the Hyades' convergent point from bearings alone (plans/hyc-plan.md)")
SHA = {"members.tsv": "ecfcaa7c9bfa45ed739d90d1db00ee44729f67ee610235b5841f50da0547d14f",
       "gaia.csv": "eec944a7f2ca363718a71ba34e1c4d6aa310ceeec7dce65d8015942c014f7709"}
for f, h in SHA.items(): assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
g = np.genfromtxt(f"{C}/gaia.csv", delimiter=",", names=True, dtype=None, encoding=None, missing_values="", filling_values=np.nan)
ok = np.isfinite(g["pmra"]) & np.isfinite(g["parallax"])
g = g[ok]
say(f"data: Babusiaux et al. 2018 Hyades members 515; in Gaia DR3 by equal source_id 495; with five-parameter"
    f" astrometry {len(g)}")

# ---- the writers' angles turned to vectors once ---------------------------------------------------------------------------
a, d = np.radians(g["ra"].astype(float)), np.radians(g["dec"].astype(float))
p = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)
e = np.stack([-np.sin(a), np.cos(a), np.zeros_like(a)], 1)
n = np.stack([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)], 1)
mua, mud = g["pmra"].astype(float), g["pmdec"].astype(float)
t = mua[:, None] * e + mud[:, None] * n                         # the motion on the sky, mas/yr, tangent at p
mu = np.sqrt(mua ** 2 + mud ** 2)

# ---- the series' route: the convergent point from bearings alone ----------------------------------------------------------
m = np.cross(p, t); mh = m / np.linalg.norm(m, axis=1)[:, None]    # each great circle's pole, no scale
w, V = np.linalg.eigh(mh.T @ mh); Ccp = V[:, 0]
if np.median(t @ Ccp) < 0: Ccp = -Ccp                            # the stars move toward it
def radec(v):
    return (math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.asin(v[2] / np.linalg.norm(v))))
say(f"\nthe convergent point from bearings ({len(g)} great circles): (ra, dec) = ({radec(Ccp)[0]:.3f}, {radec(Ccp)[1]:.3f}) deg;"
    f" eigenvalues {w[0]:.4f}, {w[1]:.1f}, {w[2]:.1f}")
off = np.abs(mh @ Ccp)
say(f"   reported: |m.C| (the point's angular distance from each star's great circle, as a sine): median {np.median(off):.4f},"
    f" over 0.1 (about 5.7 deg): {int((off > 0.1).sum())}")

# ---- the DHV's route: every star placed by its parallax, then the mean velocity -------------------------------------------
rv, erv, plx = g["radial_velocity"].astype(float), g["radial_velocity_error"].astype(float), g["parallax"].astype(float)
good = np.isfinite(rv) & (erv < 1)
say(f"\nmembers with a radial velocity whose error is under 1 km/s: {int(good.sum())}")
vel = rv[good, None] * p[good] + (4.74 / plx[good])[:, None] * t[good]
vmean = np.median(vel, axis=0); Cdhv = vmean / np.linalg.norm(vmean)
sep = math.degrees(math.acos(min(1.0, float(Ccp @ Cdhv))))
say(f"H1 the DHV's mean velocity: (ra, dec) = ({radec(Cdhv)[0]:.3f}, {radec(Cdhv)[1]:.3f}) deg, size {np.linalg.norm(vmean):.3f} km/s;"
    f" angle between the two convergent points {sep:.3f} deg")

# ---- the series' distances: v_r and tan(lambda), the one bridge -----------------------------------------------------------
pc = np.cross(p[good], Ccp); tanl = np.linalg.norm(pc, axis=1) / (p[good] @ Ccp)
plx_cp = 4.74 * mu[good] / (rv[good] * tanl)
ratio = plx_cp / plx[good]
med = np.median(ratio); spread = 1.4826 * np.median(np.abs(ratio - med))
say(f"H2 median of plx_cp / plx_Gaia: {med:.4f}")
say(f"H3 its robust spread (1.4826 MAD): {spread:.4f}")
lam = np.degrees(np.arctan(tanl))
vspace = rv[good] / np.cos(np.radians(lam))
say(f"H4 the space speed by the series' route, median v_r / cos(lambda): {np.median(vspace):.3f} km/s; the DHV's"
    f" {np.linalg.norm(vmean):.3f}")
say(f"   reported: lambda from {lam.min():.1f} to {lam.max():.1f} deg; the cluster's distance, median 1000/plx_cp"
    f" {np.median(1000 / plx_cp):.2f} pc against median 1000/plx_Gaia {np.median(1000 / plx[good]):.2f} pc")
G = g["phot_g_mean_mag"].astype(float)[good]
for lo, hi in ((0, 8), (8, 10), (10, 12), (12, 14), (14, 20)):
    k = (G >= lo) & (G < hi)
    if k.sum(): say(f"   reported: G {lo}-{hi}: {int(k.sum())} stars, median ratio {np.median(ratio[k]):.4f}")
for lo, hi in ((0, 20), (20, 30), (30, 40), (40, 90)):
    k = (lam >= lo) & (lam < hi)
    if k.sum(): say(f"   reported: lambda {lo}-{hi} deg: {int(k.sum())} stars, median ratio {np.median(ratio[k]):.4f}")
say(f"   reported: ratios outside 0.8-1.2: {int(((ratio < 0.8) | (ratio > 1.2)).sum())} of {len(ratio)}")

KHA, KHB, KHC = sep > 0.5, abs(med - 1) > 0.02, spread >= 0.05
KHD = abs(np.median(vspace) - np.linalg.norm(vmean)) > 1
say(f"\nKHA: {'KILLED' if KHA else 'not killed'}"); say(f"KHB: {'KILLED' if KHB else 'not killed'}")
say(f"KHC: {'KILLED' if KHC else 'not killed'}"); say(f"KHD: {'KILLED' if KHD else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
