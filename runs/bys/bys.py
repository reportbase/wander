"""BYS run 1 (plans/bys-plan.md): a byte as a synthesis of eight reads, by parallax (the pivot moved) and by the
handover (the paint moved), on LIGO and KiDS. Predictions P1-P3 and kills KPA-KPC committed before this script.

Run from the repository's root:  python3 runs/bys/bys.py
The loaders are DGT's (FDD's LIGO functions taken by name; KiDS from BIT's cache), the KiDS ties at 1 kept.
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

say("BYS run 1: a byte as a synthesis of reads (plans/bys-plan.md)")

# ---- the parallax route's corners: the stage alone, by roots, built level by level -------------------------------
ROOTS = 0
def rt(t):
    global ROOTS; ROOTS += 1; return math.sqrt(1.0 + t * t)
INF = float("inf")
edge = {0: 0.0, 256: INF}; r = {0: 1.0, 256: INF}       # corner index j at heat share j/256
step = 256
while step > 1:
    half = step // 2
    for a in range(0, 256, step):
        b = a + step; ta, tb = edge[a], edge[b]
        if tb == INF: m = ta + r[a]                      # middle of (a, horizon)
        else: m = (ta * r[b] + tb * r[a]) / (r[a] + r[b])
        if a + half == 128: m = 1.0                      # the first corner: exactly 1 (a + r_a = 0 + 1 there anyway)
        edge[a + half] = m; r[a + half] = rt(m)
    step = half
mp.mp.dps = 50
worst = 0; P1 = []
for j in range(1, 256):
    ref = mp.tan(mp.pi * j / 512); e = edge[j]
    ulps = abs(mp.mpf(e) - ref) / mp.mpf(math.ulp(e)); worst = max(worst, float(ulps))
    if ulps > 4: P1.append((j, float(ulps)))
say(f"\nP1 the 255 corners by roots: worst {worst:.2f} ulps from 50-digit tan(j*pi/512); {ROOTS} square roots,"
    f" 0 transcendental calls" + (f"; over 4 ulps: {P1}" if P1 else ""))
E = np.array([edge[j] for j in range(1, 256)])

def parallax(s):
    """eight reads, each at the corner of the pivot the bits so far have reached; returns the bits as an (n, 8) array"""
    lo = np.zeros(len(s), dtype=np.int64); bits = np.zeros((len(s), 8), dtype=np.uint8); step = 128
    for k in range(8):
        c = E[lo + step - 1]                              # the pivot's corner: index lo + step
        b = (s >= c).astype(np.int64)                     # a value on a corner goes up
        bits[:, k] = b; lo += b * step; step //= 2
    return bits

def handover_exact(x):
    """the corner fixed at 1, the paint moved by the doubling map, exact in integers"""
    p, q = float(x).as_integer_ratio(); bs = []
    for _ in range(8):
        if p >= q: bs.append(1); p, q = p * p - q * q, 2 * p * q
        else: bs.append(0); p, q = 2 * p * q, q * q - p * p
        if p == 0: q = 1
    return bs

def handover_float(s):
    s = s.copy(); bits = np.zeros((len(s), 8), dtype=np.uint8)
    with np.errstate(divide="ignore", invalid="ignore"):
        for k in range(8):
            b = s >= 1.0; bits[:, k] = b
            s = np.where(b, 0.5 * (s - 1.0 / s), 2 * s / (1 - s * s))
            s = np.where(np.isfinite(s), s, np.inf)
    return bits

W = (1 << np.arange(7, -1, -1)).astype(np.int64)
KPB, KPC = [], []
def run(label, s):
    t = time.time()
    bp = parallax(s); byP = bp.astype(np.int64) @ W
    near = np.min(np.abs(s[:, None] - E[None, :]) / np.maximum(E[None, :], 1e-300), axis=1) if len(s) < 10 else None
    # nearness to a corner, by bisection (cheap): relative gap to the nearest corner
    i = np.clip(np.searchsorted(E, s), 1, 254)
    gap = np.minimum(np.abs(s - E[i - 1]) / E[i - 1], np.abs(s - E[i]) / E[i])
    say(f"\n=== {label}: {len(s)} slopes; parallax route {time.time() - t:.1f} s; slopes within 1e-14 of a corner:"
        f" {int((gap < 1e-14).sum())}")
    t = time.time(); mism_byte = mism_bit = 0; ex = np.zeros((len(s), 8), dtype=np.uint8)
    for n, x in enumerate(s):
        ex[n] = handover_exact(x)
    byH = ex.astype(np.int64) @ W
    d = byP != byH; dbit = (bp != ex).any(1)
    for n in np.flatnonzero(d):
        (KPB if gap[n] >= 1e-14 else []).append((label, float(s[n]), int(byP[n]), int(byH[n])))
    for n in np.flatnonzero(dbit & ~d):
        KPC.append((label, float(s[n])))
    say(f"   handover exact in integers: {time.time() - t:.0f} s; 0 roots, 0 calls")
    say(f"   P2 bytes differing (parallax against exact handover): {int(d.sum())}; P3 bits differing: {int((bp != ex).sum())}")
    bf = handover_float(s); byF = bf.astype(np.int64) @ W
    say(f"   reported: float64 handover's bytes differing from exact: {int((byF != byH).sum())};"
        f" first bit position of a difference: " +
        (str(int(np.argmax((bf != ex)[(bf != ex).any(1)][0]))) if (bf != ex).any() else "none"))
    c = np.bincount(byH, minlength=256); p = c / c.sum(); H = -(p[p > 0] * np.log2(p[p > 0])).sum()
    say(f"   reported: byte entropy {H:.6f} bits (deficit {8 - H:.2e}); slots used {int((c > 0).sum())};"
        f" slot 128 holds {int(c[128])} (ties at 1: {int((s == 1.0).sum())})")
    say(f"   reported: share of ones by read j = 1..8: " + " ".join(f"{x:.4f}" for x in ex.mean(0)))

for gps in (1245000000,):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == (
        "9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
        "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb")
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    run(f"LIGO {gps}", np.abs(Ls / Hs))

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
run("KiDS G9", np.abs(e2 / e1))

say(f"\nKPA: {'KILLED' if P1 else 'not killed'} (worst corner {worst:.2f} ulps)")
say(f"KPB: {'KILLED: ' + str(KPB[:5]) if KPB else 'not killed'}")
say(f"KPC: {'KILLED: ' + str(KPC[:5]) if KPC else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
