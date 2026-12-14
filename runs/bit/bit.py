"""BIT run 1 (plans/bit-plan.md): where a read's K goes, in bits. Predictions B1-B5 committed before this script.

Run from the repository's root:  python3 runs/bit/bit.py
Needs gwpy (GWOSC open data). Data cached outside the repo (BIT_CACHE), checked against FWD run 2's and ISO run 2's sha256.
"""
import os, re, math, hashlib, urllib.request
import numpy as np
from gwpy.timeseries import TimeSeries

CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
KS = [2, 4, 8, 16, 32, 64]
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

# ---------------------------------------------------------------- the data
def ligo():
    gps, dur = 1258000000, 512
    def fetch(det):
        path = os.path.join(CACHE, f"{det}-{gps}-{dur}.hdf5")
        if os.path.exists(path): return TimeSeries.read(path)
        ts = TimeSeries.fetch_open_data(det, gps, gps + dur, verbose=False); ts.write(path, overwrite=True); return ts
    h, l = fetch("H1"), fetch("L1")
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    say(f"LIGO {gps}: H1 sha256 {sh}"); say(f"LIGO {gps}: L1 sha256 {sl}")
    assert sh == "1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45", "H1 differs from FWD run 2"
    assert sl == "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc", "L1 differs from FWD run 2"
    def white(ts):
        w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
        return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)
    def iqr(x):
        a, b = np.percentile(x, [25, 75]); return b - a
    H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
    s = np.abs(L / H); s = s[np.isfinite(s)]
    say(f"LIGO: {len(s)} slopes |L/H| (whitened as FWD, IQR-scaled)")
    return s

