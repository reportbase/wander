"""PBY run 1 (plans/pby-plan.md): parallax organizes bytes. Each slope gets a 24-bit address from 24 reads, each read
from a moved pivot whose corner is the equal-heat middle of the slot kept so far, by roots alone. Checked: exact,
ordered, balanced. Predictions P1-P4 and kills KPA-KPD committed before this script.

Run from the repository's root:  python3 runs/pby/pby.py
The loaders are BYS's (FDD's LIGO functions taken by name; KiDS from BIT's cache), the KiDS ties at 1 kept.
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


say("PBY run 1: parallax organizes bytes (plans/pby-plan.md)")
INF = float("inf"); NB = 24

def parallax(s, nb=NB, keep=False):
    """nb reads, each at the middle (in heat) of the slot kept so far; the slot's edges a, b and roots ra, rb carried.
    Returns the address, the final slot's edges, and (keep) the corner met at each read."""
    n = len(s); a = np.zeros(n); b = np.full(n, INF); ra = np.ones(n); rb = np.full(n, INF)
    addr = np.zeros(n, dtype=np.int64); met = np.zeros((n, nb)) if keep else None
    with np.errstate(invalid="ignore"):
        for k in range(nb):
            m = np.where(np.isinf(b), a + ra, (a * rb + b * ra) / (ra + rb))
            rm = np.sqrt(1.0 + m * m)
            if keep: met[:, k] = m
            up = s >= m                                    # a value on a corner goes up
            addr = (addr << 1) | up
            a = np.where(up, m, a); ra = np.where(up, rm, ra)
            b = np.where(up, b, m); rb = np.where(up, rb, rm)
    return addr, a, b, met

# ---- P1: the deep corners ----------------------------------------------------------------------------------------
mp.mp.dps = 40
def ulps(e, j, depth):
    ref = mp.tan(mp.pi * j / (1 << (depth + 1)))
    return float(abs(mp.mpf(e) - ref) / mp.mpf(math.ulp(e)))
t = time.time()
edge = {0: 0.0, 1 << 16: INF}; r = {0: 1.0, 1 << 16: INF}; step = 1 << 16; roots = 0
while step > 1:
    half = step // 2
    for a_ in range(0, 1 << 16, step):
        b_ = a_ + step; ta, tb = edge[a_], edge[b_]
        m = ta + r[a_] if tb == INF else (ta * r[b_] + tb * r[a_]) / (r[a_] + r[b_])
        edge[a_ + half] = m; r[a_ + half] = math.sqrt(1.0 + m * m); roots += 1
    step = half
w16 = max(ulps(edge[j], j, 16) for j in range(1, 1 << 16))
say(f"\nP1 depth 16: all 65,535 corners built by the recurrence ({roots} roots, 0 calls): worst {w16:.2f} ulps"
    f" from 40-digit tan(j*pi/2^17) [{time.time() - t:.0f} s]")
E8 = np.array([edge[j << 8] for j in range(1, 256)])   # the first byte's corners, for the check that they are BYS's

# ---- loaders and the checks per stream ----------------------------------------------------------------------------
TWO_PI = 2 / math.pi
def reference(s, n):
    """floor(2^n * (2/pi) * arctan s): float64 first, 40 digits where it lies within 1e-9 of an edge"""
    u = np.arctan(s) * TWO_PI * (1 << n); f = np.floor(u).astype(np.int64)
    near = np.flatnonzero(np.abs(u - np.round(u)) < 1e-6)
    for i in near:
        f[i] = int(mp.floor(mp.atan(mp.mpf(float(s[i]))) * 2 / mp.pi * (1 << n)))
    return f, len(near)

def shortfall(c):
    p = c[c > 0] / c.sum(); return math.log2(len(c)) + (p * np.log2(p)).sum()

def handover_float(s, n):
    s = s.copy(); addr = np.zeros(len(s), dtype=np.int64)
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        for k in range(n):
            b = s >= 1.0; addr = (addr << 1) | b
            s = np.where(b, 0.5 * (s - 1.0 / s), 2 * s / (1 - s * s))
            s = np.where(np.isfinite(s), s, np.inf)
    return addr

