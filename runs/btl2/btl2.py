"""BTL run 2 (plans/btl2-plan.md): K slots a cycle, closed into a loop. Predictions M1-M6 and kill KB2 committed before
this script (PR 1099); the predicted numbers are runs/btl2/predict.txt's.

Run from the repository's root:  python3 runs/btl2/btl2.py
The data are BIT run 1's: its loaders ligo() and kids() and its edge lay lay(K) are taken from runs/bit/bit.py unchanged
(by name), as BTL run 1 took the loaders. Cached outside the repo (BIT_CACHE).
"""
import ast, os, re, math, hashlib, urllib.request, bisect
import numpy as np
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "bit", "bit.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids", "lay")]
assert len(keep) == 3
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
exec(compile(ast.Module(body=keep, type_ignores=[]), "bit.py", "exec"), G)

SEED = 20261214
LN10 = math.log(10.0)
PI = math.pi
SIG = 0.2
TAU = PI / (2 * (4 * SIG ** 2 / PI))       # run 1's tau, 30.8425
SEG = 3000
JUMPS = [sg * size for _ in range(6) for size in (1, 5, 10) for sg in (+1, -1)]

# ---------------------------------------------------------------- the tables, fixed beforehand (layout, not per cycle)
mp.mp.dps = 25
fY = lambda y: 1 / (mp.pi * mp.cosh(y))
FY = lambda y: 2 / mp.pi * mp.atan(mp.e ** y)
def table(K, kind):
    """q_j (ln-steps per unit gain) and the gain gamma giving tau, as predict.py."""
    ed = [-mp.inf] + [mp.log(mp.tan(j * mp.pi / (2 * K))) for j in range(1, K)] + [mp.inf]
    g = (lambda y: mp.tanh(y)) if kind == "score" else (lambda y: y)
    q = []
    for a, b in zip(ed, ed[1:]):
        p = FY(b) - FY(a)
        q.append(mp.quad(lambda y: g(y) * fY(y), [a, 0, b] if a < 0 < b else [a, b]) / p)
    drift = lambda e: sum(qj * (FY(b + e) - FY(a + e)) for qj, a, b in zip(q, ed, ed[1:]))
    bslope = -mp.diff(drift, 0)
    gam = 1 / (TAU * bslope)
    return [float(gam * x) for x in q]

READERS = [("1-bit", "score", 2)] + [(f"score K={K}", "score", K) for K in (4, 8, 16)] + \
          [(f"log K={K}", "log", K) for K in (4, 8, 16)]
PRED = {   # predict.txt: steady RMS; recovery at 1, 5, 10 decades
    "1-bit": (0.2000, (87.0, 270.5, 496.6)),
    "score K=4": (0.18478, (82.14, 234.7, 422.0)), "score K=8": (0.18123, (81.86, 228.8, 408.6)),
    "score K=16": (0.18035, (81.85, 227.5, 405.6)),
    "log K=4": (0.18779, (80.28, 222.4, 396.6)), "log K=8": (0.19139, (76.85, 186.9, 320.3)),
    "log K=16": (0.1951, (75.73, 165.3, 271.9)),
    "rational": (0.18006, (82, 227, 405)), "log filter": (0.2000, (75.36, 125.0, 146.4)),
}

