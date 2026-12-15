"""BGR run 1 (plans/bgr-plan.md): the hold band with the gear, on LIGO 1258000000, LIGO 1245000000 and KiDS G9.
Predictions G1-G4 and kills KGA, KGB, KGC committed before this script; the bands in runs/bgr/model.txt.

Run from the repository's root:  python3 runs/bgr/bgr.py
The slopes come from BIT's own loaders, taken by name from runs/bit/bit.py (as RTD); the second LIGO segment by the
same loader with its segment and FDD's hashes put in. Each pivot is a float multiplied by table entries 2^(+-2^-j)
(the table built once by 40 square roots), with its exponent kept as an exact count of 2^-40 doublings; a band's two
edges are floats carried with it by the same multiplier. A cycle: two comparisons, at most three multiplications.
"""
import ast, os, re, math, hashlib, urllib.request, time
import numpy as np

T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bit", "bit.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(keep) == 2
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache")
def loaders(code):
    G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
    exec(compile(code, "bit.py", "exec"), G); return G
code0 = ast.unparse(ast.Module(body=keep, type_ignores=[])); code1 = code0
for a, b in (("1258000000", "1245000000"),
             ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45", "9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4"),
             ("80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc", "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb")):
    assert code1.count(a) == 1; code1 = code1.replace(a, b)      # the other LIGO segment, its hashes from runs/fdd/fdd.py
G0, G1 = loaders(code0), loaders(code1)

SEED = 20261221; LN10 = math.log(10.0); LN2 = math.log(2.0); SIG = 0.2; U = 2 ** 40; C = LN2 / U
CALLS = {}
A = [2.0]
for _ in range(40): A.append(math.sqrt(A[-1]))
CALLS["sqrt_table"] = 40
AI = [1.0 / a for a in A]; STEP = [2 ** (40 - j) for j in range(41)]
# (band: None, table index or exact "4"; gear; what a hold does to the gear)
RULES = {"F0": (None, False, None), "W2": ("4", False, None), "GEAR": (None, True, None),
         "BGn-B2": (1, True, "n"), "BGn-W2": ("4", True, "n"), "BGr-W2": ("4", True, "r")}
WR = {}
def wrap(on):
    for nm in ("log", "exp", "sqrt", "atan", "tan", "pow", "log2"):
        if on:
            f = getattr(math, nm); WR[nm] = f
            def g(*a, _f=f, _n=nm):
                CALLS[_n] = CALLS.get(_n, 0) + 1; return _f(*a)
            setattr(math, nm, g)
        else: setattr(math, nm, WR[nm])

sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1)
def run(xs, m, jc):
    res = {}
    for r, (band, gear, hm) in RULES.items():
        H = m; K = 0; off = 0; j = 4; prev = 0; rep = 0
        if band is None: Hb = Hl = None
        elif band == "4": Hb, Hl = H * 4.0, H * 0.25
        else: Hb, Hl = H * A[band], H * AI[band]
        hit = [-1] * 36; ss = 0.0; hold = 0; hn = 0; cur = -1; a = 0
        for i in range(N2):
            if jc[i]:
                cur += 1; a = i; off -= jc[i]
            x = xs[i]
            if Hb is None:
                mv = 1 if x >= H else -1                      # two outcomes; a tie reads up
            else:
                mv = 1 if x > Hb else (-1 if x < Hl else 0)   # three: above the band, below it, or hold
            if gear:
                if mv != 0:
                    if mv == prev:
                        rep += 1
                        if rep >= 3: j = max(j - 1, 0); rep = 0        # three the same way: double the step
                    else:
                        if prev != 0: j = min(j + 1, 6)               # a reversal: halve it
                        rep = 0
                    prev = mv
                elif hm == "r":
                    rep = 0                                            # a hold breaks the run
            if mv > 0:
                um = A[j]; H *= um; K += STEP[j]
                if Hb is not None: Hb *= um; Hl *= um
            elif mv < 0:
                dm = AI[j]; H *= dm; K -= STEP[j]
                if Hb is not None: Hb *= dm; Hl *= dm
            if cur >= 0:
                e = (K + off) * C
                if hit[cur] < 0 and -SIG < e < SIG: hit[cur] = i - a + 1
                if a + 2000 <= i < a + 3000:
                    ss += e * e; hn += 1; hold += (mv == 0)
        res[r] = dict(H=H, K=K, hit=hit, steady=(ss / hn) ** 0.5, hold=hold / hn)
    return res

def med(v): v = sorted(v); n = len(v); return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])
BANDS = {"F0": dict(steady=(0.1755, 0.1960), hold=None, rec=((78, 114), (294, 332), (557, 594))),
         "W2": dict(steady=(0.1388, 0.1624), hold=(0.679, 0.692), rec=((135, 201), (357, 423), (619, 680))),
         "GEAR": dict(steady=(0.1144, 0.1395), hold=None, rec=((30, 170), (32, 130), (48, 134))),
         "BGn-B2": dict(steady=(0.1028, 0.1281), hold=(0.209, 0.221), rec=((28, 157), (32, 112), (48, 110))),
         "BGn-W2": dict(steady=(0.0882, 0.1164), hold=(0.681, 0.693), rec=((33, 216), (35, 117), (49, 118))),
         "BGr-W2": dict(steady=(0.0686, 0.0929), hold=(0.681, 0.694), rec=((49, 446), (35, 240), (50, 206)))}
