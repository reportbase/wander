"""TOB model: the beam with a third outcome (plans/tob-plan.md). Written with the plan, before any data are read.

The beam of RTD's FIX reads one bit a cycle (above or below the pivot H) and always moves: an even register, so it
twitches on a still scene (The Unit Rule, §8). TOB gives it a third outcome: hold, when the arrival lies within a band
H/b <= x <= H*b, b = e^w. Up by delta if x > H*b, down if x < H/b. Rules, all at delta = ln 2/16 unless named:
  F0    two outcomes (w = 0), RTD's FIX
  B8    w = ln 2/8   (b = 2^(1/8), a table entry)
  B2    w = ln 2/2   (b = sqrt 2, a table entry)
  W2    w = 2 ln 2   (b = 4, exact)
  F0/2  two outcomes at delta/2 = ln 2/32: the finer step, The Unit Rule's "levels instead"
Two parts, both from the exact law (ln s of half-Cauchy slopes, the hyperbolic secant law, F(y) = (2/pi) arctan e^y):
  1. the steady state exactly: a birth-death chain on the lattice e = (k + phase) delta, its stationary law in closed
     form (product of p/q), averaged over the lattice phase (the scale V* is continuous, so the phase is uniform);
  2. the jumps (RTD's P2, 36 jumps of 1, 5, 10 decades, 3000 cycles apart, one stream of 111,000 cycles; steady error over
     cycles 2000 to 3000 after each jump, not RTD's 1000 to 3000, since the finer step takes over 1000 to settle), simulated over
     1,000 streams: the bands for the data, 0.5th to 99.5th percentile (RTD run 2's rule).
"""
import numpy as np, time, os
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
L2 = np.log(2.0); LN10 = np.log(10.0); SIG = 0.2; D = L2 / 16
F = lambda y: 2 / np.pi * np.arctan(np.exp(y))
RULES = {"F0": (D, 0.0), "B8": (D, L2 / 8), "B2": (D, L2 / 2), "W2": (D, 2 * L2), "F0/2": (D / 2, 0.0)}

def steady(d, w, n=8000, phases=32):
    v = h = 0.0
    with np.errstate(divide="ignore"):
        for ph in (np.arange(phases) + 0.5) / phases:
            e = (np.arange(-n, n + 1) + ph - 0.5) * d
            p = 1 - F(e + w); q = F(e - w)
            lp = np.concatenate([[0], np.cumsum(np.log(p[:-1]) - np.log(q[1:]))]); lp -= lp.max()
            pi = np.exp(lp); pi /= pi.sum(); v += np.sum(pi * e * e) / phases; h += np.sum(pi * (1 - p - q)) / phases
    return np.sqrt(v), h
say("TOB model: the beam with a third outcome, on the exact law; seed 20261219")
say("\n1. The steady state, exact (stationary chain, lattice phase averaged)")
say("   the continuum's closed form: steady variance = delta (1 - F(w)) pi cosh(w) / 2; w = 0 gives pi delta/4,"
    " w -> infinity gives delta/2 (the law's tail: ln s falls as e^-|y|, the Cauchy's index 1)")
ex = {}
for r, (d, w) in RULES.items():
    s, h = steady(d, w); ex[r] = s; h = max(h, 0.0); u = (1 - h) / 2
    bits = -(h * np.log2(h) if h > 0 else 0) - 2 * u * np.log2(u)     # the read's bill: up, hold, down at the level
    say(f"   {r:5s} delta = ln2/{L2 / d:.0f}, w = {w:.4f}: steady RMS {s:.4f}, hold share {h:.3f}, bits a cycle {bits:.3f}, "
        f"closed form {np.sqrt(d * (1 - F(w)) * np.pi * np.cosh(w) / 2):.4f}")
say(f"   W2 over F0: {ex['W2'] / ex['F0']:.3f} (sqrt(2/pi) = {np.sqrt(2 / np.pi):.3f} in the limit)")

say("\n2. The jumps: 1,000 streams of 111,000 cycles, 36 jumps; bands 0.5th to 99.5th percentile")
rng = np.random.default_rng(20261219)
sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1); R = 1000
st = {r: dict(e=np.zeros(R), hit=np.full((R, 36), -1), ss=np.zeros(R), hold=np.zeros(R), hn=0) for r in RULES}
jat = {3000 * (j + 1): (j, d) for j, d in enumerate(sizes)}; cur = -1; a = 0
for i0 in range(0, N2, 3000):
    Y = np.log(np.abs(np.tan(np.pi * (rng.random((R, 3000)) - 0.5))))
    for t in range(3000):
        i = i0 + t
        if i in jat:
            cur, dd = jat[i]; a = i
            for s in st.values(): s["e"] = s["e"] - dd * LN10
        y = Y[:, t]
        for r, (d, w) in RULES.items():
            s = st[r]; e = s["e"]
            up = y > e + w; dn = y < e - w if w > 0 else ~up     # a tie at w = 0 reads up, as RTD
            s["e"] = e + d * (up.astype(float) - dn.astype(float))
            if cur >= 0:
                hh = s["hit"][:, cur]; new = (hh < 0) & (np.abs(s["e"]) < SIG); hh[new] = i - a + 1
                if a + 2000 <= i < a + 3000:   # the last third of each window: even the finer step has settled
                    s["ss"] += s["e"] ** 2; s["hold"] += ~(up | dn); s["hn"] += 1
q = lambda v, f=".4f": f"{np.percentile(v, 0.5):{f}}-{np.percentile(v, 99.5):{f}}"
prod = {}
for r in RULES:
    s = st[r]; sr = np.sqrt(s["ss"] / s["hn"]); hs = s["hold"] / s["hn"]; meds = {}
    for k in (1, 5, 10):
        cols = [j for j, d in enumerate(sizes) if abs(d) == k]
        v = np.where(s["hit"][:, cols] < 0, 10 ** 9, s["hit"][:, cols]); meds[k] = np.median(v, axis=1)
    prod[r] = sr ** 2 * meds[10]
    say(f"   {r:5s} steady RMS median {np.median(sr):.4f}, band {q(sr)}; hold share {q(hs, '.3f')}; median recovery "
        "at 1, 5, 10 decades: " + ", ".join(f"{np.median(meds[k]):.0f} ({q(meds[k], '.0f')})" for k in (1, 5, 10))
        + f"; never {int(np.sum(s['hit'] < 0))}")
say("   settle x follow, steady variance times the 10-decade recovery (lower is better), median over streams: "
    + ", ".join(f"{r} {np.median(prod[r]):.2f} ({q(prod[r], '.2f')})" for r in RULES))
say(f"   over F0: " + ", ".join(f"{r} {np.median(prod[r]) / np.median(prod['F0']):.3f}" for r in RULES)
    + "; the band over the finer step, W2 / F0/2: " + q(prod["W2"] / prod["F0/2"], ".3f")
    + "; the finer step over F0: " + q(prod["F0/2"] / prod["F0"], ".3f") + "; B2 / F0/2: " + q(prod["B2"] / prod["F0/2"], ".3f"))
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
