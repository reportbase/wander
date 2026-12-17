"""ENS run 4 (plans/ens-plan.md): a stream that leans. Run 3's 32 LIGO segments read as FDD's ratios of totals,
s = (sum of d squares of H) / (sum of d squares of L), d = 2 and 6 (F(d, d) for normal noise), laid into the parallax
index (K = 2^16, edges from K alone) and an index balanced on each arm's first 2^20 values. Predictions L1-L3 and kills
KL1-KL3 committed before this script.

Run from the repository's root:  python3 runs/ens/ens4.py
The loaders are FDD's (fetch, white, iqr), the index PBY's (parallax, taken by name from runs/ens/ens.py).
"""
import ast, os, math, time
import numpy as np
from scipy.special import betainc
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
def take(path, names):
    src = open(path).read()
    return [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in names]
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512; os.makedirs(CACHE, exist_ok=True)
INF = float("inf"); NB = 16; K = 1 << NB; M = 1 << 20; GPS0 = 1243394048; NSEG = 32; ARMS = (2, 6)
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR, INF=INF, NB=NB)
body = take(os.path.join(HERE, "..", "fdd", "fdd.py"), ("fetch", "white", "iqr")) + take(os.path.join(HERE, "ens.py"), ("parallax",))
exec(compile(ast.unparse(ast.Module(body=body, type_ignores=[])), "taken", "exec"), G)
parallax = G["parallax"]

say("ENS run 4: a stream that leans (plans/ens-plan.md)")
edge = {0: 0.0, K: INF}; r = {0: 1.0, K: INF}; step = K
while step > 1:
    half = step // 2
    for a_ in range(0, K, step):
        b_ = a_ + step; ta, tb = edge[a_], edge[b_]
        m = ta + r[a_] if tb == INF else (ta * r[b_] + tb * r[a_]) / (r[a_] + r[b_])
        edge[a_ + half] = m; r[a_ + half] = math.sqrt(1.0 + m * m)
    step = half
E = np.array([edge[j] for j in range(1, K)])
def model_lean(d):
    p = np.diff(np.concatenate([[0.0], betainc(d / 2, d / 2, E / (1 + E)), [1.0]])); p = p[p > 0]
    return NB + float((p * np.log2(p)).sum())
D16 = {d: model_lean(d) for d in ARMS}
say("The model's lean D_16: " + ", ".join(f"d = {d} {D16[d]:.6f}" for d in ARMS))
def shortfall(c):
    c = c[c > 0]; p = c / c.sum(); return math.log2(K) + float((p * np.log2(p)).sum())
def miller(n): return (K - 1) / (2 * n * math.log(2))

A = {d: dict(cnt={nm: np.zeros(K, dtype=np.int64) for nm in ("parallax", "sample-edge")}, N=0, at={}, se=None,
             segs=[], kL3=0, onedge=0, meds=[], vals=[], leans=[]) for d in ARMS}
for k in range(NSEG):
    gps = GPS0 + DUR * k
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    if np.isnan(h.value).any() or np.isnan(l.value).any():
        say(f"segment {k} GPS {gps}: a gap, skipped"); continue
    H, L = G["white"](h), G["white"](l); n = min(len(H), len(L)) // 2 * 2
    H, L = H[:n] / G["iqr"](H[:n]), L[:n] / G["iqr"](L[:n])
    line = f"segment {k:2d} GPS {gps}:"
    for d in ARMS:
        a = A[d]; kk = n // d * d
        s = (H[:kk] ** 2).reshape(-1, d).sum(1) / (L[:kk] ** 2).reshape(-1, d).sum(1)
        s = s[np.isfinite(s) & (s > 0)]
        a["vals"].append(s); a["segs"].append(len(s)); a["meds"].append(float(np.median(s)))
        line += f"  d = {d}: {len(s)} values, median {np.median(s):.4f};"
    say(line)