inb = lambda v, b: b[0] <= v <= b[1]
VER = {"G1": True, "G2": True, "G4": True}; MISS = []; NB = 0
say("BGR run 1: the hold band with the gear (plans/bgr-plan.md)")
for name, load in (("LIGO 1258000000", G0["ligo"]), ("LIGO 1245000000", G1["ligo"]), ("KiDS G9", G0["kids"])):
    s = np.asarray(load(), float); s = s[np.isfinite(s) & (s > 0)]
    m = float(np.median(s)); ss_ = np.random.default_rng(SEED).permutation(s)[:N2]
    lv = np.zeros(N2); jc = [0] * N2
    for jn, d in enumerate(sizes):
        lv[3000 * (jn + 1):] += d * LN10; jc[3000 * (jn + 1)] = int(round(d * LN10 / LN2 * U))
    xs = (np.exp(lv) * ss_).tolist()
    say(f"\n=== {name}: {len(s)} slopes, median m = {m:.6f}; one shuffled stream of {N2}, 36 jumps")
    before = dict(CALLS); wrap(True)
    R = run(xs, m, jc)
    wrap(False)
    calls = {k: CALLS[k] - before.get(k, 0) for k in CALLS if CALLS[k] - before.get(k, 0)}
    drift = max(abs(math.log(R[r]["H"]) - (math.log(m) + R[r]["K"] * C)) for r in R)
    say(f"   calls inside the loops (6 rules x {N2} cycles): {calls or 'none'}; float pivot against exact count, "
        f"largest |ln H gap| {drift:.2e}")
    if calls or drift >= 1e-9: VER["G4"] = False
    trade = {}; REC = {}
    for r in RULES:
        x = R[r]; rec = []
        for k in (1, 5, 10):
            v = [x["hit"][jn] if x["hit"][jn] > 0 else 10 ** 9 for jn, d in enumerate(sizes) if abs(d) == k]
            rec.append(med(v))
        REC[r] = rec; trade[r] = x["steady"] ** 2 * rec[2]
        h = x["hold"]; u = (1 - h) / 2
        bits = -(h * math.log2(h) if h > 0 else 0) - (2 * u * math.log2(u) if u > 0 else 0)
        b = BANDS[r]; flags = []
        checks = [("steady", x["steady"], b["steady"])] + ([("hold", h, b["hold"])] if b["hold"] else []) \
            + [(f"rec{k}", rec[i], b["rec"][i]) for i, k in enumerate((1, 5, 10))]
        for nm, v, bd in checks:
            NB += 1
            if not inb(v, bd): MISS.append(f"{name} {r} {nm} {v:.4g} not in {bd}"); flags.append(nm)
        say(f"   {r:7s} steady RMS {x['steady']:.4f}; hold share {h:.3f} (bill {bits:.3f} bits); recovery at 1, 5, 10 "
            f"decades {rec[0]:.0f}, {rec[1]:.0f}, {rec[2]:.0f}; trade {trade[r]:.3f}" + (f"   OUT: {', '.join(flags)}" if flags else ""))
    st = {r: R[r]["steady"] for r in R}
    g1a, g1b = st["BGn-W2"] / st["GEAR"], st["BGn-W2"] / st["W2"]
    g1 = inb(g1a, (0.689, 0.938)) and inb(g1b, (0.615, 0.749)); VER["G1"] &= g1
    g2 = REC["BGn-W2"][1] < 120 and REC["BGn-W2"][2] < 120; VER["G2"] &= g2
    say(f"   G1 BGn-W2 steady over GEAR {g1a:.3f} (0.689-0.938), over W2 {g1b:.3f} (0.615-0.749): {g1}")
    say(f"   G2 BGn-W2 recovery at 5, 10 decades {REC['BGn-W2'][1]:.0f}, {REC['BGn-W2'][2]:.0f} (each < 120): {g2}")
    say("   reported: trade over GEAR's " + ", ".join(f"{r} {trade[r] / trade['GEAR']:.3f}" for r in ("BGn-B2", "BGn-W2", "BGr-W2")))
say(f"\nG3: {len(MISS)} of {NB} banded numbers outside their bands" + (":" if MISS else ""))
for x in MISS: say("   " + x)
for k in ("G1", "G2"): say(f"{k}: {'held' if VER[k] else 'FAILED'}")
say(f"G3: {'held' if len(MISS) < 4 else 'FAILED'} ({len(MISS)} out; four or more kill)")
say(f"G4: {'held' if VER['G4'] else 'FAILED'}")
say(f"KGA: {'not killed' if VER['G1'] and VER['G2'] else 'KILLED'}")
say(f"KGB: {'not killed' if len(MISS) < 4 else 'KILLED'}")
say(f"KGC: {'not killed' if VER['G4'] else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w").write("\n".join(out) + "\n")
