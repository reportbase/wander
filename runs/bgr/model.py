"""BGR model: the hold band with the gear (plans/bgr-plan.md). Written with the plan, before any data are read.

TOB found the hold band settles closer at the same step and beats a finer step at the trade between settling and
following; RTD found the gear follows a jump in tens of cycles and pays a steady error. BGR puts the two together: three
outcomes (up past H*b, down below H/b, hold between) and RTD's gear on the step (ln 2/2^j, j from 4; a move opposite to
the last move halves the step, floor ln 2/64; three moves the same way in a row double it, cap ln 2, then the run starts
again). What a hold does to the gear is the one new choice:
  n  a hold is neutral: it leaves the step and the run as they were (the gear reads moves only);
  r  a hold resets the run: three moves the same way must come with no hold between them to double the step.
Rules (all start at ln 2/16):
  F0      two outcomes, fixed step (RTD's FIX)          W2      band 2 ln 2, fixed step (TOB's W2)
  GEAR    two outcomes, the gear (RTD's GEAR)          BGn-B2  band ln 2/2, gear, holds neutral
  BGn-W2  band 2 ln 2, gear, holds neutral             BGr-W2  band 2 ln 2, gear, holds reset the run
On the exact law (ln s of half-Cauchy slopes), RTD's jumps: 36 of 1, 5, 10 decades, 3000 cycles apart, one stream of
111,000 cycles, 1,000 streams; steady error over cycles 2000 to 3000 after each jump (as TOB). Bands: 0.5th to 99.5th
percentile over the streams (RTD run 2's rule).
"""
import numpy as np, time, os
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
L2 = np.log(2.0); LN10 = np.log(10.0); SIG = 0.2; D = L2 / 2.0 ** np.arange(41)
RULES = {"F0": (0.0, False, None), "W2": (2 * L2, False, None), "GEAR": (0.0, True, None),
         "BGn-B2": (L2 / 2, True, "n"), "BGn-W2": (2 * L2, True, "n"), "BGr-W2": (2 * L2, True, "r")}
rng = np.random.default_rng(20261221)
sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1); R = 1000
st = {r: dict(e=np.zeros(R), j=np.full(R, 4), rep=np.zeros(R, int), prev=np.zeros(R, int), hit=np.full((R, 36), -1),
              ss=np.zeros(R), hold=np.zeros(R), n=0) for r in RULES}
jat = {3000 * (k + 1): (k, d) for k, d in enumerate(sizes)}; cur = -1; a = 0
for i0 in range(0, N2, 3000):
    Y = np.log(np.abs(np.tan(np.pi * (rng.random((R, 3000)) - 0.5))))
    for t in range(3000):
        i = i0 + t
        if i in jat:
            cur, dd = jat[i]; a = i
            for s in st.values(): s["e"] = s["e"] - dd * LN10
        y = Y[:, t]
        for r, (w, g, hm) in RULES.items():
            s = st[r]; e = s["e"]
            if w == 0: up = y >= e; dn = ~up                    # two outcomes; a tie reads up
            else: up = y > e + w; dn = y < e - w                # three
            mv = up.astype(int) - dn.astype(int); moved = mv != 0
            if g:
                prev, rep, j = s["prev"], s["rep"], s["j"]
                same = moved & (mv == prev); flip = moved & (prev != 0) & (mv != prev)
                rep = np.where(same, rep + 1, np.where(moved, 0, rep))
                if hm == "r": rep = np.where(~moved, 0, rep)
                j = np.where(flip, np.minimum(j + 1, 6), j)
                grow = same & (rep >= 3); j = np.where(grow, np.maximum(j - 1, 0), j); rep = np.where(grow, 0, rep)
                s["prev"] = np.where(moved, mv, prev); s["rep"] = rep; s["j"] = j
                step = D[j]
            else:
                step = D[4]
            s["e"] = e + mv * step
            if cur >= 0:
                h = s["hit"][:, cur]; new = (h < 0) & (np.abs(s["e"]) < SIG); h[new] = i - a + 1
                if a + 2000 <= i < a + 3000: s["ss"] += s["e"] ** 2; s["hold"] += ~moved; s["n"] += 1
q = lambda v, f=".4f": f"{np.percentile(v, 0.5):{f}}-{np.percentile(v, 99.5):{f}}"
say("BGR model: the hold band with the gear, on the exact law; 1000 streams; seed 20261221")
say("   per rule: steady RMS median (band); hold share (band); median recovery at 1, 5, 10 decades (band); trade =")
say("   steady variance x 10-decade recovery, median (band)")
SR, TR = {}, {}
for r in RULES:
    s = st[r]; sr = np.sqrt(s["ss"] / s["n"]); hs = s["hold"] / s["n"]; meds = []
    for k in (1, 5, 10):
        cols = [c for c, d in enumerate(sizes) if abs(d) == k]
        v = np.where(s["hit"][:, cols] < 0, 10 ** 9, s["hit"][:, cols]); meds.append(np.median(v, axis=1))
    SR[r] = sr; TR[r] = sr ** 2 * meds[2]
    say(f"   {r:7s} steady {np.median(sr):.4f} ({q(sr)}); hold {np.median(hs):.3f} ({q(hs, '.3f')}); recovery "
        + ", ".join(f"{np.median(m):.0f} ({q(m, '.0f')})" for m in meds)
        + f"; trade {np.median(TR[r]):.3f} ({q(TR[r], '.3f')}); never {int(np.sum(s['hit'] < 0))}")
say("   paired ratios, per stream (band): "
    + "; ".join(f"{a_}/{b_} {q(x, '.3f')}" for a_, b_, x in (
        ("BGn-W2 steady", "GEAR", SR["BGn-W2"] / SR["GEAR"]), ("BGn-W2 steady", "W2", SR["BGn-W2"] / SR["W2"]),
        ("BGn-W2 trade", "GEAR", TR["BGn-W2"] / TR["GEAR"]), ("BGn-B2 trade", "GEAR", TR["BGn-B2"] / TR["GEAR"]),
        ("BGr-W2 trade", "GEAR", TR["BGr-W2"] / TR["GEAR"]))))
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
