"""VGT run 1 (plans/vgt-plan.md): stacking on measured CO2 lines (LIPhy CW-CRDS, Zenodo 7685149, CC-BY-4.0).
Predictions V1-V5 committed before the data.  Run from the repository's root:
    python3 -I runs/vgt/vgt.py /path/to/files     (the record's CSVs, fetched one by one; not committed)"""
import os, re, sys, glob, hashlib, math
from collections import defaultdict
import numpy as np
from scipy.special import voigt_profile
from scipy.optimize import least_squares
D = sys.argv[1]; out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
k_B, c, m = 1.380649e-23, 299792458.0, 43.98983 * 1.66053906660e-27
def doppler(nu, T): return nu * math.sqrt(2 * k_B * T * math.log(2) / (m * c * c))
def read(p):
    rows = []
    for l in open(p, encoding="latin-1"):
        f = re.split(r"[,;\t ]+", l.strip())
        try: v = [float(x) for x in f if x != ""]
        except ValueError: continue
        if len(v) >= 4: rows.append(v[:4])
    return np.array(rows)
groups = defaultdict(list); H = hashlib.sha256()
for p in sorted(glob.glob(os.path.join(D, "*.csv"))):
    H.update(open(p, "rb").read())
    m_ = re.match(r"R(\d+)_(\d+)K_(\d+)\s*(T|torr)", os.path.basename(p))
    if not m_: say("unparsed:", os.path.basename(p)); continue
    groups[(int(m_.group(1)), int(m_.group(2)), int(m_.group(3)))].append(p)
say("files", sum(len(v) for v in groups.values()), "sha256 of all, sorted by name:", H.hexdigest())
def model(kind, x, p, GD):
    b0, b1, nu0, A = p[:4]; base = b0 + b1 * (x - x.mean())
    if kind == "a": G, L = GD, abs(p[4])
    elif kind == "b": G, L = abs(p[4]), abs(p[5])
    if kind in "ab": return base + A * voigt_profile(x - nu0, max(G, 1e-9) / math.sqrt(2 * math.log(2)), L)
    w = abs(p[4])
    if kind == "L": return base + A * (w / math.pi) / ((x - nu0) ** 2 + w * w)
    s = w / math.sqrt(2 * math.log(2)); return base + A * np.exp(-0.5 * ((x - nu0) / s) ** 2) / (s * math.sqrt(2 * math.pi))
def fit(kind, x, y, GD, P):
    b0 = np.median(np.r_[y[:20], y[-20:]]); i = np.argmax(y); nu0 = x[i]
    w0 = max(GD, 0.07 * P / 760); A0 = (y[i] - b0) * math.pi * w0
    p0 = {"a": [b0, 0, nu0, A0, w0], "b": [b0, 0, nu0, A0, GD, w0], "L": [b0, 0, nu0, A0, w0], "G": [b0, 0, nu0, A0, w0]}[kind]
    r = least_squares(lambda p: model(kind, x, p, GD) - y, p0, x_scale="jac", max_nfev=20000, xtol=1e-14, ftol=1e-14)
    return r.x, float((r.fun ** 2).sum()), float(np.abs(r.fun).max())
res = {}
for (line, T, P), ps in sorted(groups.items()):
    A = np.vstack([read(p) for p in ps]); A = A[np.argsort(A[:, 0])]
    x, y = A[:, 0], A[:, 1]; Tk = float(np.mean(A[:, 2])) + 273.15; Pt = float(np.mean(A[:, 3]))
    GD = doppler(x[np.argmax(y)], Tk)
    fa, fb, fL, fG = (fit(k, x, y, GD, Pt) for k in "abLG")
    peak = model("a", np.array([fa[0][2]]), fa[0], GD)[0] - fa[0][0]
    res[(line, T, P)] = dict(P=Pt, T=Tk, GD=GD, La=abs(fa[0][4]), Gb=abs(fb[0][4]), Lb=abs(fb[0][5]),
                             Sa=fa[1], Sb=fb[1], SL=fL[1], SG=fG[1], maxres=fa[2] / peak, n=len(x), span=x[-1] - x[0])
    r = res[(line, T, P)]
    say(f"R{line:02d} {T}K {P}T: n {r['n']} span {r['span']:.3f} P {Pt:.1f} T {Tk:.2f} | GD {GD:.5f} | (a) L {r['La']:.5f} maxres {r['maxres']*100:.2f}% | (b) G {r['Gb']:.5f} ({r['Gb']/GD:.3f} of GD) L {r['Lb']:.5f} | SS L/a {r['SL']/r['Sa']:.2f} G/a {r['SG']/r['Sa']:.2f}")
