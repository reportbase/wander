"""HLR run 1 (plans/hlr-plan.md): the beam's tail meter raced against Hill's estimator on TIX's LIGO streams.
Predictions H1-H4 and kills KHA-KHD committed before this script; the bands in runs/hlr/model.txt.

Run from the repository's root:  python3 runs/hlr/hlr.py
The strain by FDD's loader (fetch, white, iqr) taken by name from runs/fdd/fdd.py; the arms and their shuffle as TIX run 1
(seed 20261223, first 500,000 values). Cycles 1 to 20,000 settle the beam and are not measured; both readers read
values 20,001 to 500,000.
- The beam: TIX's W4 (step 2^(1/16) a table entry, band b = 16 exact), from H = 1, exponent an exact count K of 2^-40
  doublings; the meter from two running sums of K and K^2 (Python integers, exact), one conversion at the end.
- Hill: z = s if s >= 1 else 1/s; the 4,097 largest kept in a min-heap (heapq) as the stream passes; at the end the k + 1
  largest's logarithms (counted), alpha_H(k) = k / sum_{i<=k} ln(z_(i) / z_(k+1)).
"""
import ast, os, math, hashlib, heapq, time
import numpy as np
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
src = open(os.path.join(HERE, "..", "fdd", "fdd.py")).read()
keep = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ("fetch", "white", "iqr")]
assert len(keep) == 3
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); DUR = 512
G = dict(os=os, np=np, TimeSeries=TimeSeries, CACHE=CACHE, DUR=DUR)
exec(compile(ast.unparse(ast.Module(body=keep, type_ignores=[])), "fdd.py", "exec"), G)
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}
SEED = 20261223; N = 500_000; BURN = 20_000; LN2 = math.log(2.0); U = 2 ** 40; C = LN2 / U; D = LN2 / 16
A = [2.0]
for _ in range(40): A.append(math.sqrt(A[-1]))
UM, DM, ST = A[4], 1.0 / A[4], 2 ** 36
KS = [4, 16, 64, 256, 1024, 4096]; KMAX = 4097
CALLS = {}; WR = {}
def wrap(on):
    for nm in ("log", "exp", "sqrt", "atan", "tan", "pow", "log2"):
        if on:
            f = getattr(math, nm); WR[nm] = f
            def g(*a, _f=f, _n=nm):
                CALLS[_n] = CALLS.get(_n, 0) + 1; return _f(*a)
            setattr(math, nm, g)
        else: setattr(math, nm, WR[nm])

def beam(xs):
    H = 1.0; Hb = 16.0; Hl = 1.0 / 16.0; K = 0; S1 = 0; S2 = 0
    for i in range(N):
        x = xs[i]
        if x > Hb:
            H *= UM; Hb *= UM; Hl *= UM; K += ST
        elif x < Hl:
            H *= DM; Hb *= DM; Hl *= DM; K -= ST
        if i >= BURN:
            S1 += K; S2 += K * K
    n = N - BURN
    var_k = (S2 * n - S1 * S1) / (n * n)            # exact integers until this division
    return H, K, D / (2 * var_k * C * C)
def hill_stream(xs):
    hp = []
    for i in range(BURN, N):
        x = xs[i]; z = x if x >= 1.0 else 1.0 / x
        if len(hp) < KMAX: heapq.heappush(hp, z)
        elif z > hp[0]: heapq.heapreplace(hp, z)
    return sorted(hp, reverse=True)
def hill_end(top):
    lz = [math.log(z) for z in top]                 # the k + 1 logarithms, at the end
    return {k: k / sum(lz[i] - lz[k] for i in range(k)) for k in KS}

AL = {"T": 1.0, "d1": 0.5, "d2": 1.0, "d3": 1.5, "d4": 2.0}
BB = {"beam": dict(T=(0.918, 1.090), d1=(0.902, 1.038), d2=(0.864, 1.011), d3=(0.854, 1.029), d4=(0.809, 1.051)),
      64: dict(T=(0.767, 1.360), d1=(0.735, 1.392), d2=(0.749, 1.387), d3=(0.749, 1.420), d4=(0.743, 1.447)),
      256: dict(T=(0.868, 1.170), d1=(0.861, 1.182), d2=(0.853, 1.173), d3=(0.844, 1.193), d4=(0.852, 1.178)),
      1024: dict(T=(0.925, 1.082), d1=(0.927, 1.081), d2=(0.917, 1.086), d3=(0.920, 1.076), d4=(0.916, 1.069)),
      4096: dict(T=(0.963, 1.041), d1=(0.962, 1.042), d2=(0.959, 1.037), d3=(0.948, 1.029), d4=(0.928, 1.004)),
      4: dict(T=(0.359, 6.637), d1=(0.353, 5.612), d2=(0.310, 6.351), d3=(0.349, 5.427), d4=(0.382, 6.145)),
      16: dict(T=(0.593, 2.060), d1=(0.572, 2.143), d2=(0.565, 2.324), d3=(0.557, 1.993), d4=(0.576, 2.066))}
RMSB = {"beam": (0.0351, 0.0947), 4: (0.2425, 3.1306), 16: (0.1186, 0.6076), 64: (0.0627, 0.2222), 256: (0.0291, 0.1024),
        1024: (0.0145, 0.0486), 4096: (0.0127, 0.0308)}
