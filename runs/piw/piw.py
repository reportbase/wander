"""PIW run 1 (plans/piw-plan.md): the parallax index at work. Two LIGO streams addressed apart by parallax (24 reads
a slope, PBY's), then merged by address and searched through the index. Predictions P1-P4 and kills KPA-KPD committed
before this script.

Run from the repository's root:  python3 runs/piw/piw.py
Loaders as PBY's; LIGO 1258000000's sha256 as BIT run 1.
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



say("PIW run 1: the parallax index at work (plans/piw-plan.md)")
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


import bisect
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}
def ligo(gps):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == SHA[gps]
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    return np.abs(Ls / Hs)

def shortfall(c):
    p = c[c > 0] / c.sum(); return math.log2(len(c)) + (p * np.log2(p)).sum()
def miller(K, N): return (K - 1) / (2 * N * math.log(2))
K16 = 1 << 16
KPA, KPB, KPC, KPD = [], [], [], []

def work(la, A, lb, B, predicted):
    NA, NB = len(A), len(B)
    say(f"\n=== {la} ({NA}) and {lb} ({NB}), addressed apart")
    t = time.time(); aA = parallax(A)[0]; aB = parallax(B)[0]; tp = time.time() - t
    say(f"   parallax addresses, 24 reads a slope, each stream by itself: {tp:.2f} s, 0 transcendental calls")
    # P1 the merge
    U = np.concatenate([A, B]); aU = np.concatenate([aA, aB]); o = np.lexsort((U, aU))
    same = np.array_equal(U[o], np.sort(U))
    say(f"   P1 merged by address then value equals numpy's sort of the two together: {same}")
    if predicted and not same: KPA.append((la, lb))
    # P2 the union balanced
    c = np.bincount(aU >> 8, minlength=K16); sf, mil = shortfall(c), miller(K16, NA + NB)
    say(f"   P2 the union's 16-bit shortfall {sf:.4e} bits; Miller's {mil:.4e} (ratio {sf / mil:.2f})")
    for nm, x, ax in ((la, A, aA), (lb, B, aB)):
        cc = np.bincount(ax >> 8, minlength=K16); say(f"      reported: {nm} alone {shortfall(cc) / miller(K16, len(x)):.2f} times Miller's")
    if predicted and sf > 2 * mil: KPB.append((la, lb, sf / mil))
    # reported: quantile edges sent from one stream to the other
    for (nf, X), (nt, Y) in (((la, A), (lb, B)), ((lb, B), (la, A))):
        Xs = np.sort(X); edges = Xs[(np.arange(1, K16) * len(X)) // K16]
        cc = np.bincount(np.searchsorted(edges, Y, side="right"), minlength=K16)
        say(f"      reported: {nf}'s 16-bit quantile edges sent to {nt}: shortfall {shortfall(cc) / miller(K16, len(Y)):.2f}"
            f" times Miller's (parallax's edges on {nt}: the same edges as on every stream)")
    # P3 and P4 the look-up: B's values as queries on A, through A's 16-bit index
    s16 = aA >> 8; oA = np.lexsort((A, s16)); Av = A[oA].tolist()
    off = np.concatenate([[0], np.cumsum(np.bincount(s16, minlength=K16))]).tolist()
    qslot = (aB >> 8).tolist(); Bl = B.tolist(); As = np.sort(A)
    t = time.time(); pred = np.empty(NB); succ = np.empty(NB); out_ = 0; comps = 0
    for i in range(NB):
        q = Bl[i]; lo, hi = off[qslot[i]], off[qslot[i] + 1]
        j = bisect.bisect_right(Av, q, lo, hi); comps += (hi - lo).bit_length()
        if j == lo: out_ += 1                              # no value of the slot at or below q: step to the slot before
        pred[i] = Av[j - 1] if j > 0 else -np.inf          # the slot before's last value is the one just before lo
        succ[i] = Av[j] if j < NA else np.inf              # past the slot: the next slot's first value
    tl = time.time() - t
    k = np.searchsorted(As, B, side="right")
    bp = np.where(k > 0, As[np.maximum(k - 1, 0)], -np.inf); bs = np.where(k < NA, As[np.minimum(k, NA - 1)], np.inf)
    near = np.where(B - pred <= succ - B, pred, succ); bnear = np.where(B - bp <= bs - B, bp, bs)
    bad = int((pred != bp).sum() + (succ != bs).sum() + (near != bnear).sum())
    say(f"   P3 look-ups through the index differing from bisection (predecessor, successor, nearest): {bad} [{tl:.1f} s]")
    if predicted and bad: KPC.append((la, lb, bad))
    lam = NA / K16; exp = (1 - math.exp(-lam)) / lam; share = out_ / NB
    say(f"   P4 queries stepping out of their slot: {share * 100:.3f}%; (1 - e^-lam)/lam = {exp * 100:.3f}% at lam {lam:.2f}"
        f" (ratio {share / exp:.3f})")
    if predicted and not (0.8 * exp <= share <= 1.2 * exp): KPD.append((la, lb, share, exp))
    say(f"      reported: comparisons inside the slot {comps / NB:.2f} a query (plus 16 reads for its address),"
        f" against bisection's {math.log2(NA):.2f}")
    rank_pred = NA * np.arctan(B) * (2 / math.pi)
    err = rank_pred - k
    say(f"      reported: the stage's rank N_A*phi(q) against the true rank: RMS error {np.sqrt((err ** 2).mean()):.0f}"
        f" (chance level for an exact Cauchy stream sqrt(N_A/6) = {math.sqrt(NA / 6):.0f}); mean {err.mean():+.0f}")

A = ligo(1245000000); B = ligo(1258000000)
work("LIGO 1245000000", A, "LIGO 1258000000", B, True)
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
e1, e2 = e1, e2
S = np.abs(e2 / e1)
work("KiDS even rows", S[0::2], "KiDS odd rows", S[1::2], False)

say(f"\nKPA: {'KILLED: ' + str(KPA) if KPA else 'not killed'}")
say(f"KPB: {'KILLED: ' + str(KPB) if KPB else 'not killed'}")
say(f"KPC: {'KILLED: ' + str(KPC) if KPC else 'not killed'}")
say(f"KPD: {'KILLED: ' + str(KPD) if KPD else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
