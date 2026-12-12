"""HMD run 1, post hoc (not a verdict): hmd.py with the one line that is a distance modulus left out (plans/hmd-plan.md, Runs).
Usage: python3 -I hmd.py hubble.plot.dat > hmd.txt   (the file is not committed; its sha256 is printed and recorded)."""
import sys, re, hashlib
import numpy as np
from math import comb

raw = open(sys.argv[1], "rb").read()
print("sha256", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))
lines0 = raw.decode("latin-1").replace("\r\n", "\n").replace("\r", "\n").split("\n")
lines = [l for l in lines0 if not l.lstrip().startswith("18.493")]
print("post hoc: the line 18.493 (Alves et al. 2002, a distance modulus, not an H0) left out; lines", len(lines0), "->", len(lines))
num = lambda s: re.fullmatch(r"[-+]?\d+(\.\d*)?|[-+]?\.\d+", s) is not None
YEAR = re.compile(r"^(19\d\d|200\d|2010)(\.\d*)?$|^\d{1,2}/(19\d\d|200\d|2010)$|^(19\d\d|200\d|2010)/\d{1,2}$")
def year(tok): return YEAR.match(tok) is not None
H, S, T, kept, skipped = [], [], [], [], []
for ln in lines:
    t = ln.split()
    if not t or not num(t[0]): continue
    h = float(t[0]); ok = 10 <= h <= 1000
    errs = []; i = 1
    while ok and i < len(t) and len(errs) < 2 and num(t[i]) and not year(t[i]):
        errs.append(abs(float(t[i]))); i += 1
    if ok and i < len(t) and year(t[i]) and i + 1 < len(t):
        H.append(h); e = [x for x in errs if x > 0]; S.append(np.mean(e) if e else np.nan); T.append(t[i + 1]); kept.append(ln)
    else:
        skipped.append(ln)
H, S = np.array(H), np.array(S); N = len(H)
print("data lines", N, "| numeric-first lines not taken", len(skipped))
for ln in kept[:3] + ["..."] + kept[-3:]: print("  kept:", ln[:110])
for ln in skipped: print("  not taken:", ln[:110])

v = {}
def binrange(x, conf=0.95):
    x = np.sort(x); n = len(x); p = np.array([comb(n, i) for i in range(n + 1)], dtype=float) / 2.0 ** n
    k = 0
    while p[k + 1:n - k].sum() >= conf: k += 1   # values x_(k+1)..x_(n-k), 1-indexed, bound the range
    return x[k], x[n - k - 1], p[k:n - k + 1].sum()
med = np.median(H); lo, hi, cov = binrange(H)
v["M1"] = abs(N - 553) <= 5 and med == 68 and lo >= 66 and hi <= 70 and lo <= 68 <= hi
print(f"\nM1: N {N}; median {med:g}; binomial 95% range {lo:g} to {hi:g} (probability {cov:.4f}); mean of all {H.mean():.2f}")

e = np.isfinite(S); He, Se = H[e], S[e]
ns = (He - med) / Se
s2, s3 = np.mean(np.abs(ns) > 2), np.mean(np.abs(ns) > 3)
w = 1 / Se ** 2; wm = np.sum(w * He) / w.sum(); wse = 1 / np.sqrt(w.sum())
chi = np.sum(w * (He - wm) ** 2) / (len(He) - 1)
v["M2"] = s2 >= 0.10 and s3 >= 0.03 and chi > 2
print(f"M2: with an error {len(He)} (without {N-len(He)}); share |N_sigma|>2 {100*s2:.1f}% (Gaussian 4.6), >3 {100*s3:.1f}% "
      f"(0.27); weighted mean chi2/dof {chi:.2f}; median quoted sigma {np.median(Se):g}")
floor = np.median(Se); Sf = np.maximum(Se, floor); wf = 1 / Sf ** 2; wmf = np.sum(wf * He) / wf.sum()
v["M3"] = abs(wm - med) > 3 * wse and abs(wmf - wm) > 2
print(f"M3: weighted mean {wm:.2f} +- {wse:.2f} (formal), {abs(wm-med)/wse:.1f} formal errors from the median {med:g}; "
      f"with sigma floored at {floor:g}: {wmf:.2f} (moved {wmf-wm:+.2f}); median of the values with an error {np.median(He):g}")

prim = np.array([t[0] for t in T]); types, counts = np.unique(prim, return_counts=True)
shifts = []
print("M4: primary types and counts:", ", ".join(f"{a}:{b}" for a, b in sorted(zip(types, counts), key=lambda z: -z[1])))
for a, c in zip(types, counts):
    if c >= 30:
        m = np.median(H[prim != a]); shifts.append(m - med); print(f"   drop {a} ({c}): median {m:g} (shift {m-med:+g})")
sh = np.abs(shifts)
v["M4"] = (sh <= 4).all() and (sh > 1).sum() <= 2
print()
for k, ok in v.items(): print(f"{k}: {'not killed' if ok else 'KILLED'}")
