"""ISO run 3 (plans/iso-plan.md): KiDS-450 patches G12, G15, G23, GS, each scored alone. As run 2, per patch; from run 2: KiDS-450 G9 lensfit shapes, PSF-corrected. Predictions G0-G4 committed before the data.
Run from the repository's root:  python3 -I runs/iso/iso2.py   (rows cached outside the repo, ISO_CACHE)"""
import os, re, hashlib, urllib.request
import numpy as np
from scipy.stats import kstest, norm, rayleigh
import sys
PATCH = sys.argv[1]; URL = f"https://kids.strw.leidenuniv.nl/DR3/KiDS_DR3.1_{PATCH}_ugri_shear.fits"; NROWS = 600000
CACHE = os.environ.get("ISO_CACHE", "/tmp/iso-cache"); os.makedirs(CACHE, exist_ok=True)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
def rng_get(a, b, path):
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"Range": f"bytes={a}-{b}"})
        with urllib.request.urlopen(req, timeout=1800) as r: data = r.read()
        open(path, "wb").write(data)
    return open(path, "rb").read()
hdr = rng_get(0, 57599, os.path.join(CACHE, f"kids-{PATCH}-head.bin"))
cards = [hdr[i:i + 80].decode("ascii", "replace") for i in range(0, len(hdr), 80)]
ends = [i for i, c in enumerate(cards) if c.startswith("END")]
start = -(-(ends[1] + 1) * 80 // 2880) * 2880
ext = cards[ends[0] + 1: ends[1]]
def kw(k): return next(c for c in ext if c.startswith(k.ljust(8) + "="))[10:].split("/")[0].strip().strip("'").strip()
width, nrow, nf = int(kw("NAXIS1")), int(kw("NAXIS2")), int(kw("TFIELDS"))
SZ = {"E": 4, "D": 8, "J": 4, "K": 8, "I": 2, "B": 1, "L": 1, "A": 1}; DT = {"E": ">f4", "D": ">f8", "J": ">i4", "K": ">i8", "I": ">i2", "B": "u1", "L": "u1"}
cols, off = {}, 0
for k in range(1, nf + 1):
    name, form = kw(f"TTYPE{k}"), kw(f"TFORM{k}"); m = re.match(r"(\d*)([A-Z])", form); rep = int(m.group(1) or 1); t = m.group(2)
    cols[name] = (off, t, rep); off += SZ[t] * rep
assert off == width, (off, width)
NROWS = min(NROWS, nrow); say(f"patch {PATCH}"); say(f"table: {nrow} rows of {width} bytes, data from byte {start}")
rows = rng_get(start, start + NROWS * width - 1, os.path.join(CACHE, f"kids-{PATCH}-rows-{NROWS}.bin"))
assert len(rows) == NROWS * width
say("rows fetched", NROWS, "sha256", hashlib.sha256(rows).hexdigest())
R = np.frombuffer(rows, dtype=np.uint8).reshape(NROWS, width)
def col(n):
    o, t, rep = cols[n]; return R[:, o:o + SZ[t]].copy().view(DT[t]).ravel().astype(np.float64)
e1, e2, wt, fc = col("e1"), col("e2"), col("weight"), col("fitclass")
keep = (wt > 0) & (fc == 0); say("kept weight > 0 and fitclass = 0:", int(keep.sum()))
e1, e2 = e1[keep], e2[keep]; nz = (e1 != 0) & (e2 != 0); say("dropped (e1 or e2 exactly 0):", int((~nz).sum())); e1, e2 = e1[nz], e2[nz]
m = np.hypot(e1, e2); phi2 = np.arctan2(e2, e1)
TURN = (np.tan(np.pi / 8), np.tan(3 * np.pi / 8)); SUM = (1 / 3, 3.0); LINE = (0.5, 2.0)
rel = lambda a, b: abs(a / b - 1); v = {}
D0 = kstest(np.mod(phi2, 2 * np.pi) / (2 * np.pi), "uniform").statistic; v["G0"] = D0 <= 0.01; say(f"G0: KS of 2phi vs uniform {D0:.5f}")
s = np.abs(e2 / e1); qs = np.percentile(s, [25, 50, 75])
v["G1"] = (rel(qs[0], TURN[0]) <= .02 and rel(qs[2], TURN[1]) <= .02 and min(rel(qs[0], SUM[0]), rel(qs[0], LINE[0])) > .12
           and min(rel(qs[2], SUM[1]), rel(qs[2], LINE[1])) > .12)
say(f"G1: |s| quartiles {qs[0]:.5f} {qs[2]:.5f}, median {qs[1]:.5f}; off turn {rel(qs[0],TURN[0]):.4f} {rel(qs[2],TURN[1]):.4f}")
Dn = kstest(e1, norm(e1.mean(), e1.std()).cdf).statistic; Dr = kstest(m, rayleigh(scale=np.sqrt((m ** 2).mean() / 2)).cdf).statistic
v["G2"] = Dn >= 0.02 and Dr >= 0.05; say(f"G2: e1 vs normal KS {Dn:.4f}; |e| vs Rayleigh KS {Dr:.4f}")
e2s = e2[np.random.default_rng(1).permutation(len(e2))]; ss = np.abs(e2s / e1); qq = np.percentile(ss, [25, 50, 75])
d_iso = [rel(qs[0], TURN[0]), rel(qs[2], TURN[1])]; d_sh = [rel(qq[0], TURN[0]), rel(qq[2], TURN[1])]
v["G3"] = any(d_sh[k] > .01 and d_sh[k] > 3 * d_iso[k] for k in range(2))
say(f"G3: shuffled quartiles {qq[0]:.5f} {qq[2]:.5f}, median {qq[1]:.5f}; off turn {d_sh[0]:.4f} {d_sh[1]:.4f}")
w = 0.02; ed = np.arange(-1, 1 + w / 2, w); x = 0.5 * (ed[:-1] + ed[1:])
def fit(z):
    c, _ = np.histogram(z, ed); d = c / (len(z) * w); W = 1 / (np.maximum(c, 1) / (len(z) * w) ** 2)
    A = np.vstack([x ** k for k in range(5)]).T; M = A.T @ (A * W[:, None]); return np.linalg.solve(M, A.T @ (W * d)), np.sqrt(np.diag(np.linalg.inv(M)))
c, se = fit(np.log(s)); cs, _ = fit(np.log(ss))
v["G4"] = abs(c[1] / c[0]) <= .03 and rel(c[2] / c[0], -.5) <= .15 and rel(c[0], 1 / np.pi) <= .04
say(f"G4: per ln|s| c0 {c[0]:.5f} c1/c0 {c[1]/c[0]:+.5f} (se {se[1]/c[0]:.5f}) c2/c0 {c[2]/c[0]:+.5f} (se {se[2]/c[0]:.5f})")
say(f"   (shuffled, not a prediction: c0 {cs[0]:.5f} c2/c0 {cs[2]/cs[0]:+.5f})")
for k, ok in v.items(): say(f"{k}: {'not killed' if ok else 'KILLED'}")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"run3-{PATCH}.txt"), "w").write("\n".join(out) + "\n")
