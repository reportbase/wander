"""DGT run 1 (plans/dgt-plan.md): where a word's bits go, digit by digit, on LIGO and KiDS.
Predictions G1-G3 and kills KGA, KGB, KGC committed before this script; the numbers in runs/dgt/model.txt.

Run from the repository's root:  python3 runs/dgt/dgt.py
Each arm's values counted in the stage's slots at K = 2..256 (the corner exactly 1, a value on an edge goes up); per
parent slot the split's entropy with Miller-Madow (two cells), c_(j,p) = P(p)(1 - h(q_p)); E_j, C_j, R_j as the model.
The loaders are WRI's (FDD's LIGO functions taken by name; KiDS from BIT's cache), copied from runs/wri/wri.py.
"""
import ast, os, re, math, hashlib, time
import numpy as np
import mpmath as mp
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(HERE, "..", "fdd", "fdd.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("fetch", "white", "iqr")]
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR)
exec(compile(ast.unparse(ast.Module(body=keep, type_ignores=[])), "fdd.py", "exec"), G)
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}

M = 8
def hb(q): return 0.0 if q <= 0 or q >= 1 else float(-(q * math.log2(q) + (1 - q) * math.log2(1 - q)))
def est(s):
    out = {}
    for j in range(1, M + 1):
        n = 2 ** (j - 1); K = 2 * n
        ed = np.tan(np.arange(1, K) * np.pi / (2 * K))
        if K % 2 == 0: ed[K // 2 - 1] = 1.0                      # the corner, exactly; a value on an edge goes up
        cnt = np.bincount(np.searchsorted(ed, s, side="right"), minlength=K).astype(float); N = cnt.sum()
        a, b = cnt[0::2], cnt[1::2]; P = (a + b) / N; c = np.zeros(n)
        for p in range(n):
            t = a[p] + b[p]
            if t == 0: continue
            q = a[p] / t; h = hb(q) + (1 / (2 * t * math.log(2)) if 0 < q < 1 else 0.0)   # Miller-Madow, two cells
            c[p] = P[p] * (1 - h)
        out[j] = c
    return out
def shares(c):
    n = len(c); d = c.sum()
    if n < 4 or d <= 0: return d, float("nan"), float("nan"), float("nan")
    return d, (c[0] + c[-1]) / d, (c[n // 2 - 1] + c[n // 2]) / d, (c[0] / c[-1] if c[-1] > 0 else float("nan"))
# the model's E_j for d1 (runs/dgt/model.txt part 1)
E_D1 = {3: 0.9937, 4: 0.9793, 5: 0.9724, 6: 0.9707, 7: 0.9711, 8: 0.9719}
CLAIM = {"d1": [3, 4, 5, 6, 7, 8], "d2": [3], "d3": [3, 4, 5], "d4": [3, 4, 5]}
G1, G1b, G3 = [], [], []; n1 = n1b = n3 = 0; G2 = {}
def run(label, arms, claim, kids=False):
    global n1, n1b, n3
    for arm, s in arms.items():
        c = est(s)
        say(f"   {arm} N = {len(s)}: dD_j j=1..8: " + ", ".join(f"{c[j].sum():.3g}" for j in range(1, M + 1)))
        if arm == "T": continue
        cl = CLAIM.get(arm, []) if (claim and (not kids or arm == "d1")) else []
        corner = 0.0
        for j in range(3, M + 1):
            d, E, C, R = shares(c[j]); n = len(c[j]); corner += c[j][n // 2 - 1] + c[j][n // 2]
            tag = []
            if j in cl:
                n1 += 1; ok = E >= 0.85 and C <= 0.10
                if not ok: G1.append(f"{label} {arm} j={j} E={E:.4f} C={C:.4f}"); tag.append("G1 MISS")
                n3 += 1; okr = 0.85 <= R <= 1 / 0.85
                if not okr: G3.append(f"{label} {arm} j={j} R={R:.4f}"); tag.append("G3 MISS")
                if arm == "d1":
                    n1b += 1; okb = abs(E - E_D1[j]) <= 0.02
                    if not okb: G1b.append(f"{label} d1 j={j} E={E:.4f} vs {E_D1[j]}"); tag.append("G1(d1) MISS")
            mark = (" [claimed]" if j in cl else "") + (" " + ", ".join(tag) if tag else "")
            say(f"      j = {j}: dD = {d:.5f}   E = {E:.4f}   C = {C:.4f}   R = {R:.4f}{mark}")
        say(f"      corner loss j = 3..8: {corner:.2e} bits")
        if claim and not kids: G2[arm] = corner
        if arm in ("d1", "d2", "d3", "d4"):
            c5 = c[5]; say("      j = 5 profile c_(5,p), p = 0..15 (home to horizon): " + " ".join(f"{x:.1e}" for x in c5))

say("DGT run 1: where a word's bits go, digit by digit (plans/dgt-plan.md)")
for gps in (1245000000, 1258000000):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == SHA[gps]
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    arms = {"T": np.abs(Ls / Hs), "d1": (Hs * Hs) / (Ls * Ls)}
    for d in (2, 3, 4):
        k = n // d * d; arms[f"d{d}"] = (Hs[:k] ** 2).reshape(-1, d).sum(1) / (Ls[:k] ** 2).reshape(-1, d).sum(1)
    say(f"\n=== LIGO {gps}: sha256 as FDD run 1; {n} samples a channel" + ("" if gps == 1245000000 else " (reported)"))
    run(f"LIGO {gps}", arms, gps == 1245000000)
say("\n=== KiDS G9")
URL_ROWS = 600000
hdr = open(os.path.join(CACHE, "kids-g9-head.bin"), "rb").read()
cards = [hdr[i:i + 80].decode("ascii", "replace") for i in range(0, len(hdr), 80)]
ends = [i for i, c in enumerate(cards) if c.startswith("END")]; ext = cards[ends[0] + 1: ends[1]]
def kw(k): return next(c for c in ext if c.startswith(k.ljust(8) + "="))[10:].split("/")[0].strip().strip("'").strip()
width, nf = int(kw("NAXIS1")), int(kw("TFIELDS"))
SZ = {"E": 4, "D": 8, "J": 4, "K": 8, "I": 2, "B": 1, "L": 1, "A": 1}; DT = {"E": ">f4", "D": ">f8", "J": ">i4", "K": ">i8", "I": ">i2", "B": "u1", "L": "u1"}
cols, off = {}, 0
for k in range(1, nf + 1):
    name, form = kw(f"TTYPE{k}"), kw(f"TFORM{k}"); m_ = re.match(r"(\d*)([A-Z])", form); rep = int(m_.group(1) or 1); t = m_.group(2)
    cols[name] = (off, t, rep); off += SZ[t] * rep
rows = open(os.path.join(CACHE, f"kids-g9-rows-{URL_ROWS}.bin"), "rb").read()
assert hashlib.sha256(rows).hexdigest() == "91d89ea8ed066e7e82c436ce087f96c3369adda29ede7aa97226111687290020"
R = np.frombuffer(rows, dtype=np.uint8).reshape(URL_ROWS, width)
def col(nm):
    o, t, rep = cols[nm]; return R[:, o:o + SZ[t]].copy().view(DT[t]).ravel().astype(np.float64)
e1, e2, wt, fc = col("e1"), col("e2"), col("weight"), col("fitclass")
kp = (wt > 0) & (fc == 0); e1, e2 = e1[kp], e2[kp]; nz = (e1 != 0) & (e2 != 0); e1, e2 = e1[nz], e2[nz]
r0 = np.abs(e2 / e1); r0 = r0[r0 != 1.0]

say(f"   {len(r0)} galaxies (FDD's cuts, the exact ties at s = 1 set aside)")
run("KiDS", {"T": r0, "d1": r0 * r0}, True, kids=True)
say(f"\nG1 (ends): {n1 - len(G1)} of {n1} cells hold" + (": misses " + "; ".join(G1) if G1 else ""))
say(f"G1 (d1 against the law, 0.02): {n1b - len(G1b)} of {n1b} hold" + (": misses " + "; ".join(G1b) if G1b else ""))
say("G2 (corner loss <= 2e-3 bits, 1245000000): " + ", ".join(f"{a} {v:.2e}{'' if v <= 2e-3 else ' FAIL'}" for a, v in G2.items()))
say(f"G3 (R in [0.85, 1.176]): {n3 - len(G3)} of {n3} hold" + (": misses " + "; ".join(G3) if G3 else ""))
say(f"KGA: {'not killed' if not G1 and not G1b else 'KILLED'}")
say(f"KGB: {'not killed' if all(v <= 2e-3 for v in G2.values()) else 'KILLED'}")
say(f"KGC: {'not killed' if not G3 else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
