"""BTL run 5 (plans/btl5-plan.md): K in the read and memory in the write, matched. Predictions Q1-Q6 and kill KB5
committed before this script (PR 1111), calibrated on synthetic draws in runs/btl5/predict.py.

Run from the repository's root:  python3 runs/btl5/btl5.py
The data are BIT run 1's, by its loaders ligo() and kids() taken from runs/bit/bit.py by name, as BTL runs 1 to 4 did.
The readers and the scores are predict.py's own (imported; its calibration runs only as a script).
"""
import ast, os, re, math, hashlib, urllib.request, importlib.util
import numpy as np

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("btl5predict", os.path.join(HERE, "predict.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
L = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
bit = [n for n in ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read()).body
       if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(bit) == 2
exec(compile(ast.Module(body=bit, type_ignores=[]), "bit.py", "exec"), L)

SEED = 20261218
JUMPS, SEG, LN10, TAU, M = P.JUMPS, P.SEG, P.LN10, P.TAU, P.M
G = P.G
G0 = {2: 0.031180, 4: 0.030199, 16: 0.027161, 128: 0.026161}      # frozen in the plan
RS = {K: P.gslot_make(K, g0) for K, g0 in G0.items()}              # steps laid once, before any count

def run_all(s, m):
    N = (len(JUMPS) + 1) * SEG; assert len(s) >= N
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)])
    lv = np.repeat(dec * LN10, SEG); x = np.exp(lv) * s[:N]; xs = x.tolist(); lx = np.log(x).tolist()
    tgt = lv + math.log(m); H0 = m; L0 = math.log(m)
    E = {"gear m=4": np.log(G["gear_run"](None, xs, H0, P.D0[M], M)[0]) - tgt,
         "log filter": G["logf_run"](lx, L0) - tgt,
         "gfilter m=4": P.P4.gfilt_run(lx, L0, P.G0F[M], M) - tgt}
    for K in G0: E[f"gslots K={K}"] = np.log(P.gslot_run(RS[K], xs, H0)) - tgt
    return {k: G["scores"](e) for k, e in E.items()}

TRANS = ["sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh", "tanh", "exp", "expm1", "log", "log1p",
         "log2", "log10", "pow"]
def count(f):
    saved = {nm: getattr(math, nm) for nm in TRANS + ["sqrt"]}; C = {"calls": 0, "sqrt": 0}
    def wrap(nm):
        def w(*a, _f=saved[nm]):
            C["sqrt" if nm == "sqrt" else "calls"] += 1; return _f(*a)
        return w
    for nm in saved: setattr(math, nm, wrap(nm))
    try: f()
    finally:
        for nm, fn in saved.items(): setattr(math, nm, fn)
    return C["calls"], C["sqrt"]

HDR = "    reader            steady RMS  99th |e|   first hit 1, 5, 10 dec    settle 1, 5, 10 dec     peak overshoot 1, 5, 10"
def show(res):
    say(HDR)
    for k, r in res.items():
        say(f"    {k:16s}  {r[0]:.4f}     {r[1]:.4f}    {r[2][1]:6.1f} {r[2][5]:6.1f} {r[2][10]:6.1f}    "
            f"{r[3][1]:6.1f} {r[3][5]:6.1f} {r[3][10]:6.1f}    {r[4][1]:5.2f} {r[4][5]:5.2f} {r[4][10]:5.2f}")

verdict = {}
def mark(code, stream, ok):
    verdict.setdefault(code, {})[stream] = ok
    return "holds" if ok else "KILLED"

say("BTL run 5: K in the read and memory in the write, matched (plans/btl5-plan.md)")
say(f"readers as frozen: geared slots m = {M}, gamma0 {G0}; gearshift delta0 {P.D0[M]}; log filter tau {TAU:.4f}; "
    f"geared filter gamma0 {P.G0F[M]}; jumps {JUMPS[:6]} x 6, {SEG} apart; seed {SEED}")
say("")
GS = [f"gslots K={K}" for K in G0]
for stream, loader in (("LIGO", L["ligo"]), ("KiDS", L["kids"])):
    s = loader(); m = float(np.median(s))
    say(f"{stream}: {len(s)} slopes, median m = {m:.5f}")
    sh = s[np.random.default_rng(SEED).permutation(len(s))]
    res = run_all(sh, m)
    say("  shuffled:"); show(res)
    lf, gf, k128, k2 = res["log filter"], res["gfilter m=4"], res["gslots K=128"], res["gslots K=2"]
    q1 = all(abs(res[k][0] / 0.2 - 1) <= 0.10 for k in GS)
    say("    Q1 (steady within 10% of 0.200): " + ", ".join(f"K={k.split('=')[1]} {res[k][0] / 0.2:.3f}" for k in GS) + f"  {mark('Q1', stream, q1)}")
    r2 = [k128[i][d] / gf[i][d] for i in (2, 3) for d in (5, 10)]; dov = k128[4][10] - gf[4][10]
    q2 = all(0.67 <= v <= 1.5 for v in r2) and dov <= 0.6
    say(f"    Q2 (K=128 against the geared filter: hit 5, 10 and settle 5, 10 within 0.67-1.5; overshoot at 10 dec at most "
        f"0.6 above): " + ", ".join(f"{v:.2f}" for v in r2) + f"; {k128[4][10]:.2f} against {gf[4][10]:.2f} ({dov:+.2f})  {mark('Q2', stream, q2)}")
    q3 = k2[4][10] < 1.6
    say(f"    Q3 (K=2 overshoot at 10 dec below 1.6): {k2[4][10]:.2f} (gearshift {res['gear m=4'][4][10]:.2f})  {mark('Q3', stream, q3)}")
    q4 = k128[3][10] < 0.8 * k2[3][10] and k128[4][10] < k2[4][10]
    say(f"    Q4 (K=128 settle at 10 dec below 0.8 of K=2's, overshoot below K=2's): {k128[3][10]:.1f} / {k2[3][10]:.1f} = "
        f"{k128[3][10] / k2[3][10]:.2f}; {k128[4][10]:.2f} against {k2[4][10]:.2f}  {mark('Q4', stream, q4)}")
    q5 = all(abs(res[k][1] / lf[1] - 1) <= 0.10 for k in GS)
    say(f"    Q5 (99th within 10% of the filter's {lf[1]:.4f}): " + ", ".join(f"K={k.split('=')[1]} {res[k][1] / lf[1]:.3f}" for k in GS) + f"  {mark('Q5', stream, q5)}")
    xs = sh[:20000].tolist()
    cc = {K: count(lambda K=K: P.gslot_run(RS[K], xs, m)) for K in G0}
    q6 = all(c == (0, 0) for c in cc.values())
    say("    Q6 (calls and roots inside 20,000 cycles): " + ", ".join(f"K={K} {c[0]}, {c[1]}" for K, c in cc.items()) + f"  {mark('Q6', stream, q6)}")
    if stream == "LIGO":
        say("  time order (reported, no prediction):"); show(run_all(s, m))
    say("")

say("Verdicts:")
for code, d in verdict.items():
    say(f"  {code}: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in d.items()))
kb5 = all(verdict["Q2"].values())
say(f"Kill KB5 (Q2 failing on either stream): {'not killed' if kb5 else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
