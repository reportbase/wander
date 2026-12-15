"""TIX run 1 (plans/tix-plan.md): the beam's hold band as a meter of the tail, on LIGO readings that are not Cauchy.
Predictions X1-X4 and kills KXA, KXB, KXC committed before this script; the bands in runs/tix/model.txt.

Run from the repository's root:  python3 runs/tix/tix.py
The strain comes from FDD's loader (fetch, white, iqr), taken by name from runs/fdd/fdd.py, whose top level runs FDD.
Each pivot starts at the corner, H = 1, a float multiplied by table entries 2^(+-2^-j) (the table built once by 40 square
roots), its exponent kept as an exact count of 2^-40 doublings; a band's two edges are floats carried with it by the
same multiplier. A cycle: two comparisons, at most three multiplications. e = ln H - ln m is scored from the exact count;
ln m, one call per arm outside the loops, is the writer's.
"""
import ast, os, math, hashlib, time
import numpy as np
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(HERE, "..", "fdd", "fdd.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("fetch", "white", "iqr")]
assert len(keep) == 3
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR)
exec(compile(ast.unparse(ast.Module(body=keep, type_ignores=[])), "fdd.py", "exec"), G)
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}

SEED = 20261223; N = 500_000; BURN = 20_000; LN2 = math.log(2.0); U = 2 ** 40; C = LN2 / U; D = LN2 / 16
A = [2.0]
for _ in range(40): A.append(math.sqrt(A[-1]))
AI = [1.0 / a for a in A]; STEP = [2 ** (40 - j) for j in range(41)]
RULES = {"F0": None, "B2": ("t", 1), "W2": ("x", 4.0), "W4": ("x", 16.0)}   # band: a table entry, or exact
CALLS = {}; WR = {}
def wrap(on):
    for nm in ("log", "exp", "sqrt", "atan", "tan", "pow", "log2"):
        if on:
            f = getattr(math, nm); WR[nm] = f
            def g(*a, _f=f, _n=nm):
                CALLS[_n] = CALLS.get(_n, 0) + 1; return _f(*a)
            setattr(math, nm, g)
        else: setattr(math, nm, WR[nm])

def run(xs):
    res = {}
    for r, band in RULES.items():
        H = 1.0; K = 0
        if band is None: Hb = Hl = None
        elif band[0] == "x": Hb, Hl = band[1], 1.0 / band[1]
        else: Hb, Hl = A[band[1]], AI[band[1]]
        um, dm, st = A[4], AI[4], STEP[4]
        Ks = []; hold = 0
        for i in range(N):
            x = xs[i]
            if Hb is None:
                up = x >= H; dn = not up
            else:
                up = x > Hb; dn = x < Hl
            if up:
                H *= um; K += st
                if Hb is not None: Hb *= um; Hl *= um
            elif dn:
                H *= dm; K -= st
                if Hb is not None: Hb *= dm; Hl *= dm
            if i >= BURN:
                Ks.append(K); hold += not (up or dn)
        res[r] = dict(H=H, K=K, Ks=np.array(Ks, dtype=np.float64), hold=hold / (N - BURN))
    return res

ST = {"T": dict(F0=(0.1832, 0.1897), B2=(0.1666, 0.1724), W2=(0.1469, 0.1538)),
      "d1": dict(F0=(0.2558, 0.2678), B2=(0.2433, 0.2547), W2=(0.2189, 0.2302)),
      "d2": dict(F0=(0.2060, 0.2131), B2=(0.1896, 0.1969), W2=(0.1616, 0.1687)),
      "d3": dict(F0=(0.1825, 0.1887), B2=(0.1652, 0.1704), W2=(0.1345, 0.1409)),
      "d4": dict(F0=(0.1686, 0.1733), B2=(0.1498, 0.1542), W2=(0.1190, 0.1242))}
AB = {"T": (0.904, 1.093), "d1": (0.450, 0.514), "d2": (0.876, 1.005), "d3": (1.267, 1.537), "d4": (1.626, 2.123)}
HB = {"T": ((0.212, 0.215), (0.683, 0.687), (0.919, 0.921)), "d1": ((0.108, 0.110), (0.406, 0.409), (0.685, 0.688)),
      "d2": ((0.169, 0.171), (0.596, 0.599), (0.880, 0.882)), "d3": ((0.214, 0.217), (0.711, 0.714), (0.951, 0.953)),
      "d4": ((0.251, 0.254), (0.788, 0.791), (0.979, 0.980))}
