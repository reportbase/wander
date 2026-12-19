"""APR (plans/apr-plan.md): the read-write cycle at K = 4 on a stream of arriving amounts, and its referees. Shared by
the band (band.py, simulated streams, run before the data) and the run on the data (written after the plan).

The cycle. Its state is a pivot H (the thumb) and an aperture, a counter z. The read lays K = 4 slots about the pivot:
edges H/E, H, H*E, with E = (sqrt 2 + 1)^beta and beta = rho^z. At z = 0 (beta = 1) these are the stage's equal-heat
edges, H(sqrt 2 - 1), H, H(sqrt 2 + 1): roots only. One arriving amount x is read by two comparisons (log2 K reads at
K = 2, BYS's second route): x > H gives the side, then x > H*E or x > H/E gives near or far. The write keeps that slot
(one of four, two bits) and the next read is laid from it: the pivot moves one step toward the kept side, a step of
delta*beta in ln, the aperture's own unit (H times or over T[z] = exp(delta beta_z)); and the aperture opens one notch
when the kept slot is far and closes one when it is near (z +- 1). At rest the side bit is even (the pivot at the
median) and the near/far bit is even (the inner edges at the median plus and minus the median absolute deviation of
ln x). T and E are tables over the counter's range, made once before the stream: no transcendental call a cycle.

The referees. The double vantage's constant-gain log filter mu (a running mean of ln x) and running mean absolute
deviation a (of |ln x - mu|), BTL's and QRT's; and BTL's fixed-step one-bit loop, for the location jumps.

Every function works on columns: the band runs many simulated streams side by side, the data run one.
"""
import math
import numpy as np

PI = math.pi
R2 = math.sqrt(2.0)
ASH = math.asinh(1.0)                     # ln(sqrt 2 + 1): the inner slots' half-width in ln at beta = 1
SIG = 0.2
DELTA = 4 * SIG ** 2 / PI                 # BTL's step: the median's steady RMS sqrt(pi delta/4) = 0.2 on the stage
TAU = PI / (2 * DELTA)                    # BTL's time constant
G_ = 1 / TAU                              # the log filter's gain at the same tau
D_ = 2 * ASH / (PI * R2)                  # the stage's slope of P(far) in ln beta: 2 a f(a), f(a) = 1/(pi sqrt 2)
DZ = 1 / (2 * D_ * TAU)                   # the aperture's notch in ln beta, at the same tau
ZMAX = 150                                # the counter's range in the tables (beta to e^6.1)
ZS = np.arange(-ZMAX, ZMAX + 1)
BETA = np.exp(DZ * ZS)                    # the tables, made once
TT = np.exp(DELTA * BETA)
EE = np.exp(ASH * BETA)                   # (sqrt 2 + 1)^beta
SEG = 3000

class Cycle:
    def __init__(self, m, R):
        self.H = m * np.ones(R); self.z = np.zeros(R, dtype=np.int64)
        self.zmin = self.z.copy(); self.zmax = self.z.copy()
    def step(self, x):
        i = self.z + ZMAX
        T = TT[i]; E = EE[i]
        side = x > self.H                                  # first read
        far = np.where(side, x > self.H * E, ~(x > self.H / E))    # second read
        j = np.where(side, np.where(far, 3, 2), np.where(far, 0, 1))
        self.H = np.where(side, self.H * T, self.H / T)    # the write: pivot toward the kept side
        self.z = np.clip(self.z + np.where(far, 1, -1), -ZMAX, ZMAX)   # aperture opens on far, closes on near
        self.zmin = np.minimum(self.zmin, self.z); self.zmax = np.maximum(self.zmax, self.z)
        return j
    def spread(self):                                      # the inner half-width in ln, a writer's translation
        return ASH * BETA[self.z + ZMAX]

# ------------------------------------------------------------------------------------------------ Track A
GAMMAS = [1.0, 4.0, 1.0, 16.0, 1.0, 0.25] * 6
NA = SEG * len(GAMMAS)
THR = 0.25

def kinds(G):
    out = []
    for j in range(1, len(G)):
        a, b = G[j - 1], G[j]
        out.append(f"to {b:g}" if b != 1.0 else f"1 from {a:g}")
    return out