def kids():
    URL = "https://kids.strw.leidenuniv.nl/DR3/KiDS_DR3.1_G9_ugri_shear.fits"; NROWS = 600000
    def rng_get(a, b, path):
        if not os.path.exists(path):
            req = urllib.request.Request(URL, headers={"Range": f"bytes={a}-{b}"})
            with urllib.request.urlopen(req, timeout=1800) as r: data = r.read()
            open(path, "wb").write(data)
        return open(path, "rb").read()
    hdr = rng_get(0, 57599, os.path.join(CACHE, "kids-g9-head.bin"))
    cards = [hdr[i:i + 80].decode("ascii", "replace") for i in range(0, len(hdr), 80)]
    ends = [i for i, c in enumerate(cards) if c.startswith("END")]
    start = -(-(ends[1] + 1) * 80 // 2880) * 2880
    ext = cards[ends[0] + 1: ends[1]]
    def kw(k): return next(c for c in ext if c.startswith(k.ljust(8) + "="))[10:].split("/")[0].strip().strip("'").strip()
    width, nf = int(kw("NAXIS1")), int(kw("TFIELDS"))
    SZ = {"E": 4, "D": 8, "J": 4, "K": 8, "I": 2, "B": 1, "L": 1, "A": 1}
    DT = {"E": ">f4", "D": ">f8", "J": ">i4", "K": ">i8", "I": ">i2", "B": "u1", "L": "u1"}
    cols, off = {}, 0
    for k in range(1, nf + 1):
        name, form = kw(f"TTYPE{k}"), kw(f"TFORM{k}"); m = re.match(r"(\d*)([A-Z])", form); rep = int(m.group(1) or 1); t = m.group(2)
        cols[name] = (off, t, rep); off += SZ[t] * rep
    assert off == width
    rows = rng_get(start, start + NROWS * width - 1, os.path.join(CACHE, f"kids-g9-rows-{NROWS}.bin"))
    sha = hashlib.sha256(rows).hexdigest(); say(f"KiDS G9: rows 0-{NROWS - 1} sha256 {sha}")
    assert sha == "91d89ea8ed066e7e82c436ce087f96c3369adda29ede7aa97226111687290020", "rows differ from ISO run 2"
    R = np.frombuffer(rows, dtype=np.uint8).reshape(NROWS, width)
    def col(n):
        o, t, rep = cols[n]; return R[:, o:o + SZ[t]].copy().view(DT[t]).ravel().astype(np.float64)
    e1, e2, wt, fc = col("e1"), col("e2"), col("weight"), col("fitclass")
    keep = (wt > 0) & (fc == 0); e1, e2 = e1[keep], e2[keep]
    nz = (e1 != 0) & (e2 != 0); e1, e2 = e1[nz], e2[nz]
    s = np.abs(e2 / e1)
    say(f"KiDS: kept {int(keep.sum())} (weight > 0, fitclass = 0), {int((~nz).sum())} dropped for an exact 0; {len(s)} slopes |e2/e1|")
    return s

# ---------------------------------------------------------------- the allocations
def cauchy(K): return [float(np.tan(j * np.pi / (2 * K))) for j in range(1, K)]
def chord(K): return [j / (K - j) for j in range(1, K)]
def doubling(K): return [2.0 ** (j - K / 2) for j in range(1, K)]
ALLOC = [("Cauchy", cauchy), ("chord", chord), ("doubling", doubling)]

def exact_shares(edges):
    F = lambda x: 1.0 if x == math.inf else 2 / math.pi * math.atan(x)
    e = [0.0] + list(edges) + [math.inf]; return [F(b) - F(a) for a, b in zip(e, e[1:])]
def ent(p):
    p = np.asarray(p, dtype=np.float64); p = p[p > 0]; return float(-(p * np.log2(p)).sum())
def counts_entropy(s_sorted, edges):
    idx = np.searchsorted(s_sorted, np.asarray(edges), side="right")
    c = np.diff(np.concatenate([[0], idx, [len(s_sorted)]])); return ent(c / c.sum()), c

# ---------------------------------------------------------------- B5: the Cauchy's edges with no pi
COUNT = {"sqrt": 0, "calls": 0}
def lay(K):
    """Edges tan(j*pi/2K), K = 2^n, from tan(pi/4) = 1 by half-angle steps, tangent addition and the exchange."""
    n = K.bit_length() - 1; halves = 0
    t = [0.0] * n; t[n - 1] = 1.0                    # t[k] = tan(2^k * step), step = pi/2K; 2^(n-1) * step = pi/4
    for k in range(n - 2, -1, -1):
        a = t[k + 1]; t[k] = a / (1.0 + math.sqrt(1.0 + a * a)); halves += 1
    def tj(j):
        acc = 0.0
        for k in range(n):
            if j >> k & 1:
                b = t[k]; acc = (acc + b) / (1.0 - acc * b)
        return acc
    edges = []
    for j in range(1, K):
        if j < K // 2: edges.append(tj(j))
        elif j == K // 2: edges.append(1.0)
        else: edges.append(1.0 / tj(K - j))
    return edges, halves

TRANS_MATH = ["sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh", "tanh", "exp", "expm1", "log",
              "log1p", "log2", "log10", "pow"]
TRANS_NP = ["sin", "cos", "tan", "arcsin", "arccos", "arctan", "arctan2", "sinh", "cosh", "tanh", "exp", "log", "log2",
            "log10", "power"]
def instrument(on, saved={}):
    if on:
        saved["sqrt"] = math.sqrt
        def sq(x, _f=saved["sqrt"]): COUNT["sqrt"] += 1; return _f(x)
        math.sqrt = sq
        for name in TRANS_MATH:
            f = getattr(math, name); saved["m" + name] = f
            def w(*a, _f=f): COUNT["calls"] += 1; return _f(*a)
            setattr(math, name, w)
        for name in TRANS_NP:
            f = getattr(np, name); saved["n" + name] = f
            def w(*a, _f=f, **k): COUNT["calls"] += 1; return _f(*a, **k)
            setattr(np, name, w)
    else:
        math.sqrt = saved["sqrt"]
        for name in TRANS_MATH: setattr(math, name, saved["m" + name])
        for name in TRANS_NP: setattr(np, name, saved["n" + name])

# ---------------------------------------------------------------- the run
if __name__ == "__main__":  # (14 Dec 2026, FDD) importing bit for ligo() and kids() no longer runs BIT run 1
    say("BIT run 1: the entropy of measured directions in K slots laid three ways, against log2 K")
    say("")
    say("exact deficits under the turn (log2 K minus the entropy of the K shares):")
    EXACT = {}
    for K in KS:
        row = []
        for name, f in ALLOC:
            d = math.log2(K) - ent(exact_shares(f(K))); EXACT[(name, K)] = d; row.append(f"{name} {d:.4f}")
        say(f"  K = {K:2d}: " + ", ".join(row))
    say("")

    B5_edges = {}
    ulp_max = {}
    for K in KS:
        ref = cauchy(K)
        COUNT["sqrt"] = COUNT["calls"] = 0
        instrument(True)
        try:
            edges, halves = lay(K)
        finally:
            instrument(False)
        u = max(abs(a - b) / math.ulp(b) for a, b in zip(edges, ref))
        B5_edges[K] = edges; ulp_max[K] = u
        say(f"B5 lay K = {K:2d}: {halves} half-angle steps, {COUNT['sqrt']} square roots, {COUNT['calls']} transcendental calls; "
            f"worst {u:.0f} ulps from numpy's tan(j pi/2K)")
        ulp_max[(K, "ok")] = (u <= 16 and COUNT["sqrt"] == halves and COUNT["calls"] == 0)
    say("")

    verdict = {k: True for k in ["B1", "B2", "B3", "B4", "B5"]}
    for label, get in [("LIGO", ligo), ("KiDS", kids)]:
        s = np.sort(get()); N = len(s)
        say(f"{label}: N = {N}; Miller's floor at K = 64: {(63) / (2 * N * math.log(2)):.2e} bits")
        for K in KS:
            res = {}
            for name, f in ALLOC:
                H, c = counts_entropy(s, f(K)); res[name] = (math.log2(K) - H, c)
            Hl, _ = counts_entropy(s, B5_edges[K])
            dC, dch, ddb = res["Cauchy"][0], res["chord"][0], res["doubling"][0]
            cC = res["Cauchy"][1] * K / N
            say(f"  K = {K:2d}: deficits Cauchy {dC:.5f}, chord {dch:.5f} (exact {EXACT[('chord', K)]:.5f}, off {dch - EXACT[('chord', K)]:+.5f}), "
                f"doubling {ddb:.5f} (exact {EXACT[('doubling', K)]:.5f}, off {ddb - EXACT[('doubling', K)]:+.5f}); "
                f"Cauchy slot shares x K {cC.min():.4f}-{cC.max():.4f}; laid edges' entropy off {abs((math.log2(K) - Hl) - dC):.1e}")
            if K == 2 and not all(abs(res[n][0]) <= 0.001 for n in res): verdict["B1"] = False
            if not dC < 0.005: verdict["B2"] = False
            if not abs(dch - EXACT[("chord", K)]) <= 0.005: verdict["B3"] = False
            if not abs(ddb - EXACT[("doubling", K)]) <= 0.01: verdict["B4"] = False
            if not (abs((math.log2(K) - Hl) - dC) <= 1e-12 and ulp_max[(K, "ok")]): verdict["B5"] = False
        say("")
    for k, ok in verdict.items(): say(f"{k}: {'not killed' if ok else 'KILLED'}")
    say(f"KB: {'not killed' if all(verdict.values()) else 'KILLED'}")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run1.txt"), "w").write("\n".join(out) + "\n")
