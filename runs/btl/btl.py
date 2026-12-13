"""BTL run 1 (plans/btl-plan.md): one bit a cycle, closed into a loop. Predictions L1-L8 and kill KBT committed before
this script.

Run from the repository's root:  python3 runs/btl/btl.py
The data are BIT run 1's: its two loaders, ligo() and kids(), are taken from runs/bit/bit.py unchanged (by name, so the
fetch, the whitening, the cuts and the sha256 checks are the same lines). Cached outside the repo (BIT_CACHE).
"""
import ast, os, re, math, hashlib, urllib.request
import numpy as np

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

# ---------------------------------------------------------------- the data, by BIT run 1's own loaders
src = open(os.path.join(os.path.dirname(__file__), "..", "bit", "bit.py")).read()
tree = ast.parse(src)
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(keep) == 2
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
exec(compile(ast.Module(body=keep, type_ignores=[]), "bit.py", "exec"), G)

SEED = 20261213
LN10 = math.log(10.0)
PI = math.pi

# ---------------------------------------------------------------- Track 1: stationary V*, blocks of n = 1000
def track1(s, m, rng):
    n = 1000; B = len(s) // n
    S = s[:B * n].reshape(B, n)
    lv = rng.uniform(-5, 5, B) * LN10                 # ln V*, log-uniform over 1e-5 .. 1e5
    V = np.exp(lv); X = V[:, None] * S                 # arriving amounts x = V* s
    tgt = lv + math.log(m)                             # ln(V* m)
    lx = np.log(X)
    # A1, running mean of x; A2, running mean of ln x
    e1 = np.log(X.mean(axis=1)) - tgt
    e2 = lx.mean(axis=1) - tgt
    # A3, decaying-step sign rule, delta_n = pi/(2n), from the target
    L3 = tgt.copy()
    # A4, decaying-gain rational score, eta_n = 2/n, H held rational
    H4 = V * m
    for k in range(1, n + 1):
        x = X[:, k - 1]
        L3 = L3 + (PI / (2 * k)) * np.where(lx[:, k - 1] > L3, 1.0, -1.0)
        eta = 2.0 / k
        q = x * x; h = H4 * H4; r = (q - h) / (q + h)
        H4 = H4 * (1 + eta * r / 2) / (1 - eta * r / 2)
    e3 = L3 - tgt; e4 = np.log(H4) - tgt
    rms = lambda e: float(np.sqrt(np.mean(e ** 2)))
    res = dict(B=B, A1=rms(e1), A2=rms(e2), A3=rms(e3), A4=rms(e4))
    # A5, fixed-step 1-bit loop: H moved by one multiplication, k a counter; last 500 of 1000 cycles
    for d in (0.01, 0.05):
        a = math.exp(d); H = V * m; k = np.zeros(B, dtype=np.int64); acc = 0.0; cnt = 0
        for j in range(n):
            up = X[:, j] > H
            H = np.where(up, H * a, H / a); k += np.where(up, 1, -1)
            if j >= 500:
                e = np.log(H) - tgt; acc += float(np.sum(e ** 2)); cnt += B
        res[f"A5_{d}"] = math.sqrt(acc / cnt)
        # the counter and the float agree
        res[f"A5_{d}_drift"] = float(np.max(np.abs(np.log(H) - (np.log(V * m) + k * d))))
    return res

# ---------------------------------------------------------------- Track 2: V* jumping
SIG = 0.2
DELTA = 4 * SIG ** 2 / PI                 # fixed step of the 1-bit loop, RMS sqrt(pi delta/4) = sigma
TAU = PI / (2 * DELTA)
G_ = 1 / TAU                              # log filter's gain, variance pi^2/(8 tau)
ETA = 2 / TAU                             # rational-score loop's gain, variance 1/tau
SEG = 3000
JUMPS = [sg * size for _ in range(6) for size in (1, 5, 10) for sg in (+1, -1)]   # 36 jumps, decades