# (the first attempt set the sample-edge index's edges inside the first segment, which for d = 2 holds fewer than 2^20
# values; the arm's values are now kept and counted in stream order once read, its sample its first 2^20 across segments)
for d in ARMS:
    a = A[d]; allv = np.concatenate(a["vals"]); a["vals"] = None
    a["se"] = np.sort(allv[:M])[(np.arange(1, K) * M) // K]
    checks = [1 << j for j in range(20, 27)]; lo = 0
    for ln in a["segs"]:
        s = allv[lo:lo + ln]; lo += ln
        addr = parallax(s); srch = np.searchsorted(E, s, side="right"); ex = np.isin(s, E)
        a["onedge"] += int(ex.sum()); a["kL3"] += int(((addr != srch) & ~ex).sum())
        seg = {"parallax": addr, "sample-edge": np.searchsorted(a["se"], s, side="right")}
        a["leans"].append(shortfall(np.bincount(addr, minlength=K)) - miller(ln))
        pos = 0
        while pos < ln:
            nxt = next((c for c in checks if c > a["N"]), None)
            tk = ln - pos if nxt is None else min(ln - pos, nxt - a["N"])
            for nm in seg: a["cnt"][nm] += np.bincount(seg[nm][pos:pos + tk], minlength=K)
            a["N"] += tk; pos += tk
            if nxt is not None and a["N"] == nxt:
                c = a["cnt"]["parallax"]; a["at"][nxt] = {nm: shortfall(a["cnt"][nm]) for nm in seg} | {"max": c.max() / (nxt / K), "min": c.min() / (nxt / K)}
    del allv

kills = {"KL1": [], "KL2": [], "KL3": 0}
for d in ARMS:
    a = A[d]; N = a["N"]; c = a["cnt"]["parallax"]
    a["at"]["whole"] = {nm: shortfall(a["cnt"][nm]) for nm in a["cnt"]} | {"max": c.max() / (N / K), "min": c.min() / (N / K)}
    say(f"\n== d = {d}: {N} values; model lean {D16[d]:.6f}; sample-edge floor (K - 1)/(2M ln 2) = {miller(M):.4f} ==")
    say(f"{'N':>14} {'Miller':>9} {'parallax':>9} {'less Miller':>11} {'/model':>7} {'sample-edge':>11} {'max/mean':>8} {'min/mean':>8}")
    for key, row in a["at"].items():
        nn = N if key == "whole" else key; mi = miller(nn); ex = row["parallax"] - mi
        say(f"{('whole ' + str(nn)) if key == 'whole' else nn:>14} {mi:9.6f} {row['parallax']:9.6f} {ex:11.6f} {ex / D16[d]:7.3f}"
            f" {row['sample-edge']:11.6f} {row['max']:8.3f} {row['min']:8.3f}")
        if abs(ex - D16[d]) > 0.15 * D16[d]: kills["KL1"].append((d, key))
    w = a["at"]["whole"]
    say(f"At the whole arm: parallax {w['parallax']:.6f}, sample-edge {w['sample-edge']:.6f} (sample-edge / parallax {w['sample-edge'] / w['parallax']:.3f})")
    if d == 2 and not w["parallax"] < w["sample-edge"]: kills["KL2"].append("d = 2")
    if d == 6 and not w["parallax"] >= 3 * w["sample-edge"]: kills["KL2"].append("d = 6")
    say(f"Segments' leans: {min(a['leans']):.5f} to {max(a['leans']):.5f} (mean {np.mean(a['leans']):.5f}); medians {min(a['meds']):.4f} to {max(a['meds']):.4f}")
    say(f"L3: addresses differing from the edge search, off an edge: {a['kL3']}; on an edge: {a['onedge']}")
    kills["KL3"] += a["kL3"]
say("\nKills: " + ", ".join(f"{k} {'KILLED ' + str(v) if v else 'not killed'}" for k, v in kills.items()))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run4.txt"), "w").write("\n".join(out) + "\n")
