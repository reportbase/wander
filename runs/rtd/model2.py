"""RTD model for run 2: the same three beams on the exact law (half-Cauchy slopes), run again only to set the bands.

Run 1's bands were the 1st to 99th percentile over 40 replicates, nearly the extremes of 40, and the log mean's band
(5%) was a round number, not the model's; three recovery medians and KiDS's log mean fell just outside (KRA, KRB
killed). Run 2's bands are set by one stated rule, written before run 2's data are read: the 0.5th to 99.5th percentile
over 1,000 replicates at the data's own sizes, for every banded number, the log mean's included. With about thirty
banded numbers, the chance that at least one falls out by sampling alone, were the law exact, is about a quarter
(1 - 0.99^30); a kill is read with that in mind and stated with it.
"""
import numpy as np, time, os
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
rng = np.random.default_rng(20261216)
def ys(shape):
    return np.log(np.abs(np.tan(np.pi * (rng.random(shape) - 0.5))))
LN10 = np.log(10.0); SIG = 0.2; L2 = np.log(2.0); D = L2 / 2.0 ** np.arange(41)
def bitlen(v):
    out = np.zeros(v.shape, np.int64); w = v.copy()
    for sh in (32, 16, 8, 4, 2, 1):
        big = w >= (1 << sh); out += np.where(big, sh, 0); w = np.where(big, w >> sh, w)
    return out + (w >= 1)
J0 = {"FIX": 4, "LOCK": 0, "GEAR": 4}
class Beam:
    def __init__(s, r, e0):
        s.r = r; B = len(e0); s.e = e0.copy(); s.j = np.full(B, J0[r]); s.prev = np.zeros(B, bool)
        s.fl = np.zeros(B, np.int64); s.rep = np.zeros(B, np.int64); s.i = 0
    def step(s, y):
        bit = y >= s.e
        if s.i > 0:
            flip = bit != s.prev
            if s.r == "LOCK":
                s.fl += flip; s.j = bitlen(s.fl + 1) - 1
            elif s.r == "GEAR":
                s.rep = np.where(flip, 0, s.rep + 1); s.j = np.where(flip, np.minimum(s.j + 1, 6), s.j)
                g = (~flip) & (s.rep >= 3); s.j = np.where(g, np.maximum(s.j - 1, 0), s.j); s.rep = np.where(g, 0, s.rep)
        s.prev = bit; s.e = s.e + np.where(bit, D[s.j], -D[s.j]); s.i += 1
rms = lambda a, ax=None: np.sqrt(np.mean(np.asarray(a) ** 2, axis=ax))
lo, hi = 0.5, 99.5
q = lambda v, f=".3f": f"{np.percentile(v, lo):{f}}-{np.percentile(v, hi):{f}}"
say("RTD model 2: bands for run 2, 0.5th to 99.5th percentile over 1000 replicates at the data's sizes; seed 20261216")
NREP = 1000
for name, Bd in (("LIGO", 208), ("KiDS", 59)):
    per = max(1, 4200 // Bd); res = {k: [] for k in ("MED", "LOCK", "GEAR", "FIX", "LOGM", "dLOCK", "dGEAR", "dFIX")}
    done = 0
    while done < NREP:
        k = min(per, NREP - done); B = Bd * k
        Y = ys((B, 10000)); e0 = np.tile(np.where(np.arange(Bd) % 2, 1.0, -1.0) * 5 * LN10, k)
        bm = {r: Beam(r, e0) for r in ("FIX", "LOCK", "GEAR")}; dec = {r: np.full(B, -1) for r in bm}
        for i in range(10000):
            for r, b in bm.items():
                b.step(Y[:, i]); new = (dec[r] < 0) & (np.abs(b.e) < SIG); dec[r][new] = i + 1
        med = np.median(Y, axis=1).reshape(k, Bd); lm = Y.mean(axis=1).reshape(k, Bd)
        mr = rms(med, 1)
        res["MED"] += list(mr / (np.pi / 2 / 100)); res["LOGM"] += list(rms(lm, 1) / mr)
        for r, b in bm.items():
            res[r] += list(rms(b.e.reshape(k, Bd), 1) / mr); res["d" + r] += list(np.median(dec[r].reshape(k, Bd), axis=1))
        done += k
    say(f"  {name} (B = {Bd}): MEDIAN RMS at 10000 over (pi/2)/100 {q(res['MED'])}; LOGMEAN/MEDIAN {q(res['LOGM'])}; "
        f"LOCK/MEDIAN {q(res['LOCK'])}; GEAR/MEDIAN {q(res['GEAR'])}; FIX/MEDIAN {q(res['FIX'])}; median decide: "
        + ", ".join(f"{r} {q(res['d' + r], '.0f')}" for r in ("LOCK", "GEAR", "FIX"))
        + f"   [{time.time() - T0:.0f} s]")
# P2: 1000 streams of 111,000 cycles, recovery and steady error kept as they go
sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1); R = NREP
bm = {r: Beam(r, np.zeros(R)) for r in ("FIX", "LOCK", "GEAR")}
hit = {r: np.full((R, 36), -1) for r in bm}; ss = {r: np.zeros(R) for r in bm}; cnt = 0
jat = {3000 * (j + 1): (j, d) for j, d in enumerate(sizes)}; cur = -1; a = 0
for i0 in range(0, N2, 3000):
    Y = ys((R, 3000))
    for t in range(3000):
        i = i0 + t
        if i in jat:
            cur, d = jat[i]; a = i
            for b in bm.values(): b.e = b.e - d * LN10     # the target jumps up by d decades: e falls by it
        for r, b in bm.items():
            b.step(Y[:, t])
            if cur >= 0:
                h = hit[r][:, cur]; new = (h < 0) & (np.abs(b.e) < SIG); h[new] = i - a + 1
                if a + 1000 <= i < a + 3000: ss[r] += b.e ** 2
cnt = 36 * 2000
say(f"  P2 (both datasets, one stream each; 36 jumps): [{time.time() - T0:.0f} s]")
for r in bm:
    sr = np.sqrt(ss[r] / cnt); h = hit[r]
    nonerec = np.sum(h < 0, axis=1)
    line = f"    {r:5s} steady RMS {q(sr, '.4f')}; jumps not recovered in 3000 {q(nonerec, '.0f')}"
    if r != "LOCK":
        meds = {}
        for k in (1, 5, 10):
            cols = [j for j, d in enumerate(sizes) if abs(d) == k]
            v = np.where(h[:, cols] < 0, 10 ** 9, h[:, cols]); meds[k] = np.median(v, axis=1)
        line += "; median recovery over 12 jumps at 1, 5, 10 decades: " + ", ".join(q(meds[k], ".0f") for k in (1, 5, 10))
    say(line)
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model2.txt"), "w").write("\n".join(OUT) + "\n")