def track2(s, m):
    nseg = len(JUMPS) + 1; N = nseg * SEG
    assert len(s) >= N
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)])
    lv = np.repeat(dec * LN10, SEG); V = np.exp(lv); x = V * s[:N]; tgt = lv + math.log(m)
    lx = np.log(x)
    eb = np.empty(N); el = np.empty(N); er = np.empty(N); en = np.empty(N)
    a = math.exp(DELTA)
    H = m; k = 0; kmin = kmax = 0            # 1-bit loop, start V*0 m = m
    L = math.log(m)                          # log filter
    R = m                                    # rational score
    Y = m                                    # linear-domain filter
    for i in range(N):
        xi = x[i]
        if xi > H: H *= a; k += 1
        else: H /= a; k -= 1
        kmin = min(kmin, k); kmax = max(kmax, k)
        L += G_ * (lx[i] - L)
        q = xi * xi; h = R * R; r = (q - h) / (q + h); R = R * (1 + ETA * r / 2) / (1 - ETA * r / 2)
        Y += G_ * (xi - Y)
        eb[i] = H; el[i] = L; er[i] = R; en[i] = Y
    E = {"1-bit": np.log(eb) - tgt, "log": el - tgt, "rational": np.log(er) - tgt,
         "linear": np.log(np.maximum(en, 1e-300)) - tgt}
    res = {"kmin": kmin, "kmax": kmax}
    for name, e in E.items():
        steady = []; rec = {1: [], 5: [], 10: []}
        for j, J in enumerate(JUMPS):
            st = (j + 1) * SEG
            seg = e[st: st + SEG]
            steady.append(seg[1000:3000])
            hit = np.nonzero(np.abs(seg) < SIG)[0]
            rec[abs(J)].append(int(hit[0]) + 1 if len(hit) else SEG + 1)
        res[name] = (float(np.sqrt(np.mean(np.concatenate(steady) ** 2))),
                     {d: float(np.median(v)) for d, v in rec.items()})
    return res

# ---------------------------------------------------------------- Counts, per cycle, scalar, instrumented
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

def counts(xs, m):
    a = math.exp(DELTA); res = {}
    def onebit():
        H = m; k = 0
        for x in xs:
            if x > H: H *= a; k += 1
            else: H /= a; k -= 1
    def logf():
        L = math.log(m)
        for x in xs: L += G_ * (math.log(x) - L)
    def rational():
        R = m
        for x in xs:
            q = x * x; h = R * R; r = (q - h) / (q + h); R = R * (1 + ETA * r / 2) / (1 - ETA * r / 2)
    for name, f in (("1-bit", onebit), ("log", logf), ("rational", rational)):
        COUNT["sqrt"] = COUNT["calls"] = 0; instrument(True)
        try: f()
        finally: instrument(False)
        res[name] = (COUNT["calls"] / len(xs), COUNT["sqrt"] / len(xs))
    return res

# ---------------------------------------------------------------- the run
say("BTL run 1: one bit a cycle, closed into a loop (plans/btl-plan.md)")
say(f"Track 2 matched at sigma = {SIG}: delta = {DELTA:.5f}, tau = {TAU:.3f}, g = {G_:.5f}, eta = {ETA:.5f};"
    f" jumps (decades) {JUMPS[:6]} x 6, {SEG} cycles apart")
P = {"L2": PI / 2 / math.sqrt(1000), "A5_0.01": math.sqrt(PI * 0.01 / 4), "A5_0.05": math.sqrt(PI * 0.05 / 4)}
REC = {"1-bit": {1: 41, 5: 222, 10: 448}, "log": {1: 75, 5: 125, 10: 146}, "rational": {1: 32, 5: 174, 10: 352}}
say(f"predicted: A2 {P['L2']:.4f}; A5 {P['A5_0.01']:.4f} (0.01), {P['A5_0.05']:.4f} (0.05); recoveries {REC}")
say("")
verdict = {}
def mark(code, stream, ok):
    verdict.setdefault(code, {})[stream] = ok
    return "holds" if ok else "KILLED"

