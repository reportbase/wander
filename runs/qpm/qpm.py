"""QPM run 1: the turn on quasars' proper motions (plans/qpm-plan.md).
Usage: python3 -I qpm.py DATADIR > qpm.txt   (DATADIR holds slice0.csv … slice49.csv from fetch.sh; not committed)."""
import sys, glob, hashlib
import numpy as np

files = sorted(glob.glob(sys.argv[1] + "/slice*.csv"), key=lambda f: int(f.split("slice")[-1][:-4]))
h = hashlib.sha256()
cols = None; rows = []
for f in files:
    b = open(f, "rb").read(); h.update(b)
    txt = b.decode().splitlines()
    cols = txt[0].split(","); rows.extend(txt[1:])
print("slices", len(files), "| rows", len(rows), "| sha256 of the slices concatenated in order", h.hexdigest())
A = np.genfromtxt(rows, delimiter=",", dtype=float)
c = {k: A[:, i] for i, k in enumerate(cols)}
ids = c["source_id"]; print("distinct source_id", len(np.unique(ids)))
ok = np.isfinite(c["pmra"]) & np.isfinite(c["pmdec"]) & (c["pmra_error"] > 0) & (c["pmdec_error"] > 0) & np.isfinite(c["pmra_pmdec_corr"])
print("kept", ok.sum(), "| five-parameter", (c["astrometric_params_solved"][ok] == 31).sum(), "six-parameter", (c["astrometric_params_solved"][ok] == 95).sum())
u = c["pmra"][ok] / c["pmra_error"][ok]; v = c["pmdec"][ok] / c["pmdec_error"][ok]; rho = c["pmra_pmdec_corr"][ok]
G = c["phot_g_mean_mag"][ok]; beta = c["ecl_lat"][ok]
r0 = u / v
r = (r0 - rho) / np.sqrt(1 - rho ** 2)
print(f"rho: median {np.median(rho):+.4f}, quartiles {np.percentile(rho,25):+.4f} {np.percentile(rho,75):+.4f}")
print(f"u, v: median {np.median(u):+.4f} {np.median(v):+.4f}; std {u.std():.3f} {v.std():.3f}; "
      f"MAD-sd {1.4826*np.median(np.abs(u)):.3f} {1.4826*np.median(np.abs(v)):.3f}")

T = (0.41421356, 2.41421356); SS = (1/3, 3.0); LN = (0.5, 2.0)
def q(x): a = np.abs(x); return np.percentile(a, 25), np.median(a), np.percentile(a, 75)
def ks(x):  # Kolmogorov–Smirnov distance to the standard Cauchy
    s = np.sort(x); F = 0.5 + np.arctan(s) / np.pi; n = len(s); i = np.arange(1, n + 1)
    return max(np.max(i / n - F), np.max(F - (i - 1) / n))
v_ = {}
q1, m, q3 = q(r)
print(f"\nQ1: |r| quartiles {q1:.5f} {q3:.5f} (off {100*(q1/T[0]-1):+.2f}%, {100*(q3/T[1]-1):+.2f}%), median {m:.5f} ({100*(m-1):+.2f}%)")
print(f"    signed r quartiles {np.percentile(r,25):+.5f} {np.percentile(r,75):+.5f}, median {np.median(r):+.5f}")
v_["Q1"] = abs(m - 1) <= 0.01 and abs(q1 / T[0] - 1) <= 0.02 and abs(q3 / T[1] - 1) <= 0.02
d = [abs(q1 / w[0] - 1) for w in (SS, LN)] + [abs(q3 / w[1] - 1) for w in (SS, LN)]
print(f"Q2: quartiles off the sum share {100*d[0]:.1f}%, {100*d[2]:.1f}%; off the line {100*d[1]:.1f}%, {100*d[3]:.1f}%")
v_["Q2"] = min(d) > 0.12
k, k0 = ks(r), ks(r0)
print(f"Q3: KS to the Cauchy, r {k:.5f}, r0 (rho ignored) {k0:.5f}, factor {k0/k:.2f}")
v_["Q3"] = k0 / k >= 2
print("Q4: by G")
ok4 = True
edges = [16, 17, 18, 19, 20, 20.5, 21]
for lo, hi in zip([-np.inf] + edges, edges + [np.inf]):
    s = (G >= lo) & (G < hi); n = s.sum()
    if n == 0: continue
    a, mm, b = q(r[s]); judged = n >= 10000
    if judged and abs(mm - 1) > 0.015: ok4 = False
    print(f"    G {lo:>5} to {hi:<5} n {n:8d}  median |r| {mm:.4f} ({100*(mm-1):+.2f}%)  quartiles {a:.4f} {b:.4f}  KS {ks(r[s]):.4f}" + ("" if judged else "  (not judged)"))
v_["Q4"] = ok4
print("Q5: by ecliptic latitude")
ok5 = True
for lo, hi in ((0, 30), (30, 60), (60, 91)):
    s = (np.abs(beta) >= lo) & (np.abs(beta) < hi); a, mm, b = q(r[s])
    good = abs(mm - 1) <= 0.015 and abs(a / T[0] - 1) <= 0.03 and abs(b / T[1] - 1) <= 0.03
    ok5 &= good
    print(f"    |beta| {lo}-{hi}: n {s.sum():8d}  median |r| {mm:.4f} ({100*(mm-1):+.2f}%)  quartiles {a:.4f} ({100*(a/T[0]-1):+.2f}%) {b:.4f} ({100*(b/T[1]-1):+.2f}%)")
v_["Q5"] = ok5
print()
for kk, o in v_.items(): print(f"{kk}: {'not killed' if o else 'KILLED'}")