KPA, KPB, KPC, KPD = [], [], [], []
def run(label, s, deep_check):
    N = len(s); say(f"\n=== {label}: {N} slopes")
    t = time.time(); addr, a, b, _ = parallax(s); tp = time.time() - t
    t = time.time(); srt = np.sort(s); tn = time.time() - t
    say(f"   parallax, 24 reads a slope: {tp:.2f} s, 24 roots a slope, 0 transcendental calls (numpy's sort: {tn:.2f} s)")
    assert np.array_equal(addr >> 16, (np.searchsorted(E8, s, side="right")))   # first byte = BYS's table
    if deep_check:
        rng = np.random.default_rng(1665); pick = rng.choice(N, 100000, replace=False)
        ad, _, _, met = parallax(s[pick], keep=True); worst = 0.0; seen = {}
        for row in range(len(pick)):
            for k in range(NB):
                pre = int(ad[row] >> (NB - k)); j = (2 * pre + 1) << (NB - 1 - k)     # corner index at depth 24
                seen[j] = met[row, k]
        t = time.time()
        for j, e in seen.items():
            u = ulps(e, j, NB); worst = max(worst, u)
            if u > 16: KPA.append((j, u))
        say(f"P1 depth 24: {len(seen)} distinct corners met by 100,000 random slopes: worst {worst:.2f} ulps"
            f" [{time.time() - t:.0f} s]")
    for n in (8, 16, 24):
        an = addr >> (NB - n); ref, nnear = reference(s, n)
        _, a_n, b_n, _ = parallax(s, nb=n)
        with np.errstate(invalid="ignore"):
            gap = np.minimum(np.abs(s - a_n) / np.where(a_n > 0, a_n, 1), np.where(np.isinf(b_n), np.inf, np.abs(b_n - s) / b_n))
        near = gap < 1e-13; diff = an != ref
        bad = np.flatnonzero(diff & ~near)
        KPB.extend((label, n, float(s[i])) for i in bad[:5])
        c = np.bincount(an, minlength=1 << n)
        msg = (f"   n = {n}: P2 addresses differing from the reference: {int(diff.sum())} (off the edges {len(bad)});"
               f" within 1e-13 of an edge {int(near.sum())} (ties at 1: {int((s == 1.0).sum())}); 40-digit rechecks {nnear}")
        say(msg)
        hf = handover_float(s, n)
        say(f"          reported: float64 handover's addresses differing from the reference: {int((hf != ref).sum())}")
        if n <= 16:
            K = 1 << n; mil = (K - 1) / (2 * N * math.log(2)); sf = shortfall(c)
            say(f"          P4 shortfall {sf:.3e} bits; Miller's {mil:.3e} (ratio {sf / mil:.2f}); loads max/mean"
                f" {c.max() / (N / K):.3f}, min/mean {c.min() / (N / K):.3f}, empty {int((c == 0).sum())}")
            if label.startswith("LIGO") and sf > 2 * mil: KPD.append((label, n, sf / mil))
            smax, lmin, lmax = s.max(), math.log(s.min()), math.log(s.max())
            rivals = {"equal steps in s": np.minimum((s / smax * K).astype(np.int64), K - 1),
                      "equal steps in ln s": np.minimum(((np.log(s) - lmin) / (lmax - lmin) * K).astype(np.int64), K - 1),
                      "the data's quantiles": np.minimum(np.searchsorted(srt, s, side="right") * K // (N + 1), K - 1)}
            for nm, bk in rivals.items():
                cc = np.bincount(bk, minlength=K)
                say(f"          reported rival, {nm}: shortfall {shortfall(cc):.3e}; max/mean {cc.max() / (N / K):.1f},"
                    f" empty {int((cc == 0).sum())}")
    o = np.argsort(s, kind="stable"); dec = int((np.diff(addr[o]) < 0).sum())
    t = time.time(); o2 = np.lexsort((s, addr)); same = np.array_equal(s[o2], srt); tb = time.time() - t
    say(f"   P3 decreases of the 24-bit address over the sorted stream: {dec}; sort by address then within the slot"
        f" equals numpy's: {same} ({tb:.2f} s)")
    if dec or not same: KPC.append((label, dec, same))

h, l = G["fetch"]("H1", 1245000000), G["fetch"]("L1", 1245000000)
assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == (
    "9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb")
Hs, Ls = G["white"](h), G["white"](l); n_ = min(len(Hs), len(Ls)) // 2 * 2
Hs, Ls = Hs[:n_] / G["iqr"](Hs[:n_]), Ls[:n_] / G["iqr"](Ls[:n_])
run("LIGO 1245000000", np.abs(Ls / Hs), True)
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
run("KiDS G9", np.abs(e2 / e1), False)

if w16 > 16: KPA.append(("depth 16", w16))
say(f"\nKPA: {'KILLED: ' + str(KPA[:5]) if KPA else 'not killed'}")
say(f"KPB: {'KILLED: ' + str(KPB[:5]) if KPB else 'not killed'}")
say(f"KPC: {'KILLED: ' + str(KPC) if KPC else 'not killed'}")
say(f"KPD: {'KILLED: ' + str(KPD) if KPD else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