class Slots:
    """A K-slot reader: edges tan(j pi/2K) laid with no transcendental call (BIT's lay); steps exp(q_j) computed once.
    Per cycle: one division x/H, a bisection among K - 1 edges, one multiplication; state K/2 signed counts."""
    def __init__(self, K, kind):
        self.K = K
        self.edges, _ = G["lay"](K)
        self.steps = table(K, kind)                         # ln-steps, odd: steps[K-1-j] = -steps[j]
        self.mult = [math.exp(v) for v in self.steps]       # once, at layout
        self.pair = [min(j, K - 1 - j) for j in range(K)]
        self.sign = [1 if j >= K // 2 else -1 for j in range(K)]

def run_slots(R, xs, H0):
    edges, mult, pair, sign = R.edges, R.mult, R.pair, R.sign
    H = H0; k = [0] * (R.K // 2); hold = np.empty(len(xs)); bis = bisect.bisect_right
    for i, x in enumerate(xs):
        j = bis(edges, x / H)
        H *= mult[j]; k[pair[j]] += sign[j]
        hold[i] = H
    return hold, k

# ---------------------------------------------------------------- Track 1: the L4 fix, blocks of n = 1000
def track1(s, m, rng):
    n = 1000; B = len(s) // n
    S = s[:B * n].reshape(B, n)
    lv = rng.uniform(-5, 5, B) * LN10
    V = np.exp(lv); X = V[:, None] * S; tgt = lv + math.log(m)
    e2 = np.log(X).mean(axis=1) - tgt
    H = V * m
    for k in range(1, n + 1):
        x = X[:, k - 1]; eta = 2.0 / (k + 10)
        q = x * x; h = H * H; r = (q - h) / (q + h)
        H = H * (1 + eta * r / 2) / (1 - eta * r / 2)
    e4 = np.log(H) - tgt
    rms = lambda e: float(np.sqrt(np.mean(e ** 2)))
    return dict(B=B, A2=rms(e2), A4=rms(e4), big=int(np.sum(np.abs(e4) > 0.3)), worst=float(np.max(np.abs(e4))))

# ---------------------------------------------------------------- Track 2: the loop, V* jumping
def track2(s, m, slots):
    N = (len(JUMPS) + 1) * SEG; assert len(s) >= N
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)])
    lv = np.repeat(dec * LN10, SEG); x = np.exp(lv) * s[:N]; tgt = lv + math.log(m)
    xs = [float(v) for v in x]
    E, extra = {}, {}
    for name, R in slots.items():
        hold, k = run_slots(R, xs, m)
        E[name] = np.log(hold) - tgt
        flo = math.log(m) + sum(c * R.steps[R.K - 1 - p] for p, c in enumerate(k))   # counts to the hold
        extra[name] = (abs(flo - math.log(hold[-1])), k)
    # rational score, gain eta = 2/tau; log filter, gain 1/tau
    eta, g = 2 / TAU, 1 / TAU
    Rr = m; L = math.log(m); er = np.empty(N); el = np.empty(N); lx = np.log(x)
    for i in range(N):
        xi = xs[i]; q = xi * xi; h = Rr * Rr; r = (q - h) / (q + h); Rr = Rr * (1 + eta * r / 2) / (1 - eta * r / 2)
        L += g * (lx[i] - L); er[i] = Rr; el[i] = L
    E["rational"] = np.log(er) - tgt; E["log filter"] = el - tgt
    res = {}
    for name, e in E.items():
        steady = []; rec = {1: [], 5: [], 10: []}
        for j, J in enumerate(JUMPS):
            st = (j + 1) * SEG; seg = e[st: st + SEG]
            steady.append(seg[1000:3000])
            hit = np.nonzero(np.abs(seg) < SIG)[0]
            rec[abs(J)].append(int(hit[0]) + 1 if len(hit) else SEG + 1)
        res[name] = (float(np.sqrt(np.mean(np.concatenate(steady) ** 2))),
                     tuple(float(np.median(rec[d])) for d in (1, 5, 10)))
    return res, extra

# ---------------------------------------------------------------- counts, scalar, instrumented
COUNT = {"sqrt": 0, "calls": 0}
TRANS = ["sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh", "tanh", "exp", "expm1", "log", "log1p",
         "log2", "log10", "pow"]
def instrument(on, saved={}):
    if on:
        saved["sqrt"] = math.sqrt
        def sq(x, _f=saved["sqrt"]): COUNT["sqrt"] += 1; return _f(x)
        math.sqrt = sq
        for nm in TRANS:
            f = getattr(math, nm); saved[nm] = f
            def w(*a, _f=f): COUNT["calls"] += 1; return _f(*a)
            setattr(math, nm, w)
    else:
        math.sqrt = saved["sqrt"]
        for nm in TRANS: setattr(math, nm, saved[nm])

def count_cycle(R, xs, m):
    COUNT["sqrt"] = COUNT["calls"] = 0; instrument(True)
    try: run_slots(R, xs, m)
    finally: instrument(False)
    return COUNT["calls"] / len(xs), COUNT["sqrt"] / len(xs)

# ---------------------------------------------------------------- the run
say("BTL run 2: K slots a cycle, closed into a loop (plans/btl2-plan.md)")
say(f"tau = {TAU:.4f} for every reader; jumps (decades) {JUMPS[:6]} x 6, {SEG} cycles apart; seed {SEED}")
COUNT["sqrt"] = COUNT["calls"] = 0; instrument(True)
try: lays = {K: G["lay"](K) for K in (2, 4, 8, 16)}
finally: instrument(False)
say(f"the lays, K = 2, 4, 8, 16: {COUNT['sqrt']} square roots, {COUNT['calls']} transcendental calls in all (layout only)")
slots = {name: Slots(K, kind) for name, kind, K in READERS}
for name, R in slots.items():
    dev = max(abs(e - math.tan((j + 1) * PI / (2 * R.K))) for j, e in enumerate(R.edges))
    say(f"  {name:10s} outer step {R.steps[-1]:.5f} a cycle; edges off tan(j pi/2K) by at most {dev:.1e}")
