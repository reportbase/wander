# PQU run 1, post hoc (written after run1.txt was read; not predictions). Usage: python3 -I runs/pqu/posthoc.py nvss.dat.gz
# (a) where the angle departs: the share of |s| < 1 (2psi within 45 deg of the Q axis) and psi folded mod 90 deg.
# (b) whether the catalogue's 0.1 deg rounding of psi alone gives G5's numbers: uniform psi rounded to 0.1 deg, the same drops.
import gzip, os, sys
import numpy as np
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
PA, P, EP = [], [], []
with gzip.open(sys.argv[1], "rt", encoding="ascii", errors="replace") as f:
    for line in f:
        a, b, c = line[135:141].strip(), line[142:147].strip(), line[148:153].strip()
        if a and b and c: P.append(float(a)); PA.append(float(b)); EP.append(float(c))
PA, P, EP = np.array(PA), np.array(P), np.array(EP)
keep = ~np.isin(np.round(PA, 1), [0.0, 45.0, -45.0, 90.0, -90.0]); PA, P, EP = PA[keep], P[keep], EP[keep]
snr = P / EP; N = len(PA)
def iqr(x): q = np.percentile(x, [25, 75]); return q[1] - q[0]
for name, sel in (("whole", np.ones(N, bool)), ("P/sigma<3", snr < 3), ("P/sigma>=3", snr >= 3)):
    s = np.tan(np.deg2rad(2 * PA[sel])); n = len(s)
    f = np.mean(np.abs(s) < 1); say(f"(a) {name}: share |s| < 1 = {f:.4f} (turn 0.5; sampling sd {0.5/np.sqrt(n):.4f})")
    h, _ = np.histogram(np.mod(PA[sel], 90), np.arange(0, 90.01, 7.5)); say("    psi mod 90 deg in 7.5-deg bins, ratio to even:", " ".join(f"{x:.3f}" for x in h / h.mean()))
say(f"    largest |s| in the catalogue: {np.abs(np.tan(np.deg2rad(2*PA))).max():.1f} (psi 44.9 deg -> tan 89.8 deg = {np.tan(np.deg2rad(89.8)):.1f})")
rng = np.random.default_rng(2)
for n_ in (N, int((snr >= 3).sum())):
    rm, rd = [], []
    for t in range(40):
        ps = np.round(rng.uniform(-90, 90, n_), 1); ps = ps[~np.isin(ps, [0.0, 45.0, -45.0, 90.0, -90.0])]
        s = np.tan(np.deg2rad(2 * ps)); M = len(s); nl = min(10000, M // 100); ns = nl // 100
        b1 = s[:M // ns * ns].reshape(-1, ns); b2 = s[:M // nl * nl].reshape(-1, nl)
        rm.append(iqr(b2.mean(1)) / iqr(b1.mean(1))); rd.append(iqr(np.median(b1, 1)) / iqr(np.median(b2, 1)))
    say(f"(b) uniform psi rounded to 0.1 deg, N {n_}, 40 trials: means' IQR ratio median {np.median(rm):.3f} "
        f"[{min(rm):.3f}, {max(rm):.3f}]; medians' shrink median {np.median(rd):.3f} [{min(rd):.3f}, {max(rd):.3f}]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "posthoc1.txt"), "w").write("\n".join(out) + "\n")
