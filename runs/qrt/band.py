"""QRT band (plans/qrt-plan.md, R1668): the trackers of trackers.py on simulated streams of the data's sizes, run before
any data are read. Half-Cauchy streams stand for the LIGO and KiDS slopes, half-normal streams for LIGO's whitened
amplitudes |H|. Each statistic's 0.5% and 99.5% points across replicates, and its median, go into the plan's predictions.

Run from the repository's root:  python3 runs/qrt/band.py   (output runs/qrt/band.txt, band.json)
"""
import os, sys, json, math
import numpy as np
from scipy.stats import norm
HERE = os.path.dirname(os.path.abspath(__file__))
T = {}; exec(open(os.path.join(HERE, "trackers.py")).read(), T)

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

LN10 = math.log(10.0)
# the models' exact values: median m, ln(q3/q1), mean |ln s - E ln s|, E ln s
def truth(model):
    if model == "cauchy":
        # ln s has density 1/(pi cosh y): median 0, mean 0, E|Y| = 4G/pi (G Catalan's constant)
        G = 0.915965594177219015
        return dict(m=1.0, W=2 * math.asinh(1.0), A=4 * G / math.pi, M=0.0)
    q = lambda p: norm.ppf(0.5 + p / 2)                    # quantile of |z|
    y = np.linspace(-40, 6, 2_000_001); s = np.exp(y)       # density of ln|z|: 2 phi(s) s
    f = 2 * norm.pdf(s) * s; dy = y[1] - y[0]
    M = float(np.sum(y * f) * dy); A = float(np.sum(np.abs(y - M) * f) * dy)
    return dict(m=q(0.5), W=math.log(q(0.75) / q(0.25)), A=A, M=M)

def draw(model, shape, rng):
    if model == "cauchy":
        return np.abs(rng.standard_normal(shape) / rng.standard_normal(shape))
    return np.abs(rng.standard_normal(shape))

def pct(v):
    v = np.asarray(v, dtype=float)
    return dict(lo=float(np.percentile(v, 0.5)), med=float(np.median(v)), hi=float(np.percentile(v, 99.5)))

STREAMS = [("LIGO slopes", "cauchy", 2080), ("KiDS slopes", "cauchy", 597), ("LIGO |H|", "normal", 2080)]
REP1, REP2 = 40, 200
res = {}
for name, model, B in STREAMS:
    tr = truth(model); rng = np.random.default_rng(20261219 + B + (7 if model == "normal" else 0))
    say(f"== {name}: model half-{model}, truth m {tr['m']:.6f}, W {tr['W']:.6f}, A {tr['A']:.6f}, M {tr['M']:.6f}")
    # ---- Track 1: REP1 replicates of B blocks of n = 1000, all side by side
    n = 1000
    S = draw(model, (n, B * REP1), rng)
    lv = rng.uniform(-5, 5, B * REP1) * LN10
    LY = np.log(S) + lv
    L1, L2, L3, mu, ad = T["track1"](LY, lv + math.log(tr["m"]))
    w = L3 - L1
    q1, q3 = np.quantile(S, [0.25, 0.75], axis=0); wb = np.log(q3 / q1)
    ls = np.log(S); ab = np.mean(np.abs(ls - ls.mean(axis=0)), axis=0)
    rms = lambda e: np.sqrt(np.mean(e.reshape(REP1, B) ** 2, axis=1))
    R1 = rms(np.log(np.maximum(w, 1e-9) / tr["W"])); E0 = rms(np.log(wb / tr["W"]))
    Rb = rms(np.log(np.maximum(w, 1e-9) / wb))
    D1 = rms(np.log(ad / tr["A"])); DA = rms(np.log(ab / tr["A"]))
    LOC = rms(L2 - (lv + math.log(tr["m"])))
    t1 = dict(R1=pct(R1), E0=pct(E0), Rb=pct(Rb), D1=pct(D1), DA=pct(DA), Q1=pct(R1 / E0), Q2=pct(R1 / D1), LOC=pct(LOC))
    for k, v in t1.items(): say(f"  T1 {k:4s} lo {v['lo']:.4f}  med {v['med']:.4f}  hi {v['hi']:.4f}")
    del S, LY, ls
    # ---- Track 2: REP2 streams of NCYC cycles
    S = draw(model, (T["NCYC"], REP2), rng)
    o = T["track2"](S, tr["m"], tr["W"], tr["A"], tr["M"])
    t2 = {"steady": {}, "recovery": {}, "kabs": pct(o["kabs"])}
    for gam, arr in o["steady"].items():
        t2["steady"][f"{gam:g}"] = {lab: pct(arr[i]) for i, lab in enumerate(["read", "dhv", "readloc", "dhvloc"])}
        t2["steady"][f"{gam:g}"]["ratio"] = pct(arr[0] / arr[1])
        for lab in ["read", "dhv", "ratio", "readloc", "dhvloc"]:
            v = t2["steady"][f"{gam:g}"][lab]
            say(f"  T2 steady gamma {gam:<5g} {lab:8s} lo {v['lo']:.4f}  med {v['med']:.4f}  hi {v['hi']:.4f}")
    for kd, (hr, hd) in o["recovery"].items():
        t2["recovery"][kd] = dict(read=pct(hr), dhv=pct(hd))
        a, b = t2["recovery"][kd]["read"], t2["recovery"][kd]["dhv"]
        say(f"  T2 recovery {kd:9s} read lo {a['lo']:.0f} med {a['med']:.0f} hi {a['hi']:.0f}   dhv lo {b['lo']:.0f} med {b['med']:.0f} hi {b['hi']:.0f}")
    v = t2["kabs"]; say(f"  T2 largest |k| lo {v['lo']:.0f} med {v['med']:.0f} hi {v['hi']:.0f}")
    res[name] = dict(truth=tr, track1=t1, track2=t2)
    del S

open(os.path.join(HERE, "band.txt"), "w").write("\n".join(out) + "\n")
json.dump(res, open(os.path.join(HERE, "band.json"), "w"), indent=1)