say("")
verdict = {}
def mark(code, stream, ok):
    verdict.setdefault(code, {})[stream] = ok
    return "holds" if ok else "KILLED"

for stream, loader in (("LIGO", G["ligo"]), ("KiDS", G["kids"])):
    s = loader(); m = float(np.median(s))
    say(f"{stream}: {len(s)} slopes, median m = {m:.5f}")
    rng = np.random.default_rng(SEED); sh = s[rng.permutation(len(s))]
    t1 = track1(sh, m, np.random.default_rng(SEED + 1))
    r4 = t1["A4"] / t1["A2"]
    say(f"  Track 1 ({t1['B']} blocks of 1000): A2 log mean {t1['A2']:.4f}; A4' rational score, eta = 2/(n + 10), "
        f"{t1['A4']:.4f}; A4'/A2 = {r4:.3f} (0.85-0.95, 0.900 predicted); blocks with |e| > 0.3: {t1['big']} "
        f"(worst {t1['worst']:.3f})")
    say(f"    M1  {mark('M1', stream, 0.85 <= r4 <= 0.95 and t1['big'] == 0)}")
    for label, data in (("shuffled", sh), ("time order", s)):
        if label == "time order" and stream != "LIGO": continue
        t2, extra = track2(data, m, slots)
        say(f"  Track 2 ({label}): steady RMS (cycles 1000-3000 after each jump), median recovery to |e| < {SIG} "
            f"at 1, 5, 10 decades" + ("" if label == "shuffled" else "; reported, no prediction"))
        bad2, bad4 = [], []
        for name, (r, rec) in t2.items():
            pr, prec = PRED[name]
            say(f"    {name:10s} steady {r:.4f} ({r / pr:.3f} of {pr:.4f})   recovery {rec[0]:6.1f} {rec[1]:6.1f} "
                f"{rec[2]:6.1f}  (predicted {prec[0]:.0f}, {prec[1]:.0f}, {prec[2]:.0f}; ratios "
                + ", ".join(f"{a / b:.3f}" for a, b in zip(rec, prec)) + ")")
            if abs(r / pr - 1) > 0.10: bad2.append(f"{name} {r / pr:.3f}")
            bad4 += [f"{name} {d} dec {a:.0f}/{b:.0f}" for d, a, b in zip((1, 5, 10), rec, prec) if abs(a / b - 1) > 0.20]
        for name, (dd, k) in extra.items():
            say(f"    {name:10s} counts at the end {k}; counts to the hold against the float: {dd:.1e}")
        if label != "shuffled": continue
        say(f"    M2 (rest within 10%): {'all' if not bad2 else 'outside: ' + '; '.join(bad2)}  "
            f"{mark('M2', stream, not bad2)}")
        sc = [t2[f"score K={K}"][0] for K in (4, 8, 16)]; ra = t2["rational"][0]
        ok3 = sc[0] > sc[1] > sc[2] and abs(sc[2] / ra - 1) <= 0.03
        say(f"    M3 (score falls with K; K=16 within 3% of rational): {sc[0]:.4f} > {sc[1]:.4f} > {sc[2]:.4f}; "
            f"K=16/rational {sc[2] / ra:.3f}  {mark('M3', stream, ok3)}")
        say(f"    M4 (recovery within 20%): {'all' if not bad4 else 'outside: ' + '; '.join(bad4)}  "
            f"{mark('M4', stream, not bad4)}")
        lg = [t2[n][1][2] for n in ("1-bit", "log K=4", "log K=8", "log K=16")]; lf = t2["log filter"][1][2]
        kslot10 = [t2[n][1][2] for n in slots]
        ok5 = lg[0] > lg[1] > lg[2] > lg[3] and min(kslot10) > lf
        say(f"    M5 (log table's 10-decade recovery falls with K, all K-slot above the filter's {lf:.0f}): "
            + " > ".join(f"{v:.0f}" for v in lg) + f"; fastest K-slot {min(kslot10):.0f}  {mark('M5', stream, ok5)}")
    xs = [float(v) for v in sh[:20000]]
    cs = {name: count_cycle(R, xs, m) for name, R in slots.items()}
    say("  Counts a cycle (transcendental calls, square roots), 20,000 cycles, scalar: "
        + "; ".join(f"{n} {c[0]:.2f}, {c[1]:.2f}" for n, c in cs.items()))
    say(f"    M6  {mark('M6', stream, all(c == (0.0, 0.0) for c in cs.values()))}")
    say("")

say("Verdicts:")
for code, d in verdict.items():
    say(f"  {code}: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in d.items()))
kb2 = all(verdict["M2"].values()) and all(verdict["M4"].values())
say(f"Kill KB2 (M2 or M4 failing on either stream): {'not killed' if kb2 else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