RB = {"F0": (1.101, 1.152), "W4": (0.977, 1.093)}
EX = {"T": 1.0, "d1": 0.5, "d2": 1.0, "d3": 1.5, "d4": 2.0}
inb = lambda v, b: b[0] <= v <= b[1]
say("TIX run 1: the beam's hold band as a meter of the tail (plans/tix-plan.md)")
VER = {}; X3MISS = {}
for gps in (1245000000, 1258000000):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    assert (sh, sl) == SHA[gps]
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    arms = {"T": np.abs(Ls / Hs), "d1": (Hs * Hs) / (Ls * Ls)}
    for d in (2, 3, 4):
        k = n // d * d; arms[f"d{d}"] = (Hs[:k] ** 2).reshape(-1, d).sum(1) / (Ls[:k] ** 2).reshape(-1, d).sum(1)
    say(f"\n=== LIGO {gps}: sha256 as FDD run 1; {n} samples a channel")
    rs = {}; calls_all = {}; drift = 0.0; X3MISS[gps] = []
    for arm, s in arms.items():
        s = s[np.isfinite(s) & (s > 0)]
        xs = np.random.default_rng(SEED).permutation(s)[:N]
        m = float(np.median(xs)); lm = math.log(m)
        xl = xs.tolist(); before = dict(CALLS); wrap(True)
        R = run(xl)
        wrap(False)
        for k in CALLS:
            if CALLS[k] - before.get(k, 0): calls_all[k] = calls_all.get(k, 0) + CALLS[k] - before.get(k, 0)
        for r in R:
            drift = max(drift, abs(math.log(R[r]["H"]) - R[r]["K"] * C))
            e = R[r]["Ks"] * C - lm; R[r]["rms"] = float(np.sqrt(np.mean(e * e))); R[r]["mean"] = float(np.mean(e))
        rs[arm] = R
        a_hat = D / (2 * R["W4"]["rms"] ** 2)
        line = []
        for r in RULES:
            v = R[r]["rms"]; tag = ""
            if r in ST[arm]:
                if not inb(v, ST[arm][r]): X3MISS[gps].append(f"{arm} {r} {v:.4f} not in {ST[arm][r]}"); tag = " OUT"
            line.append(f"{r} {v:.4f}{tag}")
        hl = []
        for i, r in enumerate(("B2", "W2", "W4")):
            v = R[r]["hold"]; hl.append(f"{r} {v:.3f}{'' if inb(v, HB[arm][i]) else ' (out)'}")
        say(f"   {arm:3s} {len(s)} values, median of the 500,000 m = {m:.5f} (the beam started at 1)")
        say(f"       steady RMS: " + ", ".join(line) + f"; mean e at W4 {R['W4']['mean']:+.4f}")
        say(f"       hold shares (reported): " + ", ".join(hl))
        say(f"       meter alpha_hat = delta/(2 RMS_W4^2) = {a_hat:.3f} against alpha {EX[arm]}, band {AB[arm]}: "
            f"{'in' if inb(a_hat, AB[arm]) else 'OUT'}; that is {a_hat / EX[arm]:.3f} of alpha")
        rs[arm]["a"] = a_hat
    a = {k: rs[k]["a"] for k in rs}
    x1 = all(inb(a[k], AB[k]) for k in a) and a["d1"] < a["T"] and a["d1"] < a["d2"] and max(a["T"], a["d2"]) < a["d3"] < a["d4"]
    r0 = rs["d2"]["F0"]["rms"] / rs["T"]["F0"]["rms"]; r4 = rs["d2"]["W4"]["rms"] / rs["T"]["W4"]["rms"]
    rmid = [rs["d2"][r]["rms"] / rs["T"][r]["rms"] for r in RULES]
    x2 = inb(r0, RB["F0"]) and inb(r4, RB["W4"]) and r4 < r0
    say(f"   X1 the meter: " + ", ".join(f"{k} {a[k]:.3f}" for k in a) + f"; ordered and in band: {x1}")
    say(f"   X2 d2 over T: " + ", ".join(f"{r} {v:.3f}" for r, v in zip(RULES, rmid))
        + f"; F0 in 1.101-1.152, W4 in 0.977-1.093, falling: {x2}")
    say(f"   X3 {len(X3MISS[gps])} of 15 outside" + (": " + "; ".join(X3MISS[gps]) if X3MISS[gps] else "")
        + ("" if gps == 1245000000 else " (reported, not killed, on this segment)"))
    x4 = not calls_all and drift < 1e-9
    say(f"   X4 calls inside the loops (5 arms x 4 rules x {N} cycles): {calls_all or 'none'}; float pivot against "
        f"exact count, largest |ln H gap| {drift:.2e}: {x4}")
    VER[gps] = dict(X1=x1, X2=x2, X4=x4)
kxa = all(VER[g]["X1"] and VER[g]["X2"] for g in VER); kxb = len(X3MISS[1245000000]) < 3; kxc = all(VER[g]["X4"] for g in VER)
say("")
for g in VER: say(f"{g}: X1 {'held' if VER[g]['X1'] else 'FAILED'}, X2 {'held' if VER[g]['X2'] else 'FAILED'}, "
                  f"X3 {len(X3MISS[g])} of 15 out, X4 {'held' if VER[g]['X4'] else 'FAILED'}")
say(f"KXA: {'not killed' if kxa else 'KILLED'}")
say(f"KXB: {'not killed' if kxb else 'KILLED'} ({len(X3MISS[1245000000])} of 15 out on 1245000000; three or more kill)")
say(f"KXC: {'not killed' if kxc else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
