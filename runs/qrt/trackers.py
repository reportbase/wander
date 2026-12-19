"""QRT (plans/qrt-plan.md): the trackers, shared by the band (band.py, simulated streams, run before the data) and the
run on the data (written after the plan), so both score the same lines.

The read: three one-bit loops on three pivots, started at the edges of K = 4 equal-heat slots about the thumb
(H(sqrt 2 - 1), H, H(sqrt 2 + 1): roots only), each moved by its write. The lower edge steps up once when the arriving
amount is above it and down three times when not, so it rests where a quarter of the stream lies below; the upper the
mirror; the middle +1/-1, the median. The spread is read off as ln(H3/H1), the log quartile ratio (a writer's
translation, made only to score). Comparisons only, strictly x > H.

The DHV's referees: a running mean of ln x and a running mean of |ln x - mu|, the mean absolute deviation of ln x
about its running mean, each against its own full-scan target.

Every function works on columns: the band runs many simulated streams side by side, the data run one.
"""
import math
import numpy as np

PI = math.pi
R2 = math.sqrt(2.0)
LO0, HI0 = R2 - 1.0, R2 + 1.0            # K = 4 equal-heat slot edges about the thumb (the stage's quartiles)
C_MED = PI / 2                           # the stage's 1/(2 f(0)): BTL A3's decaying step for the median
C_Q = PI * R2 / 4                        # the stage's 1/(4 f(q)), f(q) = 1/(pi sqrt 2) at a quartile of ln s

# ------------------------------------------------------------------------------------------------ Track 1
def track1(LY, ln_start):
    """Stationary: LY is (n, B) ln x, B blocks side by side; ln_start the thumb ln(V* m) of each block.
    The read with decaying steps (Robbins-Monro, the stage's constants, named); the DHV with running means.
    Returns ln H1, ln H2, ln H3 and mu, ad after n cycles."""
    n, B = LY.shape
    L1 = ln_start + math.log(LO0); L2 = ln_start.copy(); L3 = ln_start + math.log(HI0)
    mu = np.zeros(B); ad = np.zeros(B)
    for k in range(1, n + 1):
        y = LY[k - 1]
        u = C_Q / k
        L1 += np.where(y > L1, u, -3.0 * u)
        L3 += np.where(y > L3, 3.0 * u, -u)
        L2 += np.where(y > L2, C_MED / k, -C_MED / k)
        mu += (y - mu) / k
        ad += (np.abs(y - mu) - ad) / k
    return L1, L2, L3, mu, ad

# ------------------------------------------------------------------------------------------------ Track 2
SIG = 0.2
DELTA = 4 * SIG ** 2 / PI                # BTL's matching: the median loop's steady RMS sqrt(pi delta/4) = 0.2
G_ = 2 * DELTA / PI                      # the log filter's gain at the same tau = pi/(2 delta)
SEG = 3000
GAMMAS = [1.0, 4.0, 1.0, 16.0, 1.0, 0.25] * 6          # the spread's power, one a segment, 36 segments
NCYC = SEG * len(GAMMAS)
THR = 0.25                               # recovery: first cycle with |ln(est/target)| < THR

def kinds():
    """The jump kinds, in order: into 4, 16, 1/4, and back to 1 from each."""
    out = []
    for j in range(1, len(GAMMAS)):
        a, b = GAMMAS[j - 1], GAMMAS[j]
        out.append(f"to {b:g}" if b != 1.0 else f"1 from {a:g}")
    return out

def track2(S, m, W0, A0, M0):
    """Spread jumping: S is (NCYC, R) slopes (or amounts), R streams side by side; m their median, W0 their full-scan
    ln(q3/q1), A0 their full-scan mean |ln s - mean ln s|, M0 their full-scan mean ln s (arrays of R, or scalars).
    Segment j carries x = m (s/m)^gamma_j: the median kept, every log spread times gamma_j.
    Returns, per gamma, the steady RMS (cycles 1000-3000 of each segment) of the read's and the DHV's relative spread
    error and of their location errors; per jump kind, the median recovery; and the largest |k| any of the read's three counters reached."""
    N, R = S.shape
    lm = np.log(m) * np.ones(R)
    a = math.exp(DELTA); a3 = a ** 3
    H1 = m * LO0 * np.ones(R); H2 = m * np.ones(R); H3 = m * HI0 * np.ones(R)
    k1 = np.zeros(R, dtype=np.int64); k2 = k1.copy(); k3 = k1.copy()
    kabs = np.zeros(R, dtype=np.int64)
    mu = lm.copy(); ad = A0 * np.ones(R)
    sums = {}; recs = {kd: [] for kd in kinds()}
    LS = np.log(S)
    for j, gam in enumerate(GAMMAS):
        ly = lm + gam * (LS[j * SEG:(j + 1) * SEG] - lm)        # the injection: the stream's, outside the trackers
        X = np.exp(ly)
        wt = gam * W0; at = gam * A0; ltD = lm + gam * (M0 - lm)
        acc = np.zeros((4, R)); cnt = 0
        hitR = np.full(R, SEG + 1); hitD = np.full(R, SEG + 1)
        for t in range(SEG):
            x = X[t]
            up = x > H1; H1 = np.where(up, H1 * a, H1 / a3); k1 += np.where(up, 1, -3)
            up = x > H2; H2 = np.where(up, H2 * a, H2 / a); k2 += np.where(up, 1, -1)
            up = x > H3; H3 = np.where(up, H3 * a3, H3 / a); k3 += np.where(up, 3, -1)
            kabs = np.maximum(kabs, np.maximum(np.abs(k1), np.maximum(np.abs(k2), np.abs(k3))))
            y = ly[t]                                                   # the DHV's one ln a cycle
            mu += G_ * (y - mu); ad += G_ * (np.abs(y - mu) - ad)
            # scoring (the referee's, not the trackers')
            w = np.log(H3 / H1)
            eR = np.log(np.maximum(w, DELTA / 2) / wt)
            eD = np.log(ad / at)
            if j > 0:
                hitR = np.where((hitR > SEG) & (np.abs(eR) < THR), t + 1, hitR)
                hitD = np.where((hitD > SEG) & (np.abs(eD) < THR), t + 1, hitD)
            if t >= 1000:
                acc[0] += eR ** 2; acc[1] += eD ** 2
                acc[2] += (np.log(H2) - lm) ** 2; acc[3] += (mu - ltD) ** 2
                cnt += 1
        sums.setdefault(gam, []).append((acc, cnt))
        if j > 0:
            recs[kinds()[j - 1]].append((hitR, hitD))
    out = {"steady": {}, "recovery": {}, "kabs": kabs}
    for gam, lst in sums.items():
        A = sum(x[0] for x in lst); C = sum(x[1] for x in lst)
        out["steady"][gam] = np.sqrt(A / C)                     # rows: read spread, DHV spread, read loc, DHV loc
    for kd, lst in recs.items():
        out["recovery"][kd] = (np.median(np.stack([h[0] for h in lst]), axis=0),
                               np.median(np.stack([h[1] for h in lst]), axis=0))
    return out
