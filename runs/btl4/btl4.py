"""BTL run 4 (plans/btl4-plan.md): the fairer race. Predictions P1-P7 and kill KB4 committed before this script (PR 1107),
calibrated on synthetic draws in runs/btl4/predict.py.

Run from the repository's root:  python3 runs/btl4/btl4.py
The data are BIT run 1's, by its loaders ligo() and kids() taken from runs/bit/bit.py by name, as BTL runs 1 to 3 did.
The readers, the masks and the scores are predict.py's own (imported; its calibration runs only as a script).
"""
import ast, os, re, math, hashlib, urllib.request, sys, importlib.util
import numpy as np

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("btl4predict", os.path.join(HERE, "predict.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
L = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
bit = [n for n in ast.parse(open(os.path.join(HERE, "..", "bit", "bit.py")).read()).body
       if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(bit) == 2
exec(compile(ast.Module(body=bit, type_ignores=[]), "bit.py", "exec"), L)

SEED, MASKSEED = 20261216, 20261217
JUMPS, SEG, SIG, LN10, TAU = P.JUMPS, P.SEG, P.SIG, P.LN10, P.TAU
D0 = P.D0
G0 = {3: 0.021136, 4: 0.026005}                 # frozen in the plan
SL = {K: P.slots_make(K) for K in (16, 64, 128)}
scores = P.G["scores"]; gear_run = P.G["gear_run"]; logf_run = P.G["logf_run"]

def run_all(s, m, mk):
    N = (len(JUMPS) + 1) * SEG; assert len(s) >= N
    dec = np.concatenate([[0.0], np.cumsum(JUMPS)])
    lv = np.repeat(dec * LN10, SEG); x = np.exp(lv) * s[:N]; xs = x.tolist(); lx = np.log(x).tolist()
    tgt = lv + math.log(m); H0 = m; L0 = math.log(m)
    E = {}
    for mm in (3, 4): E[f"gear m={mm}"] = np.log(gear_run(None, xs, H0, D0[mm], mm)[0]) - tgt
    for K in (16, 64, 128): E[f"log K={K}"] = np.log(P.slots_run(SL[K], xs, H0)) - tgt
    E["log filter"] = logf_run(lx, L0) - tgt
    for mm in (3, 4): E[f"gfilter m={mm}"] = P.gfilt_run(lx, L0, G0[mm], mm) - tgt
    if mk is not None:
        for nm, kp in mk.items():
            kp = kp[:N]
            E[f"gear m=4 {nm}"] = np.log(P.gear_gap(xs, H0, D0[4], 4, kp)) - tgt
            E[f"log filter {nm}"] = P.logf_gap(lx, L0, kp) - tgt
            E[f"gfilter m=4 {nm}"] = P.gfilt_run(lx, L0, G0[4], 4, kp) - tgt
            E[f"log K=128 {nm}"] = np.log(P.slots_run(SL[128], xs, H0, kp)) - tgt
    return {k: scores(e) for k, e in E.items()}

HDR = "    reader              steady RMS  99th |e|   first hit 1, 5, 10 dec    settle 1, 5, 10 dec     peak overshoot 1, 5, 10"
def show(res):
    say(HDR)
    for k, r in res.items():
        say(f"    {k:18s}  {r[0]:.4f}     {r[1]:.4f}    {r[2][1]:6.1f} {r[2][5]:6.1f} {r[2][10]:6.1f}    "
            f"{r[3][1]:6.1f} {r[3][5]:6.1f} {r[3][10]:6.1f}    {r[4][1]:5.2f} {r[4][5]:5.2f} {r[4][10]:5.2f}")

verdict = {}
def mark(code, stream, ok):
    verdict.setdefault(code, {})[stream] = ok
    return "holds" if ok else "KILLED"

say("BTL run 4: the fairer race (plans/btl4-plan.md)")
say(f"readers as frozen: gear delta0 {D0}; log tables K = 16, 64, 128 at tau {TAU:.4f}; log filter tau {TAU:.4f}; "
    f"geared filter gamma0 {G0}; jumps {JUMPS[:6]} x 6, {SEG} apart; seed {SEED}, masks {MASKSEED}")
say("")
mrng = np.random.default_rng(MASKSEED)
N = (len(JUMPS) + 1) * SEG
NEW = ["log K=64", "log K=128", "gfilter m=3", "gfilter m=4"]
for stream, loader in (("LIGO", L["ligo"]), ("KiDS", L["kids"])):
    s = loader(); m = float(np.median(s))
    say(f"{stream}: {len(s)} slopes, median m = {m:.5f}")
    sh = s[np.random.default_rng(SEED).permutation(len(s))]
    mk = P.masks(mrng, N)
    say(f"  masks: half drops {1 - mk['half'].mean():.4f} of frames, bursts {1 - mk['bursts'].mean():.4f}")
    res = run_all(sh, m, mk)
    say("  shuffled:"); show(res)
    lf, g = res["log filter"], {mm: res[f"gear m={mm}"] for mm in (3, 4)}
    p1 = all(abs(res[k][0] / 0.2 - 1) <= 0.10 for k in NEW)
    say("    P1 (steady within 10% of 0.200): " + ", ".join(f"{k} {res[k][0] / 0.2:.3f}" for k in NEW) + f"  {mark('P1', stream, p1)}")
    r2 = {k: [res[k][2][d] / g[4][2][d] for d in (5, 10)] + [res[k][2][d] / lf[2][d] for d in (5, 10)] for k in ("log K=64", "log K=128")}
    p2 = all(v[0] > 3 and v[1] > 3 and v[2] > 1 and v[3] > 1 for v in r2.values())
    say("    P2 (K slots' first hit at 5, 10 dec over 3x gear m=4's and over the filter's): " +
        "; ".join(f"{k} {v[0]:.2f}, {v[1]:.2f}x gear, {v[2]:.2f}, {v[3]:.2f}x filter" for k, v in r2.items()) + f"  {mark('P2', stream, p2)}")
    r3 = {}
    for mm in (3, 4):
        gf = res[f"gfilter m={mm}"]
        r3[mm] = [gf[i][d] / lf[i][d] for i in (2, 3) for d in (5, 10)] + [gf[i][d] / g[mm][i][d] for i in (2, 3) for d in (5, 10)]
    p3 = all(all(v < 0.5 for v in vs[:4]) and all(v <= 1.5 for v in vs[4:]) for vs in r3.values())
    say("    P3 (geared filter's hit and settle at 5, 10 dec under half the filter's, at most 1.5x the gear's): " +
        "; ".join(f"m={mm} filter " + ", ".join(f"{v:.2f}" for v in vs[:4]) + " gear " + ", ".join(f"{v:.2f}" for v in vs[4:])
                  for mm, vs in r3.items()) + f"  {mark('P3', stream, p3)}")
    o3, o4, og3 = res["gfilter m=3"][4][10], res["gfilter m=4"][4][10], g[3][4][10]
    p4 = o3 < 1.2 and o4 < 1.0 and o3 < og3 / 2
    say(f"    P4 (overshoot at 10 dec: gfilter m=3 < 1.2 and under half gear m=3's, m=4 < 1.0): {o3:.2f} (gear {og3:.2f}), "
        f"{o4:.2f} (gear m=4 {g[4][4][10]:.2f})  {mark('P4', stream, p4)}")
    p5 = all(abs(res[k][1] / lf[1] - 1) <= 0.10 for k in NEW)
    say(f"    P5 (99th within 10% of the filter's {lf[1]:.4f}): " + ", ".join(f"{k} {res[k][1] / lf[1]:.3f}" for k in NEW) + f"  {mark('P5', stream, p5)}")
    GAP = ["gear m=4", "log filter", "gfilter m=4", "log K=128"]
    r6 = {k: (res[f"{k} half"][2][5] / res[k][2][5], res[f"{k} half"][2][10] / res[k][2][10], res[f"{k} half"][0] / 0.2) for k in GAP}
    p6 = all(1.4 <= a <= 2.8 and 1.4 <= b <= 2.8 and abs(c - 1) <= 0.1 for a, b, c in r6.values())
    say("    P6 (half dropped: first hit 5, 10 dec 1.4-2.8x unbroken; steady within 10%): " +
        "; ".join(f"{k} {a:.2f}, {b:.2f}, {c:.3f}" for k, (a, b, c) in r6.items()) + f"  {mark('P6', stream, p6)}")
    lb = res["log filter bursts"][2][10]
    p7 = all(abs(res[f"{k} bursts"][0] / 0.2 - 1) <= 0.1 for k in GAP) and \
        res["gear m=4 bursts"][2][10] < lb / 2 and res["gfilter m=4 bursts"][2][10] < lb / 2
    say("    P7 (bursts: steady within 10%; gear m=4 and gfilter m=4 at 10 dec under half the filter's " f"{lb:.1f}): " +
        ", ".join(f"{k} {res[f'{k} bursts'][0] / 0.2:.3f}" for k in GAP) +
        f"; {res['gear m=4 bursts'][2][10]:.1f}, {res['gfilter m=4 bursts'][2][10]:.1f}  {mark('P7', stream, p7)}")
    if stream == "LIGO":
        say("  time order (reported, no prediction):"); show(run_all(s, m, None))
    say("")

say("Verdicts:")
for code, d in verdict.items():
    say(f"  {code}: " + ", ".join(f"{k} {'holds' if v else 'KILLED'}" for k, v in d.items()))
kb4 = all(verdict["P2"].values()) and all(verdict["P3"].values())
say(f"Kill KB4 (P2 or P3 failing on either stream): {'not killed' if kb4 else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
