"""APR run 1 (plans/apr-plan.md): the read-write cycle at K = 4 on measured streams. Predictions P1-P9 and kill KAP
committed before this script; the band (band.py) run before any data were read.

Run from the repository's root:  python3 -I runs/apr/apr.py   (output runs/apr/run1.txt, run1.json)
The data are BIT run 1's: its loaders ligo() and kids() are taken from runs/bit/bit.py by name, as BTL did. The third
stream, LIGO's amplitudes, is the same ligo() with its last line returning the whitened, IQR-scaled H beside the slopes
(the one change, a string replacement checked to occur once). Cached outside the repo (BIT_CACHE).
"""
import ast, os, re, math, hashlib, urllib.request, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

# ---------------------------------------------------------------- the data, by BIT run 1's own loaders
src = open(os.path.join(HERE, "..", "bit", "bit.py")).read()
tree = ast.parse(src)
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(keep) == 2
lig = ast.get_source_segment(src, keep[0]); kid = ast.get_source_segment(src, keep[1])
assert lig.count("    return s\n") + lig.endswith("    return s") == 1
lig2 = lig.replace("def ligo():", "def ligo2():")
lig2 = lig2[: lig2.rindex("return s")] + "return s, H"
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
exec(lig2 + "\n\n" + kid, G)

C = {}; exec(open(os.path.join(HERE, "cycle.py")).read(), C)
BAND = json.load(open(os.path.join(HERE, "band.json")))
SEED = 20261213

# ---------------------------------------------------------------- the verdicts, by the plan's rule from band.json
def band(v, a):
    return v["lo"] * (1 - a), v["hi"] * (1 + a)
VERD = []
def check(code, stream, what, x, lo, hi):
    ok = lo <= x <= hi
    VERD.append((code, stream, what, ok))
    say(f"    {code} {what}: {x:.4f} in [{lo:.4f}, {hi:.4f}] -> {'held' if ok else 'KILLED'}")
    return ok

# ---------------------------------------------------------------- counts: the cycle as scalar lines, instrumented
COUNT = {"calls": 0, "sqrt": 0}
TRANS = ["sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh", "tanh", "exp", "expm1", "log", "log1p",
         "log2", "log10", "pow", "sqrt"]
def instrument(on, saved={}):
    if on:
        for nm in TRANS:
            f = getattr(math, nm); saved[nm] = f
            def w(*a, _f=f, _nm=nm): COUNT["sqrt" if _nm == "sqrt" else "calls"] += 1; return _f(*a)
            setattr(math, nm, w)
    else:
        for nm in TRANS: setattr(math, nm, saved[nm])

def counts(xs, m):
    TT = [float(v) for v in C["TT"]]; EE = [float(v) for v in C["EE"]]; Z = C["ZMAX"]
    res = {}
    COUNT.update(calls=0, sqrt=0); instrument(True)
    H = m; z = 0; path = []; cmp = 0
    for x in xs:
        T = TT[z + Z]; E = EE[z + Z]
        side = x > H; cmp += 1
        if side: far = x > H * E
        else: far = not (x > H / E)
        cmp += 1
        H = H * T if side else H / T
        z = max(-Z, min(Z, z + (1 if far else -1)))
        path.append(H)
    instrument(False); res["cycle"] = (COUNT["calls"], COUNT["sqrt"], cmp / len(xs))
    # the same lines in numpy (cycle.py's Cycle): the paths agree to the bit
    Cy = C["Cycle"](m, 1); P = []
    for x in xs: Cy.step(np.array([x])); P.append(float(Cy.H[0]))
    res["agree"] = all(a == b for a, b in zip(path, P))
    COUNT.update(calls=0, sqrt=0); instrument(True)
    mu = math.log(m); ad = 0.0; g = C["G_"]
    for x in xs:
        y = math.log(x); mu += g * (y - mu); ad += g * (abs(y - mu) - ad)
    instrument(False); res["dhv"] = (COUNT["calls"] / len(xs), COUNT["sqrt"])
    return res

