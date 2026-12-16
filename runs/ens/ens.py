"""ENS run 2 (plans/ens-plan.md): the parallax index on an endless stream. 32 contiguous LIGO segments of 512 s, slope by
slope in time order, laid into the parallax index (K = 2^16, edges fixed from K alone) and into an index balanced on the
stream's first 2^20 values. Predictions E1-E4 and kills KE1-KE4 committed before this script.

Run from the repository's root:  python3 runs/ens/ens.py
The loaders are FDD's (fetch, white, iqr taken by name), the index PBY's (the moved pivots, by roots alone).
"""
import ast, os, math, hashlib, time
import numpy as np
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(HERE, "..", "fdd", "fdd.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("fetch", "white", "iqr")]
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512; os.makedirs(CACHE, exist_ok=True)
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR)
exec(compile(ast.unparse(ast.Module(body=keep, type_ignores=[])), "fdd.py", "exec"), G)

say("ENS run 2: the parallax index on an endless stream (plans/ens-plan.md)")
INF = float("inf"); NB = 16; K = 1 << NB; M = 1 << 20; GPS0 = 1245000000; NSEG = 32

def parallax(s, nb=NB):
    """PBY's moved pivots: nb reads, each at the middle (in heat) of the slot kept so far, by roots alone."""
    n = len(s); a = np.zeros(n); b = np.full(n, INF); ra = np.ones(n); rb = np.full(n, INF)
    addr = np.zeros(n, dtype=np.int64)
    with np.errstate(invalid="ignore"):
        for k in range(nb):
            m = np.where(np.isinf(b), a + ra, (a * rb + b * ra) / (ra + rb))
            rm = np.sqrt(1.0 + m * m)
            up = s >= m
            addr = (addr << 1) | up
            a = np.where(up, m, a); ra = np.where(up, rm, ra)
            b = np.where(up, b, m); rb = np.where(up, rb, rm)
    return addr

# the 65,535 equal-heat edges by PBY's recurrence (one root each, no transcendental call), for E4's edge search
edge = {0: 0.0, K: INF}; r = {0: 1.0, K: INF}; step = K
while step > 1:
    half = step // 2
    for a_ in range(0, K, step):
        b_ = a_ + step; ta, tb = edge[a_], edge[b_]
        m = ta + r[a_] if tb == INF else (ta * r[b_] + tb * r[a_]) / (r[a_] + r[b_])
        edge[a_ + half] = m; r[a_ + half] = math.sqrt(1.0 + m * m)
    step = half
E = np.array([edge[j] for j in range(1, K)])

def shortfall(c):
    c = c[c > 0]; p = c / c.sum(); return math.log2(K) + float((p * np.log2(p)).sum())
def miller(n): return (K - 1) / (2 * n * math.log(2))

# the stream, segment by segment
cnt = {nm: np.zeros(K, dtype=np.int64) for nm in ("parallax", "sample-edge", "ln-extremes")}
checks = [1 << k for k in range(20, 27)]; at = {}; N = 0
sample_edges = lnlo = lnhi = None; seg_rows = []; kE4 = 0; onedge = 0; reads = roots = 0; t_par = 0.0
def bins(nm, s):
    if nm == "sample-edge": return np.searchsorted(sample_edges, s, side="right")
    return np.minimum(((np.log(s) - lnlo) / (lnhi - lnlo) * K).astype(np.int64).clip(0), K - 1)

