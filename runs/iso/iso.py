"""ISO run 1 (plans/iso-plan.md): the turn from isotropy, not normality, on SDSS DR17 galaxy shapes.
Predictions G0-G4 committed before the data.  Run from the repository's root:  python3 -I runs/iso/iso.py
The CSV is cached outside the repo (ISO_CACHE)."""
import os, sys, hashlib, urllib.request, urllib.parse
import numpy as np
from scipy.stats import kstest, norm, rayleigh
URL = "https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch"
Q = ("SELECT TOP {n} objID, deVAB_r, deVPhi_r FROM PhotoObj WHERE type = 3 AND clean = 1 AND ra BETWEEN {a} AND {b} "
     "AND dec BETWEEN 0 AND 30 AND r BETWEEN 15 AND 20 AND deVAB_r BETWEEN 0.05 AND 0.98")
CACHE = os.environ.get("ISO_CACHE", "/tmp/iso-cache"); os.makedirs(CACHE, exist_ok=True)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
def get(n, a, b):
    path = os.path.join(CACHE, f"iso-{n}-{a}-{b}.csv")
    if not os.path.exists(path):
        u = URL + "?" + urllib.parse.urlencode({"cmd": Q.format(n=n, a=a, b=b), "format": "csv"})
        with urllib.request.urlopen(u, timeout=600) as r: data = r.read()
        open(path, "wb").write(data)
    return open(path, "rb").read()
def parse(raw):
    lines = raw.decode().splitlines(); i = next(k for k, l in enumerate(lines) if l.startswith("objID"))
    rows = [l.split(",") for l in lines[i + 1:] if l and not l.startswith("#")]
    return np.array([[float(r[1]), float(r[2])] for r in rows])
try:
    raw = get(200000, 150, 200); A = parse(raw); say("one call; sha256", hashlib.sha256(raw).hexdigest())
    if len(A) < 1000: raise ValueError("short")
except Exception as e:
    say(f"one call refused ({type(e).__name__}); slices"); parts = []
    for a in range(150, 200, 10):
        raw = get(40000, a, a + 10); parts.append(parse(raw)); say(f"slice {a}-{a+10}: sha256", hashlib.sha256(raw).hexdigest())
    A = np.vstack(parts)
q, phi = A[:, 0], np.radians(A[:, 1]); say("rows", len(A))
m = (1 - q) / (1 + q); e1, e2 = m * np.cos(2 * phi), m * np.sin(2 * phi)
keep = (e1 != 0) & (e2 != 0); say("dropped (e1 or e2 exactly 0):", int((~keep).sum())); e1, e2, m, phi = e1[keep], e2[keep], m[keep], phi[keep]
TURN = (np.tan(np.pi / 8), np.tan(3 * np.pi / 8)); SUM = (1 / 3, 3.0); LINE = (0.5, 2.0)
rel = lambda a, b: abs(a / b - 1)
v = {}
a2 = np.mod(2 * phi, 2 * np.pi) / (2 * np.pi); D0 = kstest(a2, "uniform").statistic
v["G0"] = D0 <= 0.01; say(f"G0: KS of 2phi vs uniform {D0:.5f}")
s = np.abs(e2 / e1); qs = np.percentile(s, [25, 50, 75])
v["G1"] = (rel(qs[0], TURN[0]) <= .02 and rel(qs[2], TURN[1]) <= .02 and min(rel(qs[0], SUM[0]), rel(qs[0], LINE[0])) > .12
           and min(rel(qs[2], SUM[1]), rel(qs[2], LINE[1])) > .12)
say(f"G1: |s| quartiles {qs[0]:.5f} {qs[2]:.5f}, median {qs[1]:.5f}; off turn {rel(qs[0],TURN[0]):.4f} {rel(qs[2],TURN[1]):.4f}")
Dn = kstest(e1, norm(e1.mean(), e1.std()).cdf).statistic
sig = np.sqrt((m ** 2).mean() / 2); Dr = kstest(m, rayleigh(scale=sig).cdf).statistic
v["G2"] = Dn >= 0.02 and Dr >= 0.05; say(f"G2: e1 vs normal KS {Dn:.4f}; |e| vs Rayleigh KS {Dr:.4f}")
rng = np.random.default_rng(1); e2s = e2[rng.permutation(len(e2))]
ss = np.abs(e2s / e1); qq = np.percentile(ss, [25, 50, 75])
d_iso = [rel(qs[0], TURN[0]), rel(qs[2], TURN[1])]; d_sh = [rel(qq[0], TURN[0]), rel(qq[2], TURN[1])]
v["G3"] = any(d_sh[k] > .01 and d_sh[k] > 3 * d_iso[k] for k in range(2))
say(f"G3: shuffled quartiles {qq[0]:.5f} {qq[2]:.5f}, median {qq[1]:.5f}; off turn {d_sh[0]:.4f} {d_sh[1]:.4f}")
w = 0.02; ed = np.arange(-1, 1 + w / 2, w); x = 0.5 * (ed[:-1] + ed[1:])
def fit(z):
    c, _ = np.histogram(z, ed); d = c / (len(z) * w); W = 1 / (np.maximum(c, 1) / (len(z) * w) ** 2)
    Amat = np.vstack([x ** k for k in range(5)]).T; M = Amat.T @ (Amat * W[:, None]); return np.linalg.solve(M, Amat.T @ (W * d)), np.sqrt(np.diag(np.linalg.inv(M)))
c, se = fit(np.log(s)); cs, _ = fit(np.log(ss))
v["G4"] = abs(c[1] / c[0]) <= .03 and rel(c[2] / c[0], -.5) <= .15 and rel(c[0], 1 / np.pi) <= .04
say(f"G4: per ln|s| c0 {c[0]:.5f} c1/c0 {c[1]/c[0]:+.5f} (se {se[1]/c[0]:.5f}) c2/c0 {c[2]/c[0]:+.5f} (se {se[2]/c[0]:.5f})")
say(f"   (shuffled, not a prediction: c0 {cs[0]:.5f} c2/c0 {cs[2]/cs[0]:+.5f})")
for k, ok in v.items(): say(f"{k}: {'not killed' if ok else 'KILLED'}")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w").write("\n".join(out) + "\n")
