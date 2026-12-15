"""RTD run 2 (plans/rtd-plan.md, Runs, "Run 2: the prediction"): run 1's script with the bands of runs/rtd/model2.txt
(0.5th to 99.5th percentile over 1,000 replicates, every banded number), on fresh slopes: LIGO segment 1245000000
(FDD's hashes) and KiDS G9 reshuffled with a new seed. Predictions committed before this script read any data.

Run from the repository's root:  python3 runs/rtd/rtd.py
The data are BIT run 1's slopes, by its own loaders taken by name from runs/bit/bit.py (as BTL did): LIGO 1258000000
s = |L1/H1| on whitened strain, KiDS-450 G9 s = |e2/e1|. Cached outside the repo (BIT_CACHE).

The beams: the pivot H is a float multiplied each cycle by a table entry 2^(+-2^-j) (built once by repeated square
roots), and its exponent is kept exactly as an integer count of 2^-40 doublings. A cycle is one comparison (x >= H, a
tie reads above) and one multiplication. The error e is scored from the exact count (integer arithmetic times one
constant); the float pivot is checked against the count at the end.
"""
import ast, os, re, math, hashlib, urllib.request, time, bisect
import numpy as np

T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bit", "bit.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("ligo", "kids")]
assert len(keep) == 2
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache")
G = dict(os=os, re=re, math=math, hashlib=hashlib, urllib=urllib, np=np, TimeSeries=TimeSeries, CACHE=CACHE, say=say)
mod = ast.Module(body=keep, type_ignores=[])
code = ast.unparse(mod)
for a, b in (("1258000000", "1245000000"),
             ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45", "9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4"),
             ("80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc", "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb")):
    assert code.count(a) == 1; code = code.replace(a, b)   # the other LIGO segment, its hashes from runs/fdd/fdd.py
exec(compile(code, "bit.py (segment 1245000000)", "exec"), G)

SEED = 20261217; LN10 = math.log(10.0); LN2 = math.log(2.0); SIG = 0.2; U = 2 ** 40
# ---- the table of multipliers, built once: 40 square roots
CALLS = {"sqrt_table": 0}
A = [2.0]
for j in range(1, 41):
    A.append(math.sqrt(A[-1])); CALLS["sqrt_table"] += 1
AI = [1.0 / a for a in A]
A = np.array(A); AI = np.array(AI)
STEP = np.array([2 ** (40 - j) for j in range(41)], dtype=np.int64)   # the same steps in units of 2^-40 doublings
C = LN2 / U                                                            # one constant: count -> ln

# ---- counting wrappers: every transcendental or root numpy might be asked for inside the beams' loops
WRAP = {}
def instrument(on):
    for name in ("log", "exp", "sqrt", "log2", "arctan", "tan", "power"):
        if on:
            f = getattr(np, name); WRAP[name] = f
            def g(*a, _f=f, _n=name, **k):
                CALLS[_n] = CALLS.get(_n, 0) + 1; return _f(*a, **k)
            setattr(np, name, g)
        elif name in WRAP:
            setattr(np, name, WRAP[name])
    for name in ("log", "exp", "sqrt"):
        if on:
            f = getattr(math, name); WRAP["m" + name] = f
            def g(*a, _f=f, _n="math." + name):
                CALLS[_n] = CALLS.get(_n, 0) + 1; return _f(*a)
            setattr(math, name, g)
        elif "m" + name in WRAP:
            setattr(math, name, WRAP["m" + name])

