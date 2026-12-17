"""CPV run 1 (plans/cpv-plan.md): the Hyades' convergent point by votes (one bit a star a step: which side of its great
circle the candidate lies; the candidate moved by the votes, step halved when the push reverses), against HYC's
least-squares eigenvector point and the DHV's mean velocity, on HYC's members alone and with real field stars added at
shares 10%, 25%, 40%. Predictions V1-V5 and kills KV1-KV5 committed before this script and before the field was fetched.
Data: runs/hyc/fetch.py and runs/cpv/fetch.py (HYC_CACHE).  Run from the repository's root:  python3 runs/cpv/cpv.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("HYC_CACHE", "/tmp/hyc-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("CPV run 1: the Hyades' convergent point by votes (plans/cpv-plan.md)")
for f in ("members.tsv", "gaia.csv", "field.csv"):
    say(f"  {f} sha256 {hashlib.sha256(open(f'{C}/{f}', 'rb').read()).hexdigest()}")
def load(f):
    g = np.genfromtxt(f"{C}/{f}", delimiter=",", names=True, dtype=None, encoding=None, missing_values="", filling_values=np.nan)
    return g[np.isfinite(g["pmra"]) & np.isfinite(g["parallax"])]
g, fld = load("gaia.csv"), load("field.csv")
fld = fld[~np.isin(fld["source_id"], g["source_id"])]
say(f"members with five-parameter astrometry {len(g)}; field stars not members {len(fld)}")

def geom(g):   # the writers' angles turned to vectors once (as HYC)
    a, d = np.radians(g["ra"].astype(float)), np.radians(g["dec"].astype(float))
    p = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)
    e = np.stack([-np.sin(a), np.cos(a), np.zeros_like(a)], 1)
    n = np.stack([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)], 1)
    t = g["pmra"].astype(float)[:, None] * e + g["pmdec"].astype(float)[:, None] * n
    m = np.cross(p, t); return p, t, m / np.linalg.norm(m, axis=1)[:, None]
def unit(ra, dec):
    a, d = math.radians(ra), math.radians(dec); return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])
def radec(v): return (math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.asin(v[2] / np.linalg.norm(v))))
def ang(u, v): return math.degrees(math.acos(min(1.0, abs(float(u @ v)) / (np.linalg.norm(u) * np.linalg.norm(v)))))
def sense(Cv, t):
    return Cv if np.median(t @ Cv) >= 0 else -Cv
def eig_point(mh, t):
    w, V = np.linalg.eigh(mh.T @ mh); return sense(V[:, 0], t)
def vote_point(mh, t, start=unit(66.75, 15.87)):
    Cv = start.copy(); eta = 0.1; gp = None; steps = 0
    while eta >= 1e-8 and steps < 5000:
        b = np.sign(mh @ Cv)
        gv = (b[:, None] * (mh - (mh @ Cv)[:, None] * Cv)).sum(0)
        if gp is not None and gv @ gp < 0: eta /= 2
        Cv = Cv - eta * gv / np.linalg.norm(gv); Cv /= np.linalg.norm(Cv); gp = gv; steps += 1
    return sense(Cv, t), steps

p, t, mh = geom(g)
Ce = eig_point(mh, t); Cv, steps = vote_point(mh, t)
Cd = unit(97.418, 6.907)   # HYC run 1's DHV mean-velocity direction
say(f"\nMembers only ({len(g)} great circles):")
say(f"  the vote point ({radec(Cv)[0]:.3f}, {radec(Cv)[1]:.3f}) deg after {steps} steps ({steps * len(g)} bits)")
say(f"  the eigenvector point ({radec(Ce)[0]:.3f}, {radec(Ce)[1]:.3f}) deg (HYC run 1: 97.285, 6.967)")
v1 = ang(Cv, Ce); v2 = ang(Cv, Cd)
say(f"V1: vote point to eigenvector point {v1:.3f} deg"); say(f"V2: vote point to the DHV's mean velocity {v2:.3f} deg"
    f" (the eigenvector point's {ang(Ce, Cd):.3f})")
side = np.sign(mh @ Cv); say(f"  the members' bits at the end: {int((side > 0).sum())} one side, {int((side < 0).sum())} the other")
rv, erv, plx = g["radial_velocity"].astype(float), g["radial_velocity_error"].astype(float), g["parallax"].astype(float)
good = np.isfinite(rv) & (erv < 1); mu = np.linalg.norm(t, axis=1)
pc = np.cross(p[good], Cv); tanl = np.linalg.norm(pc, axis=1) / (p[good] @ Cv)
ratio = 4.74 * mu[good] / (rv[good] * tanl) / plx[good]; med = np.median(ratio); spr = 1.4826 * np.median(np.abs(ratio - med))
say(f"V3: with the vote point, {int(good.sum())} stars: median plx_cp/plx_Gaia {med:.4f}, robust spread {spr:.4f}")

pf, tf, mhf = geom(fld)
Cfv, _ = vote_point(mhf, tf); Cfe = eig_point(mhf, tf)
say(f"\nThe field alone ({len(fld)}): vote point ({radec(Cfv)[0]:.2f}, {radec(Cfv)[1]:.2f}), eigenvector point"
    f" ({radec(Cfe)[0]:.2f}, {radec(Cfe)[1]:.2f}); {ang(Cfv, Cv):.1f} deg from the members' vote point")
rng = np.random.default_rng(1); res = {}
say("\nWith the field added (members all, field drawn at random, seed 1):")
say(f"{'share':>6} {'field':>6} {'vote moves':>11} {'eigen moves':>12}  vote point          eigen point")
for f in (0.10, 0.25, 0.40):
    k = int(round(len(g) * f / (1 - f))); idx = rng.choice(len(fld), k, replace=False)
    M = np.vstack([mh, mhf[idx]]); T = np.vstack([t, tf[idx]])
    cv, _ = vote_point(M, T); ce = eig_point(M, T); res[f] = (ang(cv, Cv), ang(ce, Ce))
    say(f"{f:6.2f} {k:6d} {res[f][0]:10.3f}° {res[f][1]:11.3f}°  ({radec(cv)[0]:.2f}, {radec(cv)[1]:.2f})  ({radec(ce)[0]:.2f}, {radec(ce)[1]:.2f})")
say("\nCalls: one root a star for its pole; the votes no root and no call but the one normalization a step;"
    " the eigenvector point an eigen-solver; (ra, dec) read out by the writer's angles only")
kills = {"KV1": v1 > 0.3, "KV2": v2 > 0.5, "KV3": abs(med - 1) > 0.02 or spr >= 0.05,
         "KV4": res[0.25][0] >= res[0.25][1], "KV5": res[0.25][0] > 1}
say("\nKills: " + ", ".join(f"{k} {'KILLED' if v else 'not killed'}" for k, v in kills.items()))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
