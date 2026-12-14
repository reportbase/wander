"""BTL run 3 (plans/btl3-plan.md): one bit a cycle with a gear in the write. Predictions N1-N7 and kill KB3 committed
before this script (PR 1103), calibrated on synthetic draws in runs/btl3/predict.py.

Run from the repository's root:  python3 runs/btl3/btl3.py
The data are BIT run 1's, by its loaders ligo() and kids() taken from runs/bit/bit.py by name, as BTL runs 1 and 2 did.
The readers and the scores are predict.py's own lines, taken by name (gear_run, onebit_run, logf_run, table, scores).
"""
import ast, os, re, math, hashlib, urllib.request
import numpy as np

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

HERE = os.path.dirname(os.path.abspath(__file__))
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
bit = [n for n in ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read()).body
       if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
pre = ast.parse(open(os.path.join(HERE, "predict.py")).read()).body
consts = [n for n in pre if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
          and n.targets[0].id in ("PI", "LN10", "SIG", "DELTA1", "TAU", "SEG", "JUMPS", "G")]
funcs = [n for n in pre if isinstance(n, ast.FunctionDef) and n.name in ("table", "gear_run", "onebit_run", "logf_run", "scores")]
assert len(bit) == 2 and len(funcs) == 5
exec(compile(ast.Module(body=bit + consts + funcs, type_ignores=[]), "predict.py+bit.py", "exec"), G)
JUMPS, SEG, SIG, DELTA1, TAU, LN10 = G["JUMPS"], G["SEG"], G["SIG"], G["DELTA1"], G["TAU"], G["LN10"]

SEED = 20261215
D0 = {3: 0.02865, 4: 0.03636}
GEAR0 = {3: 0.865, 4: 0.941}

def run_all(s, m):
    N = (len(JUMPS) + 1) * SEG; assert len(s) >= N
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)])
    lv = np.repeat(dec * LN10, SEG); x = np.exp(lv) * s[:N]; xs = x.tolist(); tgt = lv + math.log(m)
    E, extra = {}, {}
    E["one bit"] = np.log(G["onebit_run"](xs, m, DELTA1)) - tgt
    for mm in (3, 4):
        hold, gears, k = G["gear_run"](None, xs, m, D0[mm], mm, want_gears=True)
        E[f"gear m={mm}"] = np.log(hold) - tgt
        rest = np.concatenate([gears[(j + 1) * SEG + 1000:(j + 2) * SEG] for j in range(len(JUMPS))])
        extra[mm] = (float(np.mean(rest == 0)), int(gears.max()), abs(math.log(m) + k * D0[mm] - math.log(hold[-1])))
    E["log filter"] = G["logf_run"](np.log(x).tolist(), math.log(m)) - tgt
    return {k: G["scores"](e) for k, e in E.items()}, extra

COUNT = {"sqrt": 0, "calls": 0}
TRANS = ["sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh", "tanh", "exp", "expm1", "log", "log1p",
         "log2", "log10", "pow"]
def count_cycle(f):
    saved = {nm: getattr(math, nm) for nm in TRANS + ["sqrt"]}
    def wrap(nm):
        def w(*a, _f=saved[nm]):
            COUNT["sqrt" if nm == "sqrt" else "calls"] += 1; return _f(*a)
        return w
    COUNT["sqrt"] = COUNT["calls"] = 0
    for nm in saved: setattr(math, nm, wrap(nm))
    try: f()
    finally:
        for nm, fn in saved.items(): setattr(math, nm, fn)
    return COUNT["calls"], COUNT["sqrt"]

say("BTL run 3: one bit a cycle with a gear in the write (plans/btl3-plan.md)")
say(f"readers as frozen: one bit delta {DELTA1:.5f}; gear m=3 delta0 {D0[3]}, m=4 delta0 {D0[4]} (P = 2, cap {G['G']}); "
    f"log filter tau {TAU:.4f}; jumps {JUMPS[:6]} x 6, {SEG} apart; seed {SEED}")
say("")
verdict = {}
def mark(code, stream, ok):
    verdict.setdefault(code, {})[stream] = ok
    return "holds" if ok else "KILLED"
HDR = "    reader      steady RMS  99th |e|   first hit 1, 5, 10 dec    settle 1, 5, 10 dec     peak overshoot 1, 5, 10"
def show(res):
    say(HDR)
    for k, r in res.items():
        say(f"    {k:10s}  {r[0]:.4f}     {r[1]:.4f}    {r[2][1]:6.1f} {r[2][5]:6.1f} {r[2][10]:6.1f}    "
            f"{r[3][1]:6.1f} {r[3][5]:6.1f} {r[3][10]:6.1f}    {r[4][1]:5.2f} {r[4][5]:5.2f} {r[4][10]:5.2f}")