J0 = {"FIX": 4, "LOCK": 0, "GEAR": 4}
def beams(X, H0, e0, jumpmul=None, jumpcnt=None, record=(), track=False):
    """X: (B, n) arriving amounts. H0: (B,) start pivots. e0: (B,) start errors (ln H0 - ln target).
    jumpmul/jumpcnt: per-cycle factor on the target (P2): the target moves, so e moves by -ln(factor), kept as a count."""
    B, n = X.shape; res = {}
    for r in ("FIX", "LOCK", "GEAR"):
        H = H0.copy(); K = np.zeros(B, np.int64); j = np.full(B, J0[r]); prev = np.zeros(B, bool)
        flips = np.zeros(B, np.int64); rep = np.zeros(B, np.int64); off = np.zeros(B, np.int64)
        dec = np.full(B, -1); rec = {}; traj = np.empty((B, n)) if track else None
        for i in range(n):
            if jumpcnt is not None and jumpcnt[i]:
                off -= jumpcnt[i]                 # the target jumped up by jumpcnt (in 2^-40 doublings): e falls by it
            x = X[:, i]
            bit = x >= H                          # which side of level: one comparison
            if i > 0:
                flip = bit != prev
                if r == "LOCK":
                    flips += flip
                    j = _bitlen(flips + 1) - 1   # floor(log2(1 + flips)), by comparisons and shifts
                elif r == "GEAR":
                    rep = np.where(flip, 0, rep + 1)
                    j = np.where(flip, np.minimum(j + 1, 6), j)
                    grow = (~flip) & (rep >= 3)
                    j = np.where(grow, np.maximum(j - 1, 0), j); rep = np.where(grow, 0, rep)
            prev = bit
            H = H * np.where(bit, A[j], AI[j])    # one multiplication
            K = K + np.where(bit, STEP[j], -STEP[j])
            e = e0 + (K + off) * C                # scored from the exact count
            new = (dec < 0) & (np.abs(e) < SIG); dec[new] = i + 1
            if (i + 1) in record: rec[i + 1] = e.copy()
            if track: traj[:, i] = e
        res[r] = dict(dec=dec, rec=rec, traj=traj, H=H, K=K, H0=H0)
    return res

def _bitlen(v):
    """integer bit length of a positive int64 array, by comparisons only"""
    out = np.zeros(v.shape, np.int64); w = v.copy()
    for sh in (32, 16, 8, 4, 2, 1):
        big = w >= (1 << sh); out += np.where(big, sh, 0); w = np.where(big, w >> sh, w)
    return out + (w >= 1)

rms = lambda a: float(np.sqrt(np.mean(np.asarray(a) ** 2)))
VERD = {}
def check(k, ok): VERD[k] = VERD.get(k, True) and bool(ok)

# from runs/rtd/model2.txt (0.5th to 99.5th percentile over 1,000 replicates), written before any data were read
BANDS = {"LIGO": dict(D1=(0.988, 1.111), D2=(0.868, 1.122), LOGM=(0.893, 1.134), LOCK=(21, 24), GEAR=(26, 31), FIX=(306, 314)),
         "KiDS": dict(D1=(0.944, 1.190), D2=(0.764, 1.221), LOGM=(0.797, 1.289), LOCK=(20, 26), GEAR=(26, 39), FIX=(302, 320))}
P2B = {"FIX": {1: (76, 114), 5: (294, 331), 10: (558, 594), "steady": (0.1789, 0.1940)},
       "GEAR": {1: (31, 172), 5: (32, 131), 10: (48, 142), "steady": (0.1182, 0.1376)},
       "LOCKNONE": (36, 36)}
inb = lambda v, b: b[0] <= v <= b[1]