inb = lambda v, b: b[0] <= v <= b[1]
say("HLR run 1: the beam's tail meter raced against Hill's estimator (plans/hlr-plan.md)")
REL = {r: [] for r in ["beam"] + KS}; H2 = []; H3 = []; REP = []; h4 = True; drift = 0.0; bcalls = {}; hcalls_stream = {}; hcalls_end = 0
for gps in (1245000000, 1258000000):
    h, l = G["fetch"]("H1", gps), G["fetch"]("L1", gps)
    assert (hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()) == SHA[gps]
    Hs, Ls = G["white"](h), G["white"](l); n = min(len(Hs), len(Ls)) // 2 * 2
    Hs, Ls = Hs[:n] / G["iqr"](Hs[:n]), Ls[:n] / G["iqr"](Ls[:n])
    arms = {"T": np.abs(Ls / Hs), "d1": (Hs * Hs) / (Ls * Ls)}
    for d in (2, 3, 4):
        k = n // d * d; arms[f"d{d}"] = (Hs[:k] ** 2).reshape(-1, d).sum(1) / (Ls[:k] ** 2).reshape(-1, d).sum(1)
    say(f"\n=== LIGO {gps}: sha256 as FDD run 1")
    for arm, s in arms.items():
        s = s[np.isfinite(s) & (s > 0)]
        xs = np.random.default_rng(SEED).permutation(s)[:N].tolist()
        b0 = dict(CALLS); wrap(True); Hf, Kf, aB = beam(xs); wrap(False)
        for k in CALLS:
            if CALLS[k] - b0.get(k, 0): bcalls[k] = bcalls.get(k, 0) + CALLS[k] - b0.get(k, 0)
        drift = max(drift, abs(math.log(Hf) - Kf * C))
        b0 = dict(CALLS); wrap(True); top = hill_stream(xs); wrap(False)
        for k in CALLS:
            if CALLS[k] - b0.get(k, 0): hcalls_stream[k] = hcalls_stream.get(k, 0) + CALLS[k] - b0.get(k, 0)
        b0 = dict(CALLS); wrap(True); aH = hill_end(top); wrap(False)
        hcalls_end += sum(CALLS[k] - b0.get(k, 0) for k in CALLS)
        a = AL[arm]; parts = []
        for r, v in [("beam", aB)] + [(k, aH[k]) for k in KS]:
            rr = v / a; REL[r].append(rr - 1); ok = inb(rr, BB[r][arm])
            tag = "" if ok else (" OUT" if r in ("beam", 64, 256, 1024, 4096) else " (out)")
            if r in ("beam", 64, 256) and not ok: H2.append(f"{gps} {arm} {r} {rr:.3f} not in {BB[r][arm]}")
            if r in (1024, 4096) and not ok: H3.append(f"{gps} {arm} Hill {r} {rr:.3f} not in {BB[r][arm]}")
            if r in (4, 16) and not ok: REP.append(f"{gps} {arm} Hill {r} {rr:.3f}")
            parts.append(f"{'beam' if r == 'beam' else 'Hill ' + str(r)} {v:.3f} ({rr:.3f}{tag})")
        say(f"   {arm:3s} alpha {a}: " + ", ".join(parts))
rms = {r: math.sqrt(sum(x * x for x in REL[r]) / len(REL[r])) for r in REL}
say("\nThe race: RMS over the ten arm-streams of alpha_hat/alpha - 1")
for r in ["beam"] + KS:
    say(f"   {'beam' if r == 'beam' else 'Hill ' + str(r):9s} {rms[r]:.4f}, band {RMSB[r]}: {'in' if inb(rms[r], RMSB[r]) else 'OUT'}"
        + (f"; over the beam {rms[r] / rms['beam']:.3f}" if r != "beam" else ""))
h1 = all(inb(rms[r], RMSB[r]) for r in ("beam", 64, 256, 1024, 4096)) and rms[64] > rms["beam"] > rms[1024] > rms[4096]
say(f"   order Hill 64 > beam > Hill 1024 > Hill 4096: {rms[64] > rms['beam'] > rms[1024] > rms[4096]}; "
    f"beam against Hill 256 (reported): Hill 256 {'below' if rms[256] < rms['beam'] else 'above'} the beam")
h4 = not bcalls and not hcalls_stream and drift < 1e-9
say(f"\nH4 the cost: the beam's loop calls {bcalls or 'none'}, pivots within {drift:.2e} of their counts, six numbers "
    f"stored; Hill while the stream passed calls {hcalls_stream or 'none'}, {KMAX} values stored, {hcalls_end} logarithms "
    f"at the end over ten streams ({hcalls_end // 10} each)")
say(f"\nH1: {'held' if h1 else 'FAILED'}")
say(f"H2: {len(H2)} of 30 out" + (": " + "; ".join(H2) if H2 else ""))
say(f"H3: {len(H3)} of 20 out" + (": " + "; ".join(H3) if H3 else ""))
say(f"Reported, Hill 4 and 16 out of band: {len(REP)} of 20" + (": " + "; ".join(REP) if REP else ""))
say(f"H4: {'held' if h4 else 'FAILED'}")
say(f"KHA: {'not killed' if h1 else 'KILLED'}")
say(f"KHB: {'not killed' if len(H2) < 3 else 'KILLED'}")
say(f"KHC: {'not killed' if len(H3) < 3 else 'KILLED'}")
say(f"KHD: {'not killed' if h4 else 'KILLED'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