def linfit(line, T):
    pts = sorted((v["P"], v["La"]) for (l, t, p), v in res.items() if l == line and t == T)
    if len(pts) < 3: return None
    P = np.array([q[0] for q in pts]); L = np.array([q[1] for q in pts]); b, a = np.polyfit(P, L, 1)
    dev = np.max(np.abs((a + b * P) - L) / L); return a, b * 760, dev, len(pts)
v = defaultdict(dict)
lines = sorted({l for l, t, p in res})
T0 = 295 if any(t == 295 for _, t, _ in res) else 296
say(f"main temperature {T0} K")
for l in lines:
    lf = linfit(l, T0)
    if not lf: say(f"R{l:02d}: too few pressures at {T0} K"); continue
    a, slope, dev, n = lf
    v[l]["V1"] = abs(a) <= 0.002 and dev <= 0.04 and 0.05 <= slope <= 0.09
    say(f"V1 R{l:02d}: Gamma_L = {a:+.5f} + {slope:.5f} cm-1/atm x P; worst point {dev*100:.2f}% off; {n} pressures")
    rr = sorted(((p, r) for (ll, t, p), r in res.items() if ll == l and t == T0))
    low = [r["Gb"] / r["GD"] for p, r in rr if p <= 100]; allg = [r["Gb"] / r["GD"] for p, r in rr]
    v[l]["V2"] = all(abs(g - 1) <= 0.10 for g in low) and all(g <= 1.10 for g in allg)
    say(f"V2 R{l:02d}: G/GD by pressure " + ", ".join(f"{p}T {r['Gb']/r['GD']:.3f}" for p, r in rr))
    sG = {p: r["SG"] / r["Sa"] for p, r in rr}; sL = {p: r["SL"] / r["Sa"] for p, r in rr}
    pmin, pmax = min(sG), max(sG)
    v[l]["V3"] = sG[pmin] >= 3 and sG[pmax] >= 10 and all(x_ >= 1 - 1e-9 for x_ in sL.values()) and sL[pmax] < sL[pmin]
    say(f"V3 R{l:02d}: Gaussian/Voigt SS {pmin}T {sG[pmin]:.1f}, {pmax}T {sG[pmax]:.1f}; Lorentzian/Voigt SS " + ", ".join(f"{p}T {x_:.2f}" for p, x_ in sL.items()))
    v[l]["V4"] = all(r["maxres"] <= 0.03 for p, r in rr)
    say(f"V4 R{l:02d}: (a) largest residual of peak " + ", ".join(f"{p}T {r['maxres']*100:.2f}%" for p, r in rr))
    s250, s320 = linfit(l, 250), linfit(l, 320)
    if s250 and s320:
        v[l]["V5"] = all(abs(q[0]) <= 0.002 and q[2] <= 0.04 for q in (s250, s320)) and s250[1] > s320[1]
        say(f"V5 R{l:02d}: 250 K {s250[0]:+.5f} + {s250[1]:.5f} (worst {s250[2]*100:.2f}%); 320 K {s320[0]:+.5f} + {s320[1]:.5f} (worst {s320[2]*100:.2f}%)")
for l in lines:
    say(f"R{l:02d}: " + "; ".join(f"{k} {'not killed' if ok else 'KILLED'}" for k, ok in v[l].items()))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w").write("\n".join(out) + "\n")