say("RTD run 2: a real-time decision, the beam levelled (plans/rtd-plan.md)")
say(f"table: {CALLS['sqrt_table']} square roots, once; steps ln2/2^j as multipliers 2^(2^-j), j = 0..40")
for name, loader in (("LIGO", G["ligo"]), ("KiDS", G["kids"])):
    s = np.asarray(loader(), float); s = s[np.isfinite(s) & (s > 0)]
    m = float(np.median(s)); rng = np.random.default_rng(SEED)
    say(f"\n=== {name}: {len(s)} slopes, median m = {m:.6f}")
    for order in ("shuffled", "time order"):
        ss = rng.permutation(s) if order == "shuffled" else s
        n = 10000; B = len(ss) // n
        S = ss[:B * n].reshape(B, n)
        lv = np.random.default_rng(SEED + 1).uniform(-5, 5, B) * LN10; V = np.exp(lv)
        X = V[:, None] * S; tgt = lv + math.log(m)
        sgn = np.where(np.arange(B) % 2, 1.0, -1.0); H0 = V * m * 10.0 ** (5 * sgn); e0 = np.log(H0) - tgt
        instrument(True); before = dict(CALLS)
        R = beams(X, H0, e0, record=(100, 1000, 10000))
        instrument(False)
        beam_calls = {k: CALLS[k] - before.get(k, 0) for k in CALLS if CALLS[k] - before.get(k, 0)}
        med = {k: np.log(np.median(X[:, :k], axis=1)) - tgt for k in (100, 1000, 10000)}
        lmn = {k: np.log(X[:, :k]).mean(axis=1) - tgt for k in (100, 1000, 10000)}
        mdec = []
        for b in range(B):
            srt = []
            for i in range(400):
                bisect.insort(srt, X[b, i]); k = len(srt)
                md = srt[k // 2] if k % 2 else 0.5 * (srt[k // 2 - 1] + srt[k // 2])
                if abs(math.log(md) - tgt[b]) < SIG: mdec.append(i + 1); break
            else: mdec.append(-1)
        mdec = np.array(mdec)
        say(f"-- P1, {order}: {B} blocks of {n}, scale 10^u (u in [-5, 5]), start 5 decades off")
        for nm, rec in [("MEDIAN", med), ("LOGMEAN", lmn)] + [(r, R[r]["rec"]) for r in ("FIX", "LOCK", "GEAR")]:
            d = "" if nm == "LOGMEAN" else (lambda dd: f"; decide median {np.median(dd[dd > 0]):.0f}, 90% {np.percentile(dd[dd > 0], 90):.0f}, never {np.sum(dd < 0)}")(mdec if nm == "MEDIAN" else R[nm]["dec"])
            say(f"   {nm:8s} RMS at 100, 1000, 10000: " + ", ".join(f"{rms(rec[k]):.4f}" for k in (100, 1000, 10000)) + d)
        r1 = rms(R["LOCK"]["rec"][10000]) / rms(med[10000]); r2 = rms(med[10000]) / (math.pi / 2 / 100)
        r3 = rms(lmn[10000]) / rms(med[10000])
        say(f"   LOCK/MEDIAN at 10000: {r1:.3f}; MEDIAN/((pi/2)/100): {r2:.3f}; LOGMEAN/MEDIAN: {r3:.3f}; "
            + ", ".join(f"{r}/MEDIAN {rms(R[r]['rec'][10000]) / rms(med[10000]):.3f}" for r in ("FIX", "GEAR")))
        dmed = {r: float(np.median(R[r]["dec"][R[r]["dec"] > 0])) for r in ("LOCK", "GEAR", "FIX")}
        drift = max(float(np.max(np.abs(np.log(R[r]["H"]) - (np.log(R[r]["H0"]) + R[r]["K"] * C)))) for r in R)
        say(f"   calls inside the beams' loops (all three rules, {B * n * 3} beam-cycles): {beam_calls or 'none'}; "
            f"float pivot against exact count, largest |ln H gap|: {drift:.2e}")
        if order == "shuffled":
            bd = BANDS[name]
            check("D1", inb(r1, bd["D1"])); say(f"   D1 LOCK/MEDIAN {r1:.3f} in {bd['D1']}: {inb(r1, bd['D1'])}")
            ok2 = inb(r2, bd["D2"]) and inb(r3, bd["LOGM"]); check("D2", ok2)
            say(f"   D2 MEDIAN {r2:.3f} in {bd['D2']}, LOGMEAN/MEDIAN {r3:.3f} in {bd['LOGM']}: {ok2}")
            for r in ("LOCK", "GEAR", "FIX"):
                ok = inb(dmed[r], bd[r]); check("D3", ok); say(f"   D3 {r} decide {dmed[r]:.0f} in {bd[r]}: {ok}")
            check("D5", not beam_calls and drift < 1e-9)
    # ---- P2: the jumps, shuffled
    ss = np.random.default_rng(SEED + 2).permutation(s)
    sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1)
    lv = np.zeros(N2); jc = np.zeros(N2, np.int64)
    for jn, d in enumerate(sizes):
        a = 3000 * (jn + 1); lv[a:] += d * LN10
    X2 = (np.exp(lv) * ss[:N2])[None, :]
    # the target's jumps as counts of 2^-40 doublings: d decades = d*log2(10) doublings (rounded to the count's grain)
    for jn, d in enumerate(sizes): jc[3000 * (jn + 1)] = int(round(d * LN10 / LN2 * U))
    H0 = np.array([m]); e0 = np.array([0.0])
    instrument(True); before = dict(CALLS)
    R2 = beams(X2, H0, e0, jumpcnt=jc, track=True)
    instrument(False)
    bc2 = {k: CALLS[k] - before.get(k, 0) for k in CALLS if CALLS[k] - before.get(k, 0)}
    tgt2 = lv + math.log(m)
    gap2 = max(abs(math.log(R2[r]["H"][0]) - (tgt2[-1] + R2[r]["traj"][0, -1])) for r in R2)
    say(f"-- P2, shuffled: {N2} cycles, 36 jumps; calls inside the loops: {bc2 or 'none'}; float pivot against the "
        f"scored error at the end: {gap2:.2e}")
    check("D5", not bc2 and gap2 < 1e-9)
    for r in ("FIX", "LOCK", "GEAR"):
        tr = R2[r]["traj"][0]; rc = {1: [], 5: [], 10: []}; st = []
        for jn, d in enumerate(sizes):
            a = 3000 * (jn + 1); seg = np.abs(tr[a:a + 3000]); hit = np.nonzero(seg < SIG)[0]
            rc[abs(d)].append(hit[0] + 1 if len(hit) else None); st.append(tr[a + 1000:a + 3000])
        srms = rms(np.concatenate(st)); meds = {}
        for k in (1, 5, 10):
            v = [x if x is not None else 10 ** 9 for x in rc[k]]; meds[k] = float(np.median(v))
        nn = sum(x is None for k in rc for x in rc[k])
        say(f"   {r:5s} steady RMS {srms:.4f}; median recovery at 1, 5, 10 decades: "
            + ", ".join("none" if meds[k] >= 10 ** 9 else f"{meds[k]:.0f}" for k in (1, 5, 10)) + f"; jumps never recovered in 3000: {nn} of 36")
        if r == "LOCK": ok = inb(nn, P2B["LOCKNONE"]); check("D4", ok); say(f"   D4 LOCK not recovered {nn} in {P2B['LOCKNONE']}: {ok}")
        else:
            ok = all(inb(meds[k], P2B[r][k]) for k in (1, 5, 10))
            ok = ok and inb(srms, P2B[r]["steady"])
            check("D4", ok); say(f"   D4 {r}: recovery in {[P2B[r][k] for k in (1, 5, 10)]}, steady in {P2B[r]['steady']}: {ok}")
    # MEDIAN with all history, reported: |e| at the end of each 3000-cycle window
    endv = []
    for jn, d in enumerate(sizes):
        a = 3000 * (jn + 1); endv.append(abs(math.log(np.median(X2[0, :a + 3000])) - tgt2[a + 2999]))
    say(f"   MEDIAN (all history), reported: |e| at each window's end, median {np.median(endv):.2f}, "
        f"below {SIG} in {sum(v < SIG for v in endv)} of 36")

say("")
for k in ("D1", "D2", "D3", "D4", "D5"): say(f"{k}: {'held' if VERD.get(k) else 'FAILED'}")
say(f"KRA: {'not killed' if VERD['D1'] and VERD['D2'] else 'KILLED'}")
say(f"KRB: {'not killed' if VERD['D3'] and VERD['D4'] else 'KILLED'}")
say(f"KRC: {'not killed' if VERD['D5'] else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run2.txt"), "w").write("\n".join(out) + "\n")
