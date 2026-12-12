# PQU run 1: the slope of a polarization, s = U/Q = tan 2psi, on NVSS (VizieR VIII/65).
# Usage: python3 -I runs/pqu/pqu.py PATH/TO/nvss.dat.gz   (the file is not committed; its sha256 is in the plan)
# The arm is s = tan 2psi, as the plan defines it (U/Q with P cancelled; P = 0 rows keep their angle).
# Predictions G0-G5 are in plans/pqu-plan.md, written before this file read a row. Output: runs/pqu/run1.txt.
import gzip, hashlib, os, sys
import numpy as np
from scipy.stats import kstest, rayleigh

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

path = sys.argv[1]
say("file:", os.path.basename(path), "sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())

# Fixed-width columns from the ReadMe (bytes are 1-based, inclusive): polFlux 136-141, polPA 143-147, e_polFlux 149-153.
P, PA, EP = [], [], []
nrows = 0
with gzip.open(path, "rt", encoding="ascii", errors="replace") as f:
    for line in f:
        nrows += 1
        a, b, c = line[135:141].strip(), line[142:147].strip(), line[148:153].strip()
        if a and b and c:
            P.append(float(a)); PA.append(float(b)); EP.append(float(c))
P, PA, EP = np.array(P), np.array(PA), np.array(EP)
say("rows in the file:", nrows, "| with polFlux, polPA and e_polFlux given:", len(P))
say("of those, polFlux < 0:", int((P < 0).sum()), "| polFlux = 0:", int((P == 0).sum()), "| e_polFlux <= 0:", int((EP <= 0).sum()))

# Drop 2psi exactly at 0, +-90 or 180 degrees: psi at 0, +-45 or +-90 (s = 0 or undefined). polPA is given to 0.1 deg.
bad = np.isin(np.round(PA, 1), [0.0, 45.0, -45.0, 90.0, -90.0])
say("dropped (2psi exactly at 0, +-90 or 180 deg):", int(bad.sum()))
P, PA, EP = P[~bad], PA[~bad], EP[~bad]
psi2 = np.deg2rad(2 * PA)
Q, U = P * np.cos(psi2), P * np.sin(psi2)
snr = P / np.where(EP > 0, EP, np.nan)
say("N =", len(P), "| P/sigma_P < 3:", int((snr < 3).sum()), "| >= 3:", int((snr >= 3).sum()),
    "| sigma_P not positive (in the whole only):", int(np.isnan(snr).sum()))

TURN = (np.tan(np.pi / 8), np.tan(3 * np.pi / 8)); SUM = (1 / 3, 3.0); LINE = (0.5, 2.0)
rel = lambda a, b: abs(a / b - 1)
def iqr(x): q = np.percentile(x, [25, 75]); return q[1] - q[0]
w = 0.02; ed = np.arange(-1, 1 + w / 2, w); xc = 0.5 * (ed[:-1] + ed[1:])
def fit(z):  # as FWD and ISO: density of x = ln|s| in bins 0.02 over |x| < 1, weighted quartic
    c, _ = np.histogram(z, ed); d = c / (len(z) * w); W = 1 / (np.maximum(c, 1) / (len(z) * w) ** 2)
    A = np.vstack([xc ** k for k in range(5)]).T; M = A.T @ (A * W[:, None])
    return np.linalg.solve(M, A.T @ (W * d)), np.sqrt(np.diag(np.linalg.inv(M)))

def score(name, sel):
    say(f"\n== {name}: N = {int(sel.sum())}")
    q, u, p, ang = Q[sel], U[sel], P[sel], psi2[sel]
    v = {}
    D0 = kstest(np.mod(ang, 2 * np.pi) / (2 * np.pi), "uniform").statistic
    v["G0"] = D0 <= 0.01; say(f"G0: KS of 2psi vs uniform {D0:.5f}")
    s = np.tan(ang); a = np.abs(s); qs = np.percentile(a, [25, 50, 75])
    v["G1"] = (rel(qs[0], TURN[0]) <= .02 and rel(qs[2], TURN[1]) <= .02 and rel(qs[1], 1) <= .02
               and min(rel(qs[0], SUM[0]), rel(qs[0], LINE[0])) > .12 and min(rel(qs[2], SUM[1]), rel(qs[2], LINE[1])) > .12)
    say(f"G1: |s| quartiles {qs[0]:.5f} {qs[2]:.5f}, median {qs[1]:.5f}; off turn {rel(qs[0],TURN[0]):.4f} "
        f"{rel(qs[2],TURN[1]):.4f}, median off 1 {rel(qs[1],1):.4f}; nearest other (lower, upper) "
        f"{min(rel(qs[0],SUM[0]),rel(qs[0],LINE[0])):.4f} {min(rel(qs[2],SUM[1]),rel(qs[2],LINE[1])):.4f}")
    m = np.abs(p); Dr = kstest(m, rayleigh(scale=np.sqrt((m ** 2).mean() / 2)).cdf).statistic
    v["G2"] = Dr >= 0.05; say(f"G2: P vs Rayleigh of its own second moment KS {Dr:.4f}")
    us = u[np.random.default_rng(1).permutation(len(u))]; ok = (q != 0) & (us != 0)
    qq = np.percentile(np.abs(us[ok] / q[ok]), [25, 50, 75])
    say(f"   (shuffle pairs dropped, Q or the paired U exactly 0: {int((~ok).sum())})")
    d_arm = [rel(qs[0], TURN[0]), rel(qs[2], TURN[1])]; d_sh = [rel(qq[0], TURN[0]), rel(qq[2], TURN[1])]
    v["G3"] = any(d_sh[k] > .05 and d_sh[k] > 3 * d_arm[k] for k in range(2))
    say(f"G3: shuffled quartiles {qq[0]:.5f} {qq[2]:.5f}, median {qq[1]:.5f}; off turn {d_sh[0]:.4f} {d_sh[1]:.4f}")
    c, se = fit(np.log(a))
    v["G4"] = abs(c[1] / c[0]) <= .03 and rel(c[2] / c[0], -.5) <= .15 and rel(c[0], 1 / np.pi) <= .04
    say(f"G4: per ln|s| c0 {c[0]:.5f} (1/pi {1/np.pi:.5f}) c1/c0 {c[1]/c[0]:+.5f} (se {se[1]/c[0]:.5f}) "
        f"c2/c0 {c[2]/c[0]:+.5f} (se {se[2]/c[0]:.5f})")
    N = len(s); nl = min(10000, N // 100); ns = nl // 100
    if ns >= 1:
        b1 = s[:N // ns * ns].reshape(-1, ns); b2 = s[:N // nl * nl].reshape(-1, nl)
        rm = iqr(b2.mean(1)) / iqr(b1.mean(1)); rd = iqr(np.median(b1, 1)) / iqr(np.median(b2, 1))
        v["G5"] = 0.5 <= rm <= 2 and 7 <= rd <= 15
        say(f"G5: n_L {nl}, n_S {ns}; means' IQR ratio (large/small) {rm:.3f}; medians' shrink (small/large) {rd:.3f}"
            + ("" if N >= 50000 else "  [N below the presim's 5e4: reported, bands not simulated here]"))
        say(f"   (not a prediction: running mean of s at N/4, N/2, N: {s[:N//4].mean():+.3f} {s[:N//2].mean():+.3f} "
            f"{s.mean():+.3f}; running median {np.median(s[:N//4]):+.4f} {np.median(s[:N//2]):+.4f} {np.median(s):+.4f})")
    for k, ok in v.items(): say(f"{k}: {'not killed' if ok else 'KILLED'}")
    return v

V = {"whole": score("the whole", np.ones(len(P), bool)),
     "low": score("P/sigma_P < 3", snr < 3), "high": score("P/sigma_P >= 3", snr >= 3)}
say("\nG0 over the whole and both bins:", "not killed" if all(V[k]["G0"] for k in V) else "KILLED")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w").write("\n".join(out) + "\n")
