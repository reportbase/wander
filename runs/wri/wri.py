"""WRI run 1 (plans/wri-plan.md): the write's information, on LIGO and KiDS.
Predictions W1-W3 and kills KWA, KWB, KWC committed before this script; the numbers in runs/wri/model.txt.

Run from the repository's root:  python3 runs/wri/wri.py
Part 1: each arm's values laid in the stage's K equal-heat slots (edges tan(j pi / 2K), the corner exactly 1, a value on
an edge goes up), D_K = log2 K - H_K, plug-in with Miller-Madow (FDD's rule). Part 2: the turn's faces b = [|L/H| > 1],
summed over blocks of n consecutive samples (time order) and after a shuffle (seed 20261226); the sums' plug-in entropy
with Miller-Madow. LIGO by FDD's loader taken by name; KiDS from BIT's cache as FDD reads it.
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
KS = [3, 4, 5, 8, 16, 64, 256]
# the model's numbers, recomputed from the plan's formula (mpmath, 30 digits)
mp.mp.dps = 30
def cdf(arm):
    if arm == "T": return lambda s: 2 / mp.pi * mp.atan(s)
    k = mp.mpf(int(arm[1])) / 2; return lambda s: mp.betainc(k, k, 0, s / (1 + s), regularized=True)
def DKm(arm, K):
    F = cdf(arm); e = [mp.mpf(0)] + [F(mp.tan(j * mp.pi / (2 * K))) for j in range(1, K)] + [mp.mpf(1)]
    return float(mp.fsum((e[i + 1] - e[i]) * mp.log(K * (e[i + 1] - e[i]), 2) for i in range(K)))
DINF = {"T": 0.0, "d1": 0.54311, "d2": 0.032286, "d3": 0.016927, "d4": 0.074445}
MOD = {a: {K: (0.0 if a == "T" else DKm(a, K)) for K in KS} for a in DINF}
def edges(K):
    e = np.tan(np.arange(1, K) * np.pi / (2 * K))
    if K % 2 == 0: e[K // 2 - 1] = 1.0                      # the corner, exactly
    return e
def Dhat(s, K):
    c = np.bincount(np.searchsorted(edges(K), s, side="right"), minlength=K).astype(float); N = c.sum()
    p = c[c > 0] / N; H = -np.sum(p * np.log2(p)) + (len(p) - 1) / (2 * N * math.log(2)); return math.log2(K) - H
def judge(d, m):
    if m >= 3e-3: return abs(d - m) <= 0.15 * m, "15%"
    if m < 3e-4: return abs(d) <= 1e-3, "abs"
    return None, "none"
def mmH(S, n):
    c = np.bincount(S, minlength=n + 1).astype(float); B = c.sum(); p = c[c > 0] / B
    return -np.sum(p * np.log2(p)) + (len(p) - 1) / (2 * B * math.log(2))
SB = {1: (1.0, 1.0), 2: (1.4986, 1.5013), 4: (2.0277, 2.0335), 16: (3.0394, 3.0534), 64: (4.0320, 4.0607),
      256: (5.0191, 5.0740), 1024: (5.9790, 6.0958)}
SX = {1: 1.0, 2: 1.5, 4: 2.0306, 16: 3.0465, 64: 4.0471, 256: 5.0471, 1024: 6.0471}

say("WRI run 1: the write's information (plans/wri-plan.md)")
W1 = []; W1n = 0; W2 = {}; W3 = []
def part1(label, arms, claim):
    global W1n
    say(f"   part 1, D_K (bits) at K = {KS}, model in brackets" + ("" if claim else " (reported)"))
    res = {}
    for arm, s in arms.items():
        d = {K: Dhat(s, K) for K in KS}; res[arm] = d; parts = []
        for K in KS:
            ok, how = judge(d[K], MOD[arm][K]); tag = ""
            if claim and ok is not None:
                W1n += 1
                if not ok: W1.append(f"{label} {arm} K={K} {d[K]:.5f} against {MOD[arm][K]:.5f} ({how})"); tag = " MISS"
            elif ok is False: tag = " (off)"
            parts.append(f"{d[K]:.5f} [{MOD[arm][K]:.4g}]{tag}")
        say(f"     {arm:3s} N = {len(s)}: " + ", ".join(parts))
        if arm != "T": say(f"          D_256/D_inf = {d[256] / DINF[arm]:.3f} (model {MOD[arm][256] / DINF[arm]:.3f})")
    return res
for gps in (1245000000, 1258000000):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == SHA[gps]
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    arms = {"T": np.abs(Ls / Hs), "d1": (Hs * Hs) / (Ls * Ls)}
    for d in (2, 3, 4):
        k = n // d * d; arms[f"d{d}"] = (Hs[:k] ** 2).reshape(-1, d).sum(1) / (Ls[:k] ** 2).reshape(-1, d).sum(1)
    say(f"\n=== LIGO {gps}: sha256 as FDD run 1; {n} samples a channel")
    r = part1(f"LIGO {gps}", arms, gps == 1245000000)
    ratio = {a: r[a][256] / DINF[a] for a in ("d1", "d2", "d3", "d4")}
    W2[gps] = min(ratio, key=ratio.get) == "d1" and ratio["d1"] < 0.95 and all(ratio[a] >= 0.95 for a in ("d2", "d3", "d4"))
    say(f"   W2 D_256/D_inf: " + ", ".join(f"{a} {v:.3f}" for a, v in ratio.items()) + f"; lowest d1 and below 0.95 for d1 only: {W2[gps]}"
        + ("" if gps == 1245000000 else " (reported)"))
    b = (np.abs(Ls) > np.abs(Hs)).astype(np.int64)
    say(f"   part 2, the turn's faces: {len(b)}, share up {b.mean():.6f}")
    bs = np.random.default_rng(20261226).permutation(b)
    for nm, bb in (("time order", b), ("shuffled", bs)):
        parts = []
        for nn in SB:
            B = len(bb) // nn; S = bb[:B * nn].reshape(B, nn).sum(1); H = mmH(S, nn); ok = SB[nn][0] - 1e-12 <= H <= SB[nn][1] + 1e-12
            if not ok: W3.append(f"{gps} {nm} n={nn} {H:.4f} not in {SB[nn]}")
            v = S.var() / (nn / 4) if nn > 1 else float("nan")
            parts.append(f"n={nn} {H:.4f}{'' if ok else ' OUT'}" + (f" (var/binomial {v:.3f})" if nn > 1 else ""))
        say(f"     {nm}: " + "; ".join(parts))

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
part1("KiDS", {"T": r0, "d1": r0 * r0}, True)
k2 = len(e1) // 2 * 2
part1("KiDS d2", {"d2": (e2[:k2] ** 2).reshape(-1, 2).sum(1) / (e1[:k2] ** 2).reshape(-1, 2).sum(1)}, False)

say(f"\nW1: {'held' if not W1 else 'FAILED'} ({len(W1)} of {W1n} claimed numbers missed)" + (": " + "; ".join(W1) if W1 else ""))
say(f"W2: {'held' if W2[1245000000] else 'FAILED'} on 1245000000 (1258000000 reported: {W2[1258000000]})")
say(f"W3: {len(W3)} of 28 out" + (": " + "; ".join(W3) if W3 else ""))
say(f"KWA: {'not killed' if not W1 else 'KILLED'}")
say(f"KWB: {'not killed' if W2[1245000000] else 'KILLED'}")
say(f"KWC: {'not killed' if len(W3) < 3 else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
