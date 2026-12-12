"""HMD run 2: the shape of the quoted errors' failure (plans/hmd-plan.md, Run 2, planned).
Usage: python3 -I hmd2.py hubble.plot.dat > hmd2.txt"""
import sys, re, hashlib
import numpy as np
from scipy import stats, optimize

raw = open(sys.argv[1], "rb").read()
print("sha256", hashlib.sha256(raw).hexdigest())
lines = [l for l in raw.decode("latin-1").replace("\r\n", "\n").replace("\r", "\n").split("\n")
         if not l.lstrip().startswith("18.493")]          # the distance modulus, left out by name
num = lambda s: re.fullmatch(r"[-+]?\d+(\.\d*)?|[-+]?\.\d+", s) is not None
YEAR = re.compile(r"^(19\d\d|200\d|2010)(\.\d*)?$|^\d{1,2}/(19\d\d|200\d|2010)$|^(19\d\d|200\d|2010)/\d{1,2}$")
H, S, D = [], [], []
for ln in lines:
    t = ln.split()
    if not t or not num(t[0]): continue
    h = float(t[0])
    if not 10 <= h <= 1000: continue
    errs = []; i = 1
    while i < len(t) and len(errs) < 2 and num(t[i]) and not YEAR.match(t[i]):
        errs.append(abs(float(t[i]))); i += 1
    if i < len(t) and YEAR.match(t[i]) and i + 1 < len(t):
        e = [x for x in errs if x > 0]
        H.append(h); S.append(np.mean(e) if e else np.nan)
        D.append(float(re.match(r"\d{4}(\.\d+)?", t[i].split("/")[-1] if "/" in t[i] and len(t[i].split("/")[-1]) == 4 else t[i]).group()))
H, S, D = map(np.array, (H, S, D))
print("data lines", len(H), "| median", np.median(H))
ok = np.isfinite(S); x = (H[ok] - 68.0) / S[ok]; d = D[ok]
print("N_sigma values", len(x))

def fit(x, law):
    if law == "gauss":
        w = np.sqrt(np.mean(x ** 2)); return stats.norm.logpdf(x, 0, w).sum(), {"w": w}
    if law == "laplace":
        w = np.mean(np.abs(x)); return stats.laplace.logpdf(x, 0, w).sum(), {"w": w}
    if law == "cauchy":
        r = optimize.minimize_scalar(lambda lw: -stats.cauchy.logpdf(x, 0, np.exp(lw)).sum(), bounds=(-5, 5), method="bounded")
        return -r.fun, {"w": np.exp(r.x)}
    if law == "t":
        f = lambda p: -stats.t.logpdf(x, np.exp(p[0]), 0, np.exp(p[1])).sum()
        best = min((optimize.minimize(f, [np.log(n0), 0.0], method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 4000})
                    for n0 in (0.8, 1.5, 3, 10)), key=lambda r: r.fun)
        return -best.fun, {"nu": np.exp(best.x[0]), "w": np.exp(best.x[1])}

def profile_nu(x, nus):
    out = []
    for nu in nus:
        r = optimize.minimize_scalar(lambda lw: -stats.t.logpdf(x, nu, 0, np.exp(lw)).sum(), bounds=(-5, 5), method="bounded")
        out.append(-r.fun)
    return np.array(out)

L = {k: fit(x, k) for k in ("gauss", "laplace", "cauchy", "t")}
for k, (l, p) in L.items(): print(f"  {k:8s} lnL {l:10.2f}  " + "  ".join(f"{a} {b:.4f}" for a, b in p.items()))
lt, pt = L["t"]
nus = np.exp(np.linspace(np.log(0.5), np.log(50), 2000)); prof = profile_nu(x, nus)
inside = nus[prof >= lt - 1.92]; lo, hi = inside.min(), inside.max()
print(f"  nu 95% interval (profile, dlnL 1.92): {lo:.3f} to {hi:.3f}")
v = {}
v["E1"] = lt - L["gauss"][0] > 50
v["E2"] = 1.3 <= pt["nu"] <= 3.0 and L["laplace"][0] - L["gauss"][0] > 50
v["E3"] = lt - L["cauchy"][0] > 2 and not (lo <= 1 <= hi)
p954 = np.percentile(np.abs(x), 95.4); v["E4"] = 5 <= p954 <= 9
print(f"E1: t over Gaussian {lt - L['gauss'][0]:.1f}")
print(f"E2: nu {pt['nu']:.3f}; Laplace over Gaussian {L['laplace'][0] - L['gauss'][0]:.1f}")
print(f"E3: t over Cauchy {lt - L['cauchy'][0]:.2f}; nu = 1 {'inside' if lo <= 1 <= hi else 'outside'} [{lo:.3f}, {hi:.3f}]")
print(f"E4: 95.4th percentile of |N_sigma| {p954:.2f}")
md = np.median(d); early, late = x[d <= md], x[d > md]
ne, nl = fit(early, "t")[1]["nu"], fit(late, "t")[1]["nu"]
v["E5"] = nl <= ne
print(f"E5: median date {md:.3f}; earlier {len(early)} nu {ne:.3f} (w {fit(early,'t')[1]['w']:.3f}); later {len(late)} nu {nl:.3f} (w {fit(late,'t')[1]['w']:.3f})")
for k, o in v.items(): print(f"{k}: {'not killed' if o else 'KILLED'}")
