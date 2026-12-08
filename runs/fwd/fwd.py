"""FWD run 1 (plans/fwd-plan.md): which fair weight, on measured LIGO strain. Predictions F1-F6 committed before the data.

Run from the repository's root:  python3 runs/fwd/fwd.py
Needs gwpy (GWOSC open data). Strain cached outside the repo (FWD_CACHE). Segment rule and whitening as LGO run 3.
"""
import os, hashlib
import numpy as np
from gwpy.timeseries import TimeSeries

DUR = 512
STARTS = [1245000000, 1255000000]
CACHE = os.environ.get("FWD_CACHE", "/tmp/fwd-cache"); os.makedirs(CACHE, exist_ok=True)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

def fetch(det, gps):
    path = os.path.join(CACHE, f"{det}-{gps}-{DUR}.hdf5")
    if os.path.exists(path):
        return TimeSeries.read(path)
    ts = TimeSeries.fetch_open_data(det, gps, gps + DUR, verbose=False)
    ts.write(path, overwrite=True)
    return ts

def white(ts):
    w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
    return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)

def iqr(x):
    a, b = np.percentile(x, [25, 75]); return b - a

def chart_fit(z):
    """Counts of z in bins of 0.02 over |z| < 1, per (total x width); weighted quartic fit. Returns c0..c4 and c1's SE."""
    w = 0.02; edges = np.arange(-1, 1 + w / 2, w); cnt, _ = np.histogram(z, edges)
    x = 0.5 * (edges[:-1] + edges[1:]); d = cnt / (len(z) * w); var = np.maximum(cnt, 1) / (len(z) * w) ** 2
    A = np.vstack([x ** k for k in range(5)]).T; W = 1 / var
    M = A.T @ (A * W[:, None]); c = np.linalg.solve(M, A.T @ (W * d)); cov = np.linalg.inv(M)
    return c, np.sqrt(np.diag(cov))

TURN = (np.tan(np.pi / 8), np.tan(3 * np.pi / 8)); SUM = (1 / 3, 3.0); LINE = (0.5, 2.0)
def rel(a, b): return abs(a / b - 1)

verdicts = {}
for S in STARTS:
    gps = None
    for k in range(40):
        g = S + 512 * k
        try:
            h, l = fetch("H1", g), fetch("L1", g)
        except Exception as e:
            say(f"  {g}: not available ({type(e).__name__})"); continue
        if np.isnan(h.value).any() or np.isnan(l.value).any() or len(h) != len(l):
            say(f"  {g}: gap or NaN"); continue
        gps = g; break
    if gps is None:
        say(f"segment from {S}: none found in 40 tries"); continue
    say(f"segment {gps}: H1 sha256 {hashlib.sha256(h.value.tobytes()).hexdigest()}")
    say(f"segment {gps}: L1 sha256 {hashlib.sha256(l.value.tobytes()).hexdigest()}")
    H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
    r = np.abs(L / H); P = (H[0::2] ** 2 + H[1::2] ** 2) / (L[0::2] ** 2 + L[1::2] ** 2)
    say(f"  samples {n}, pairs {n // 2}")
    v = {}
    qr = np.percentile(r, [25, 50, 75]); qp = np.percentile(P, [25, 50, 75])
    say(f"  |r| quartiles {qr[0]:.5f} {qr[2]:.5f} (turn {TURN[0]:.5f} {TURN[1]:.5f}); median {qr[1]:.5f}")
    say(f"  P quartiles {qp[0]:.5f} {qp[2]:.5f} (sum share 0.33333 3.00000); median {qp[1]:.5f}")
    v["F1"] = (rel(qr[0], TURN[0]) <= .05 and rel(qr[2], TURN[1]) <= .05 and
               min(rel(qr[0], SUM[0]), rel(qr[0], LINE[0])) > .12 and min(rel(qr[2], SUM[1]), rel(qr[2], LINE[1])) > .12)
    say(f"  F1: off turn {rel(qr[0],TURN[0]):.4f} {rel(qr[2],TURN[1]):.4f}; off sum {rel(qr[0],SUM[0]):.4f} {rel(qr[2],SUM[1]):.4f}; off line {rel(qr[0],LINE[0]):.4f} {rel(qr[2],LINE[1]):.4f}")
    v["F2"] = (rel(qp[0], SUM[0]) <= .05 and rel(qp[2], SUM[1]) <= .05 and
               min(rel(qp[0], TURN[0]), rel(qp[0], LINE[0])) > .12 and min(rel(qp[2], TURN[1]), rel(qp[2], LINE[1])) > .12)
    say(f"  F2: off sum {rel(qp[0],SUM[0]):.4f} {rel(qp[2],SUM[1]):.4f}; off turn {rel(qp[0],TURN[0]):.4f} {rel(qp[2],TURN[1]):.4f}; off line {rel(qp[0],LINE[0]):.4f} {rel(qp[2],LINE[1]):.4f}")
    v["F3"] = rel(qr[1], 1) <= .02 and rel(qp[1], 1) <= .02
    cx, sx = chart_fit(np.log(r)); cy, sy = chart_fit(np.log(P))
    say(f"  per ln|r|: c0 {cx[0]:.5f} c1/c0 {cx[1]/cx[0]:+.5f} (se {sx[1]/cx[0]:.5f}) c2/c0 {cx[2]/cx[0]:+.5f} (se {sx[2]/cx[0]:.5f})")
    say(f"  per ln P : c0 {cy[0]:.5f} c1/c0 {cy[1]/cy[0]:+.5f} (se {sy[1]/cy[0]:.5f}) c2/c0 {cy[2]/cy[0]:+.5f} (se {sy[2]/cy[0]:.5f})")
    v["F4"] = abs(cx[1] / cx[0]) <= .03 and abs(cy[1] / cy[0]) <= .03
    v["F5"] = rel(cx[2] / cx[0], -.5) <= .15 and rel(cy[2] / cy[0], -.25) <= .15
    v["F6"] = rel(cx[0], 1 / np.pi) <= .04 and rel(cy[0], .25) <= .04
    for k_, ok in v.items(): say(f"  {k_}: {'not killed' if ok else 'KILLED'}")
    verdicts[gps] = v

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
