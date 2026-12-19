"""APR band (plans/apr-plan.md, R1668): the cycle and its referees of cycle.py on simulated streams of the data's
kind, run before any data are read. Half-Cauchy streams stand for the LIGO and KiDS slopes, half-normal streams for
LIGO's whitened amplitudes |H|. Each statistic's 0.5% and 99.5% points across 200 replicates, and its median.

Run from the repository's root:  python3 runs/apr/band.py   (output runs/apr/band.txt, band.json)
"""
import os, json, math
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
C = {}; exec(open(os.path.join(HERE, "cycle.py")).read(), C)

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

def truth(model):
    """The model's exact median m, median absolute deviation D of ln s about ln m, mean |ln s - M| A, mean ln s M."""
    if model == "cauchy":
        G = 0.915965594177219015                      # Catalan's constant: E|Y| = 4G/pi for density 1/(pi cosh y)
        return dict(m=1.0, D=C["ASH"], A=4 * G / math.pi, M=0.0)
    m = norm.ppf(0.75)                                # median of |z|
    F = lambda s: 2 * norm.cdf(s) - 1                 # cdf of |z|
    D = brentq(lambda d: F(m * math.exp(d)) - F(m * math.exp(-d)) - 0.5, 1e-6, 10)
    y = np.linspace(-40, 6, 2_000_001); s = np.exp(y); f = 2 * norm.pdf(s) * s; dy = y[1] - y[0]
    M = float(np.sum(y * f) * dy); A = float(np.sum(np.abs(y - M) * f) * dy)
    return dict(m=m, D=D, A=A, M=M)

def draw(model, shape, rng):
    if model == "cauchy":
        return np.abs(rng.standard_normal(shape) / rng.standard_normal(shape))
    return np.abs(rng.standard_normal(shape))

def pct(v):
    v = np.asarray(v, dtype=float)
    return dict(lo=float(np.percentile(v, 0.5)), med=float(np.median(v)), hi=float(np.percentile(v, 99.5)))

STREAMS = [("LIGO slopes", "cauchy", 11), ("KiDS slopes", "cauchy", 12), ("LIGO |H|", "normal", 13)]
REP = 200
res = {}
for name, model, sd in STREAMS:
    tr = truth(model); rng = np.random.default_rng(20261219 + sd)
    say(f"== {name}: model half-{model}, truth m {tr['m']:.6f}, D {tr['D']:.6f}, A {tr['A']:.6f}, M {tr['M']:.6f}")
    S = draw(model, (C["NA"], REP), rng)
    o = C["trackA"](S, tr["m"], tr["D"], tr["A"], tr["M"]); del S
    A = {"steady": {}, "recovery": {}, "kept": {}, "zmin": pct(o["zmin"]), "zmax": pct(o["zmax"])}
    for gam, arr in o["steady"].items():
        g = f"{gam:g}"
        A["steady"][g] = {lab: pct(arr[i]) for i, lab in enumerate(["cycle", "dhv", "cycleloc", "dhvloc"])}
        A["steady"][g]["ratio"] = pct(arr[0] / arr[1]); A["steady"][g]["locratio"] = pct(arr[2] / arr[3])
        for lab in ["cycle", "dhv", "ratio", "cycleloc", "dhvloc", "locratio"]:
            v = A["steady"][g][lab]
            say(f"  A steady gamma {g:<5s} {lab:9s} lo {v['lo']:.4f}  med {v['med']:.4f}  hi {v['hi']:.4f}")
        A["kept"][g] = [pct(o["kept"][gam][i]) for i in range(4)]
        say(f"  A kept   gamma {g:<5s} " + "  ".join(f"slot {i}: {v['lo']:.4f} {v['med']:.4f} {v['hi']:.4f}" for i, v in enumerate(A["kept"][g])))
    for kd, (hc, hd) in o["recovery"].items():
        A["recovery"][kd] = dict(cycle=pct(hc), dhv=pct(hd))
        a, b = A["recovery"][kd]["cycle"], A["recovery"][kd]["dhv"]
        say(f"  A recovery {kd:11s} cycle lo {a['lo']:.0f} med {a['med']:.0f} hi {a['hi']:.0f}   dhv lo {b['lo']:.0f} med {b['med']:.0f} hi {b['hi']:.0f}")
    say(f"  A z range: min {A['zmin']['lo']:.0f} to {A['zmin']['hi']:.0f}, max {A['zmax']['lo']:.0f} to {A['zmax']['hi']:.0f}")
    S = draw(model, (C["NB"], REP), rng)
    o = C["trackB"](S, tr["m"], tr["M"]); del S
    B = {"steady": {lab: pct(o["steady"][i]) for i, lab in enumerate(["cycle", "onebit", "logf"])},
         "recovery": {}, "zmin": pct(o["zmin"]), "zmax": pct(o["zmax"])}
    for lab, v in B["steady"].items():
        say(f"  B steady {lab:7s} lo {v['lo']:.4f}  med {v['med']:.4f}  hi {v['hi']:.4f}")
    for d, v in o["recovery"].items():
        B["recovery"][str(d)] = {lab: pct(v[i]) for i, lab in enumerate(["cycle", "onebit", "logf"])}
        say(f"  B recovery {d:>2d} decades " + "   ".join(f"{lab} lo {w['lo']:.0f} med {w['med']:.0f} hi {w['hi']:.0f}" for lab, w in B["recovery"][str(d)].items()))
    say(f"  B z range: min {B['zmin']['lo']:.0f} to {B['zmin']['hi']:.0f}, max {B['zmax']['lo']:.0f} to {B['zmax']['hi']:.0f}")
    res[name] = dict(truth=tr, trackA=A, trackB=B)

open(os.path.join(HERE, "band.txt"), "w").write("\n".join(out) + "\n")
json.dump(res, open(os.path.join(HERE, "band.json"), "w"), indent=1)