for stream, loader in (("LIGO", G["ligo"]), ("KiDS", G["kids"])):
    s = loader(); m = float(np.median(s))
    say(f"{stream}: {len(s)} slopes, median m = {m:.5f}")
    sh = s[np.random.default_rng(SEED).permutation(len(s))]
    res, extra = run_all(sh, m)
    say("  shuffled:"); show(res)
    for mm, (g0, gmax, dd) in extra.items():
        say(f"    gear m={mm}: resting cycles in gear 0 {g0:.4f} (predicted {GEAR0[mm]}); top gear reached {gmax}; "
            f"lattice count against the hold {dd:.1e}")
    lf = res["log filter"]; gs = {mm: res[f"gear m={mm}"] for mm in (3, 4)}
    n1 = all(abs(r[0] / 0.2 - 1) <= 0.10 for r in gs.values())
    say(f"    N1 (steady within 10% of 0.200): " + ", ".join(f"m={mm} {r[0] / 0.2:.3f}" for mm, r in gs.items())
        + f"  {mark('N1', stream, n1)}")
    n2 = all(abs(r[1] / lf[1] - 1) <= 0.10 for r in gs.values())
    say(f"    N2 (99th within 10% of the filter's {lf[1]:.4f}): " + ", ".join(f"m={mm} {r[1] / lf[1]:.3f}" for mm, r in gs.items())
        + f"  {mark('N2', stream, n2)}")
    rat = {mm: [r[2][d] / lf[2][d] for d in (5, 10)] + [r[3][d] / lf[3][d] for d in (5, 10)] for mm, r in gs.items()}
    n3 = all(v < 0.5 for vs in rat.values() for v in vs)
    say(f"    N3 (first hit and settle at 5, 10 dec below half the filter's): " +
        "; ".join(f"m={mm} hit {vs[0]:.3f}, {vs[1]:.3f}, settle {vs[2]:.3f}, {vs[3]:.3f}" for mm, vs in rat.items())
        + f"  {mark('N3', stream, n3)}")
    n4 = all(r[2][10] / r[2][5] <= 1.4 for r in gs.values())
    say(f"    N4 (first hit 10/5 dec at most 1.4): " + ", ".join(f"m={mm} {r[2][10] / r[2][5]:.3f}" for mm, r in gs.items())
        + f"; one bit {res['one bit'][2][10] / res['one bit'][2][5]:.3f}, filter {lf[2][10] / lf[2][5]:.3f}  {mark('N4', stream, n4)}")
    n5 = all(0.5 <= r[2][1] / lf[2][1] <= 1.3 for r in gs.values())
    say(f"    N5 (one decade 0.5-1.3 of the filter's): " + ", ".join(f"m={mm} {r[2][1] / lf[2][1]:.3f}" for mm, r in gs.items())
        + f"  {mark('N5', stream, n5)}")
    n6 = gs[3][4][10] > 4.0 and gs[4][4][10] > 1.0 and lf[4][10] < 0.8 and \
        all(abs(extra[mm][0] - GEAR0[mm]) <= 0.02 for mm in (3, 4))
    say(f"    N6 (overshoot at 10 dec m=3 > 4.0, m=4 > 1.0, filter < 0.8; gear 0 within 0.02): {gs[3][4][10]:.2f}, "
        f"{gs[4][4][10]:.2f}, {lf[4][10]:.2f}; {extra[3][0]:.4f}, {extra[4][0]:.4f}  {mark('N6', stream, n6)}")
    xs = sh[:20000].tolist()
    cc = {mm: count_cycle(lambda mm=mm: G["gear_run"](None, xs, m, D0[mm], mm)) for mm in (3, 4)}
    n7 = all(c == (0, 0) for c in cc.values()) and all(extra[mm][2] < 1e-9 for mm in (3, 4))
    say(f"    N7 (counts over 20,000 cycles, calls and roots): " + ", ".join(f"m={mm} {c[0]}, {c[1]}" for mm, c in cc.items())
        + f"  {mark('N7', stream, n7)}")
    if stream == "LIGO":
        res_t, extra_t = run_all(s, m)
        say("  time order (reported, no prediction):"); show(res_t)
        say("    " + "; ".join(f"gear m={mm} resting in gear 0 {v[0]:.4f}, top gear {v[1]}" for mm, v in extra_t.items()))
    say("")

say("Verdicts:")
for code, d in verdict.items():
    say(f"  {code}: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in d.items()))
kb3 = all(verdict["N1"].values()) and all(verdict["N3"].values())
say(f"Kill KB3 (N1 or N3 failing on either stream): {'not killed' if kb3 else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
