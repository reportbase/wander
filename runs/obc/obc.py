"""OBC run 1 (plans/obc-plan.md): the one-bit correlator (Van Vleck's arcsine law on signs) against the same correlation
by sweeps (the quartiles of x/y found by moving a pivot on comparison bits, no division, no pi, no trigonometric call),
both scored against the full-resolution Pearson correlation of LIGO H1, whitened and band-passed 40-400 Hz, at lags
1 to 32 samples. Predictions O1-O3 and kills KO1-KO3 committed before this script.

Run from the repository's root:  python3 runs/obc/obc.py
"""
import ast, os, math, hashlib, time
import numpy as np
from scipy.signal import butter, filtfilt
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(HERE, "..", "fdd", "fdd.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("fetch", "white")]
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512; GPS = 1243394048; FS = 4096; TOL = 0.01
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR)
exec(compile(ast.unparse(ast.Module(body=keep, type_ignores=[])), "fdd.py", "exec"), G)

say("OBC run 1: the one-bit correlator, and the same correlation by sweeps (plans/obc-plan.md)")
h = G["fetch"]("H1", GPS); say(f"H1 GPS {GPS}: sha256 {hashlib.sha256(h.value.tobytes()).hexdigest()}")
w = np.asarray(G["white"](h), dtype=float)
bb, aa = butter(4, [40 / (FS / 2), 400 / (FS / 2)], btype="band"); u = filtfilt(bb, aa, w)
say(f"{len(u)} samples, whitened, band-passed 40-400 Hz (4th-order Butterworth, forward and back)")

def pivot(x, y, p, steps=60):
    """The pivot m where the share of bits (x - m*y)*y < 0, i.e. x/y < m, crosses p: bisection, each step one pass of bits."""
    lo, hi = -1.0, 1.0
    while np.mean((x - lo * y) * y < 0) > p: lo *= 2
    while np.mean((x - hi * y) * y < 0) < p: hi *= 2
    for _ in range(steps):
        m = 0.5 * (lo + hi)
        if np.mean((x - m * y) * y < 0) < p: lo = m
        else: hi = m
    return 0.5 * (lo + hi)

rows = []; sgn = np.sign(u)
say(f"\n{'lag':>3} {'ms':>5} {'rho full':>9} {'rho V':>9} {'V err':>8} {'rho S':>9} {'S err':>8} {'S - V':>8}")
for k in range(1, 33):
    x, y = u[k:], u[:-k]
    rho = float(np.corrcoef(x, y)[0, 1])
    r = float(np.mean(sgn[k:] * sgn[:-k])); rV = math.sin(math.pi * r / 2)
    q1, q2, q3 = (pivot(x, y, p) for p in (0.25, 0.5, 0.75))
    a, b = q2, (q3 - q1) / 2; rS = a / math.sqrt(a * a + b * b)
    rows.append((k, rho, rV, rS))
    say(f"{k:3d} {1000 * k / FS:5.2f} {rho:9.5f} {rV:9.5f} {rV - rho:+8.5f} {rS:9.5f} {rS - rho:+8.5f} {rS - rV:+8.5f}")
R = np.array(rows); eV = R[:, 2] - R[:, 1]; eS = R[:, 3] - R[:, 1]; dSV = R[:, 3] - R[:, 2]
say(f"\nrho covers {R[:, 1].min():.4f} to {R[:, 1].max():.4f}")
say(f"V: largest error {np.abs(eV).max():.5f} (lag {int(R[np.abs(eV).argmax(), 0])}), rms {np.sqrt((eV ** 2).mean()):.5f}")
say(f"S: largest error {np.abs(eS).max():.5f} (lag {int(R[np.abs(eS).argmax(), 0])}), rms {np.sqrt((eS ** 2).mean()):.5f}")
say(f"S - V: largest {np.abs(dSV).max():.5f}")
say("Calls: V one sine a lag (pi in it); S no transcendental call and no pi, one root a lag, 3 x (60 + bracketing) passes of bits")
say("Bits: V one a sample at each end (a one-bit sampler); S both values at the comparator (no one-bit sampler)")
kills = {"KO1": bool((np.abs(eV) > TOL).any()), "KO2": bool((np.abs(eS) > TOL).any()), "KO3": bool((np.abs(dSV) > TOL).any())}
say("\nKills: " + ", ".join(f"{k} {'KILLED' if v else 'not killed'}" for k, v in kills.items()))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