for stream, loader in (("LIGO", G["ligo"]), ("KiDS", G["kids"])):
    s = loader(); m = float(np.median(s))
    say(f"{stream}: {len(s)} slopes, median m = {m:.5f}; f(0) of ln s against 1/pi: "
        f"{float(np.mean(np.abs(np.log(s / m)) < 0.01)) / 0.02 * PI:.4f} (1 = the turn)")
    rng = np.random.default_rng(SEED); perm = rng.permutation(len(s)); sh = s[perm]
    rng1 = np.random.default_rng(SEED + 1)
    t1 = track1(sh, m, rng1)
    say(f"  Track 1 ({t1['B']} blocks of 1000, shuffled): RMS of e at n = 1000")
    say(f"    A1 mean of x       {t1['A1']:.4f}   L1 (> 1)                    {mark('L1a', stream, t1['A1'] > 1)}")
    say(f"    A2 mean of ln x    {t1['A2']:.4f}   L2 ({P['L2']:.4f} +-10%): ratio {t1['A2'] / P['L2']:.3f}  "
        f"{mark('L2', stream, abs(t1['A2'] / P['L2'] - 1) <= 0.10)}")
    say(f"    A3 sign rule       {t1['A3']:.4f}   L3 A3/A2 = {t1['A3'] / t1['A2']:.3f} (1 +-10%)       "
        f"{mark('L3', stream, abs(t1['A3'] / t1['A2'] - 1) <= 0.10)}")
    say(f"    A4 rational score  {t1['A4']:.4f}   L4 A4/A2 = {t1['A4'] / t1['A2']:.3f} (0.85-0.95, 0.900) "
        f"{mark('L4', stream, 0.85 <= t1['A4'] / t1['A2'] <= 0.95)}")
    for d in (0.01, 0.05):
        v = t1[f"A5_{d}"]; p = P[f"A5_{d}"]
        say(f"    A5 1-bit d={d:<5}   {v:.4f}   L5 ({p:.4f} +-10%): ratio {v / p:.3f}  "
            f"{mark('L5', stream + str(d), abs(v / p - 1) <= 0.10)}   (counter vs float: {t1[f'A5_{d}_drift']:.1e})")
    for label, data in (("shuffled", sh), ("time order", s)):
        t2 = track2(data, m)
        say(f"  Track 2 ({label}): steady RMS (cycles 1000-3000 after each jump); median recovery to |e| < {SIG} "
            f"at 1, 5, 10 decades")
        for name in ("1-bit", "log", "rational", "linear"):
            r, rec = t2[name]
            say(f"    {name:9s} steady {r:.4f}   recovery {rec[1]:6.1f} {rec[5]:6.1f} {rec[10]:6.1f}"
                + (f"   (predicted {REC[name][1]}, {REC[name][5]}, {REC[name][10]})" if name in REC else ""))
        say(f"    1-bit counter k over the run: {t2['kmin']} to {t2['kmax']} (ten decades = "
            f"{10 * LN10 / DELTA:.1f} steps)")
        if label != "shuffled":
            continue
        b, l, ra, li = t2["1-bit"][0], t2["log"][0], t2["rational"][0], t2["linear"][0]
        ok6 = abs(b / l - 1) <= 0.10 and abs(b / SIG - 1) <= 0.10 and abs(l / SIG - 1) <= 0.10 and 0.85 <= ra / l <= 0.95
        say(f"    L6: 1-bit/log {b / l:.3f}, 1-bit {b:.4f}, log {l:.4f}, rational/log {ra / l:.3f}  "
            f"{mark('L6', stream, ok6)}")
        say(f"    L1: linear steady {li:.4f} (> 0.6)  {mark('L1b', stream, li > 0.6)}")
        bad = []
        for name in REC:
            for d in (1, 5, 10):
                got = t2[name][1][d]
                if abs(got / REC[name][d] - 1) > 0.20: bad.append(f"{name} {d} dec {got:.0f} vs {REC[name][d]}")
        say(f"    L7: recoveries within 20%: {'all' if not bad else 'outside: ' + '; '.join(bad)}  "
            f"{mark('L7', stream, not bad)}")
        lim = 10 * LN10 / DELTA + 3 * SIG / DELTA
        say(f"    L8 k range: |k| <= {lim:.0f} (452 plus three sigma of wander)  "
            f"{mark('L8k', stream, max(-t2['kmin'], t2['kmax']) <= lim)}")
    c = counts([float(v) for v in sh[:20000]], m)
    say("  Counts per cycle (transcendental calls, square roots), 20,000 cycles, scalar: " +
        ", ".join(f"{k} {v[0]:.2f}, {v[1]:.2f}" for k, v in c.items()))
    ok8 = c["1-bit"] == (0.0, 0.0) and c["rational"][0] == 0.0 and c["log"][0] >= 1.0
    say(f"    L8 counts  {mark('L8c', stream, ok8)}")
    say("")

say("Verdicts:")
for code, d in verdict.items():
    say(f"  {code}: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in d.items()))
kbt = all(verdict["L6"].values()) and all(verdict["L7"].values())
say(f"Kill KBT (L6 or L7 failing on either stream): {'not killed' if kbt else 'KILLED'}")

open(os.path.join(os.path.dirname(__file__), "run1.txt"), "w").write("\n".join(out) + "\n")