def trackA(S, m, D0, A0, M0):
    """Spread jumping: S is (NA, R); m the streams' median, D0 their full-scan median absolute deviation of ln s about
    ln m, A0 their mean |ln s - M0|, M0 their mean ln s. Segment j carries x = m (s/m)^gamma_j."""
    N, R = S.shape
    lm = math.log(m) if np.isscalar(m) else np.log(m)
    C = Cycle(m, R); mu = lm * np.ones(R); ad = A0 * np.ones(R)
    KD = kinds(GAMMAS); sums = {}; recs = {k: [] for k in KD}
    kept = {g: np.zeros((4, R)) for g in set(GAMMAS)}
    LS = np.log(S); cols = np.arange(R)
    for jseg, gam in enumerate(GAMMAS):
        ly = lm + gam * (LS[jseg * SEG:(jseg + 1) * SEG] - lm)         # the injection, the stream's
        X = np.exp(ly)
        dt = gam * D0; at = gam * A0; ltD = lm + gam * (M0 - lm)
        acc = np.zeros((4, R)); cnt = 0
        hC = np.full(R, SEG + 1); hD = np.full(R, SEG + 1)
        for t in range(SEG):
            j = C.step(X[t])
            y = ly[t]; mu += G_ * (y - mu); ad += G_ * (np.abs(y - mu) - ad)
            eC = np.log(C.spread() / dt); eD = np.log(ad / at)
            if jseg > 0:
                hC = np.where((hC > SEG) & (np.abs(eC) < THR), t + 1, hC)
                hD = np.where((hD > SEG) & (np.abs(eD) < THR), t + 1, hD)
            if t >= 1000:
                acc[0] += eC ** 2; acc[1] += eD ** 2
                acc[2] += (np.log(C.H) - lm) ** 2; acc[3] += (mu - ltD) ** 2
                cnt += 1
                kept[gam][j, cols] += 1
        sums.setdefault(gam, []).append((acc, cnt))
        if jseg > 0: recs[KD[jseg - 1]].append((hC, hD))
    out = {"steady": {}, "recovery": {}, "zmin": C.zmin, "zmax": C.zmax, "kept": {}}
    for gam, lst in sums.items():
        out["steady"][gam] = np.sqrt(sum(x[0] for x in lst) / sum(x[1] for x in lst))
        out["kept"][gam] = kept[gam] / kept[gam].sum(axis=0)
    for kd, lst in recs.items():
        out["recovery"][kd] = (np.median(np.stack([h[0] for h in lst]), axis=0),
                               np.median(np.stack([h[1] for h in lst]), axis=0))
    return out

# ------------------------------------------------------------------------------------------------ Track B
JUMPS = [sg * size for _ in range(6) for size in (1, 5, 10) for sg in (+1, -1)]   # BTL's 36 jumps, decades
NB = SEG * (len(JUMPS) + 1)
LN10 = math.log(10.0)

def trackB(S, m, M0):
    """V* jumping (BTL's Track 2): x = V* s, ln V* stepping by the decades in JUMPS. The cycle against BTL's
    fixed-step one-bit loop and the log filter, scored on location, each against its own target: the cycle's pivot and
    the one-bit loop against ln(V* m), the log filter against ln V* + M0 (M0 the stream's mean ln s)."""
    N, R = S.shape
    lm = math.log(m) if np.isscalar(m) else np.log(m)
    C = Cycle(m, R); Hb = m * np.ones(R); a = math.exp(DELTA); L = lm * np.ones(R)
    acc = np.zeros((3, R)); cnt = 0; rec = {1: [], 5: [], 10: []}
    lv = 0.0
    for jseg in range(len(JUMPS) + 1):
        if jseg > 0: lv += JUMPS[jseg - 1] * LN10
        X = math.exp(lv) * S[jseg * SEG:(jseg + 1) * SEG]
        LX = lv + np.log(S[jseg * SEG:(jseg + 1) * SEG])
        tgt = lv + lm
        h = np.full((3, R), SEG + 1)
        for t in range(SEG):
            x = X[t]
            C.step(x)
            Hb = np.where(x > Hb, Hb * a, Hb / a)
            L += G_ * (LX[t] - L)
            e = np.stack([np.log(C.H) - tgt, np.log(Hb) - tgt, L - (lv + M0)])
            if jseg > 0:
                h = np.where((h > SEG) & (np.abs(e) < SIG), t + 1, h)
            if t >= 1000 and jseg > 0:
                acc += e ** 2; cnt += 1
        if jseg > 0: rec[abs(JUMPS[jseg - 1])].append(h)
    return {"steady": np.sqrt(acc / cnt),
            "recovery": {d: np.median(np.stack(v), axis=0) for d, v in rec.items()},
            "zmin": C.zmin, "zmax": C.zmax}