for k in range(NSEG):
    gps = GPS0 + DUR * k
    try:
        h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    except Exception as e:
        say(f"segment {k} (GPS {gps}): not served, skipped ({type(e).__name__}: {str(e)[:80]})"); continue
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    nan_h, nan_l = int(np.isnan(h.value).sum()), int(np.isnan(l.value).sum())
    if nan_h or nan_l:   # (run 2: a segment with a gap is not served; run 1 stopped on one)
        say(f"segment {k:2d} GPS {gps}: a gap (H1 {nan_h}, L1 {nan_l} samples NaN of {len(h.value)}), skipped as not served"); continue
    if k == 0:
        assert (sh, sl) == ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                            "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"), "first segment is not FDD's"
    Hs, Ls = G["white"](h), G["white"](l); n_ = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n_] / G["iqr"](Hs[:n_]), Ls[:n_] / G["iqr"](Ls[:n_])
    s = np.abs(Ls / Hs)
    if not np.all(np.isfinite(s)) or np.any(s <= 0):
        bad = ~np.isfinite(s) | (s <= 0); say(f"segment {k}: {int(bad.sum())} slopes not finite or zero, dropped"); s = s[~bad]
    t = time.time(); addr = parallax(s); t_par += time.time() - t; reads += NB * len(s); roots += NB * len(s)
    srch = np.searchsorted(E, s, side="right"); exact = np.isin(s, E); onedge += int(exact.sum())
    kE4 += int(((addr != srch) & ~exact).sum())
    if sample_edges is None:   # the rival's edges: the quantiles of the stream's first M slopes, then fixed
        first = np.sort(s[:M]); sample_edges = first[(np.arange(1, K) * M) // K]
        lnlo, lnhi = math.log(first[0]), math.log(first[-1])
    seg = {"parallax": addr, "sample-edge": bins("sample-edge", s), "ln-extremes": bins("ln-extremes", s)}
    c1 = np.bincount(addr, minlength=K); sf1 = shortfall(c1)
    seg_rows.append((k, gps, len(s), float(np.median(s)), sf1, miller(len(s)), sh[:12], sl[:12]))
    # the counts at each checkpoint, splitting the segment where N crosses one
    pos = 0
    while pos < len(s):
        nxt = next((c for c in checks if c > N), None)
        take = len(s) - pos if nxt is None else min(len(s) - pos, nxt - N)
        for nm in cnt: cnt[nm] += np.bincount(seg[nm][pos:pos + take], minlength=K)
        N += take; pos += take
        if nxt is not None and N == nxt: at[N] = {nm: shortfall(cnt[nm]) for nm in cnt} | {"max": cnt["parallax"].max() / (N / K),
                                                                                              "min": cnt["parallax"].min() / (N / K)}
    say(f"segment {k:2d} GPS {gps}: {len(s)} slopes, median s {np.median(s):.4f}, parallax shortfall {sf1:.5f}"
        f" (Miller {miller(len(s)):.5f}, ratio {sf1 / miller(len(s)):.2f}); H1 {sh[:12]}, L1 {sl[:12]}")
at["whole"] = {nm: shortfall(cnt[nm]) for nm in cnt} | {"max": cnt["parallax"].max() / (N / K), "min": cnt["parallax"].min() / (N / K)}

say(f"\nThe stream: {N} slopes from {len(seg_rows)} segments ({len(seg_rows) * DUR / 3600:.2f} hours)")
say(f"Work: {reads // N} reads and {roots // N} roots a slope, 0 transcendental calls, every slope alike; {t_par:.1f} s in all")
say(f"E4: slopes whose parallax address differs from the edge search, off an edge: {kE4}; lying exactly on an edge: {onedge}")
say("\nShortfall from 16 bits at each checkpoint (Miller's is chance about equal heat):")
say(f"{'N':>12} {'Miller':>9} {'parallax':>9} {'ratio':>6} {'sample-edge':>11} {'ln-extremes':>11} {'max/mean':>8} {'min/mean':>8}")
KE1 = []
for key in checks + ["whole"]:
    if key not in at: continue
    n = N if key == "whole" else key; row = at[key]; mi = miller(n)
    say(f"{('whole ' + str(n)) if key == 'whole' else n:>12} {mi:9.6f} {row['parallax']:9.6f} {row['parallax'] / mi:6.2f}"
        f" {row['sample-edge']:11.6f} {row['ln-extremes']:11.4f} {row['max']:8.3f} {row['min']:8.3f}")
    if row["parallax"] > 2 * mi: KE1.append(key)
rebuilt = sum(c for c in checks if c <= N) + N   # a balanced index rebuilt (all values re-sorted) at each doubling and at the end
say(f"\nReported: a balanced index rebuilt at each doubling is even by construction and re-sorts {rebuilt} values over the stream"
    f" ({rebuilt / N:.2f} a slope, growing as log N if it is kept even between doublings too); the parallax index re-sorts none")
ratio_whole = at["whole"]["sample-edge"] / at["whole"]["parallax"]
say(f"Sample-edge against parallax at the whole stream: {at['whole']['sample-edge']:.6f} against {at['whole']['parallax']:.6f}"
    f" ({ratio_whole:.1f} times); the sample's own chance, (K - 1)/(2M ln 2) = {miller(M):.4f}")
ok3 = sum(1 for row in seg_rows if row[4] <= 2 * row[5]); share3 = ok3 / len(seg_rows)
say(f"E3: segments within twice Miller's: {ok3} of {len(seg_rows)} ({100 * share3:.1f}%)")
for row in seg_rows:
    if row[4] > 2 * row[5]: say(f"    outside: segment {row[0]} (GPS {row[1]}), ratio {row[4] / row[5]:.2f}, median s {row[3]:.4f}")
med = [row[3] for row in seg_rows]
say(f"Reported: the segments' median slopes run from {min(med):.4f} to {max(med):.4f} (the stage's corner is 1)")

kills = {"KE1": bool(KE1), "KE2": ratio_whole < 4, "KE3": share3 < 0.9, "KE4": kE4 > 0}
say("\nKills: " + ", ".join(f"{k} {'KILLED' if v else 'not killed'}" for k, v in kills.items())
    + (f" (KE1 at {KE1})" if KE1 else ""))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run2.txt"), "w").write("\n".join(out) + "\n")