# ---------------------------------------------------------------- the run
RES = {}
def run(name, s):
    s = np.asarray(s, dtype=np.float64); s = s[s > 0]
    B = BAND[name]
    m = float(np.median(s)); ls = np.log(s); lm = math.log(m)
    D0 = float(np.median(np.abs(ls - lm))); M0 = float(np.mean(ls)); A0 = float(np.mean(np.abs(ls - M0)))
    say(f"== {name}: N {len(s)}; full scan: m {m:.6f}, D0 {D0:.6f}, M0 {M0:.6f}, A0 {A0:.6f}"
        f"   (band's model: m {B['truth']['m']:.6f}, D {B['truth']['D']:.6f}, M {B['truth']['M']:.6f}, A {B['truth']['A']:.6f})")
    rng = np.random.default_rng(SEED); perm = rng.permutation(len(s)); sh = s[perm]
    R = {"N": len(s), "m": m, "D0": D0, "M0": M0, "A0": A0}
    orders = [("shuffled", sh)] + ([("time order", s)] if name == "LIGO slopes" else [])
    for label, st in orders:
        pred = label == "shuffled"
        say(f"  -- {label}")
        oA = C["trackA"](st[:C["NA"]].reshape(-1, 1), m, D0, A0, M0)
        A = {"steady": {}, "kept": {}, "recovery": {}, "z": (int(oA["zmin"][0]), int(oA["zmax"][0]))}
        for gam, arr in oA["steady"].items():
            g = f"{gam:g}"; a = arr[:, 0]
            A["steady"][g] = dict(cycle=float(a[0]), dhv=float(a[1]), ratio=float(a[0] / a[1]), cycleloc=float(a[2]),
                                  dhvloc=float(a[3]), locratio=float(a[2] / a[3]))
            A["kept"][g] = [float(v) for v in oA["kept"][gam][:, 0]]
            say(f"  A gamma {g:<5s} spread: cycle {a[0]:.4f}, dhv {a[1]:.4f}, ratio {a[0] / a[1]:.3f};  location: cycle "
                f"{a[2]:.4f}, dhv {a[3]:.4f}, ratio {a[2] / a[3]:.3f};  kept " + " ".join(f"{v:.4f}" for v in A["kept"][g]))
            if pred:
                bs = B["trackA"]["steady"][g]
                check("P1", name, f"cycle spread, gamma {g}", a[0], *band(bs["cycle"], 0.1))
                check("P2", name, f"dhv spread, gamma {g}", a[1], *band(bs["dhv"], 0.1))
                check("P3", name, f"ratio, gamma {g}", a[0] / a[1], *band(bs["ratio"], 0.1))
                check("P4", name, f"location ratio, gamma {g}", a[2] / a[3], *band(bs["locratio"], 0.1))
                for i in range(4):
                    lo = min(B["trackA"]["kept"][gg][i]["lo"] for gg in ("1", "4", "16", "0.25")) - 0.01
                    hi = max(B["trackA"]["kept"][gg][i]["hi"] for gg in ("1", "4", "16", "0.25")) + 0.01
                    check("P6", name, f"slot {i} share, gamma {g}", A["kept"][g][i], lo, hi)
        for kd, (hc, hd) in oA["recovery"].items():
            A["recovery"][kd] = (float(hc[0]), float(hd[0]))
            say(f"  A recovery {kd:11s} cycle {hc[0]:.0f}, dhv {hd[0]:.0f}")
            if pred:
                br = B["trackA"]["recovery"][kd]
                check("P5", name, f"cycle recovery {kd}", hc[0], *band(br["cycle"], 0.2))
                check("P5", name, f"dhv recovery {kd}", hd[0], *band(br["dhv"], 0.2))
        oB = C["trackB"](st[:C["NB"]].reshape(-1, 1), m, M0)
        Bd = {"steady": {lab: float(oB["steady"][i, 0]) for i, lab in enumerate(["cycle", "onebit", "logf"])},
              "recovery": {}, "z": (int(oB["zmin"][0]), int(oB["zmax"][0]))}
        say("  B steady: " + ", ".join(f"{k} {v:.4f}" for k, v in Bd["steady"].items()))
        if pred:
            for lab, v in Bd["steady"].items():
                check("P7", name, f"steady {lab}", v, *band(B["trackB"]["steady"][lab], 0.1))
        for d, v in oB["recovery"].items():
            Bd["recovery"][str(d)] = [float(x) for x in v[:, 0]]
            say(f"  B recovery {d:>2d} decades: cycle {v[0, 0]:.0f}, 1-bit {v[1, 0]:.0f}, log filter {v[2, 0]:.0f}")
            if pred:
                for i, lab in enumerate(["cycle", "onebit", "logf"]):
                    check("P8", name, f"{lab} recovery {d} decades", v[i, 0], *band(B["trackB"]["recovery"][str(d)][lab], 0.2))
        zlo = min(A["z"][0], Bd["z"][0]); zhi = max(A["z"][1], Bd["z"][1])
        say(f"  aperture counter range: {zlo} to {zhi}")
        if pred:
            check("P9", name, "counter low", zlo, -70, 95); check("P9", name, "counter high", zhi, -70, 95)
            cnt = counts([float(x) for x in st[:10000]], m)
            say(f"  counts over 10,000 cycles: cycle {cnt['cycle'][0]} transcendental calls, {cnt['cycle'][1]} roots, "
                f"{cnt['cycle'][2]:.0f} comparisons a cycle; numpy path agrees to the bit: {cnt['agree']}; "
                f"dhv {cnt['dhv'][0]:.0f} calls a cycle")
            ok = cnt["cycle"][0] == 0 and cnt["cycle"][1] == 0 and cnt["cycle"][2] == 2 and cnt["agree"] and cnt["dhv"][0] >= 1
            VERD.append(("P9", name, "counts", ok)); say(f"    P9 counts -> {'held' if ok else 'KILLED'}")
            R["counts"] = cnt
        R[label] = dict(A=A, B=Bd)
    RES[name] = R

s_l, H = G["ligo2"]()
run("LIGO slopes", s_l)
h = np.abs(np.asarray(H, dtype=np.float64)); nz = int(np.sum(h == 0)); h = h[h > 0]
say(f"LIGO |H|: {len(h)} amplitudes |H| (whitened, IQR-scaled, as ligo() builds them), {nz} exact zeros dropped")
run("LIGO |H|", h)
del s_l, H, h
run("KiDS slopes", G["kids"]())

say("== verdicts")
for code in ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9"]:
    v = [x for x in VERD if x[0] == code]; bad = [x for x in v if not x[3]]
    say(f"  {code}: {len(v) - len(bad)} of {len(v)} held" + ("" if not bad else "; killed: " + "; ".join(f"{x[1]} {x[2]}" for x in bad)))
kap = [x for x in VERD if not x[3] and (x[0] == "P1" or (x[0] == "P8" and x[2].startswith("cycle") and not x[2].endswith(" 1 decades")))]
say("  KAP: " + ("killed by " + "; ".join(f"{x[0]} {x[1]} {x[2]}" for x in kap) if kap else "not killed"))
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
json.dump(dict(results=RES, verdicts=VERD), open(os.path.join(HERE, "run1.json"), "w"), indent=1, default=str)
