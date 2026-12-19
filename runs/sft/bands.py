# SFT bands (R1668): the spread of each statistic of the measured part across whole simulated samples, run before
# any figure file is opened. It reads no measured value. The model is the plan's: counts in a panel are draws from
# the exact shares at a contrast q (the play's, not predicted), n counts to a distribution. The settings' pairs
# (C, S) are the writer's translation of the sixteen pivots, a sixteenth of a turn apart; the simulation is the
# play, so numpy's cosine and sine stand here and nowhere in the read.
#   python3 runs/sft/bands.py > runs/sft/bands.txt
import numpy as np

SEED = 20261219
NS = [25, 50, 100, 200, 400, 800, 1600, 3200, 6400]
QS = [0.5, 0.75, 1.0]
B = 4000
J = np.arange(16)
C, S = np.cos(2 * np.pi * J / 16), np.sin(2 * np.pi * J / 16)
X = np.stack([np.ones(16), C, S], axis=1)
PINV = np.linalg.pinv(X)


def pts(x, lo=0.5, hi=99.5):
    return np.percentile(x, lo), np.percentile(x, hi)


def panel_a(n, q, rng):
    # outputs 00, 01, 10, 11 (first digit kept written last): 1/4 + q/8, 1/4, 1/4 - q/8, 1/4
    p = np.array([0.25 + q / 8, 0.25, 0.25 - q / 8, 0.25])
    k = rng.multinomial(n, p, size=B) / n
    return dict(d01=np.abs(k[:, 1] - 0.25), d11=np.abs(k[:, 3] - 0.25), s=np.abs(k[:, 0] + k[:, 2] - 0.5),
                g=k[:, 0] - k[:, 2])


def panel_b(n, rng):
    k = rng.binomial(n, 0.5, size=B) / n
    return np.abs(k - 0.5)


def panel_cd(n, q, rng):
    # at a setting: C0&W2, C0&W01, C1&W2, C1&W01 = (1 + qC)/4, 1/4, (1 - qC)/4, 1/4
    out = {k: [] for k in ("rms_f", "rms_l", "t", "k", "amp_l", "lev_f", "lev_l", "e9", "e8")}
    for _ in range(B):
        sh = np.empty((16, 4))
        for j in range(16):
            p = np.array([(1 + q * C[j]) / 4, 0.25, (1 - q * C[j]) / 4, 0.25])
            sh[j] = rng.multinomial(n, p) / n
        co = PINV @ sh                       # rows: level, C part, S part; columns: the four series
        res = sh - X @ co
        rms = np.sqrt((res ** 2).sum(axis=0) / 13)
        amp = np.hypot(co[1], co[2])
        out["rms_f"].append(max(rms[0], rms[2]))
        out["rms_l"].append(max(rms[1], rms[3]))
        out["t"].append(max(abs(co[2, 0] / co[1, 0]), abs(co[2, 2] / co[1, 2])))   # the leftover slope of the zero
        out["k"].append(abs(amp[0] - amp[2]) / (amp[0] + amp[2]))
        out["amp_l"].append(max(amp[1], amp[3]))
        out["lev_f"].append(max(abs(co[0, 0] - 0.25), abs(co[0, 2] - 0.25)))
        out["lev_l"].append(max(abs(co[0, 1] - 0.25), abs(co[0, 3] - 0.25)))
        # panel e: the pivot's mean over the half turn, the difference of the two whole-pair shares
        d = sh[:, 0] - sh[:, 2]
        out["e9"].append(abs(d[:9].mean()))
        out["e8"].append(abs(d[:8].mean() - q / 16))
    return {k: np.array(v) for k, v in out.items()}


print("SFT bands. %d whole samples a cell; seed %d; no measured value read." % (B, SEED))
print("\nPanel a (the two-bit output): 99% points of |P01 - 1/4|, |P11 - 1/4|, |P00 + P10 - 1/2| (the widest over")
print("q = 0.5, 0.75, 1) and the 0.5% point of P00 - P10 at q = 0.5 and its 99.5% point at q = 1")
print("%6s %9s %9s %9s %10s %10s" % ("n", "|d01|", "|d11|", "|s|", "g low", "g high"))
for i, n in enumerate(NS):
    w = {"d01": 0, "d11": 0, "s": 0}
    glo = ghi = None
    for q in QS:
        r = panel_a(n, q, np.random.default_rng([SEED, 1, i, int(q * 100)]))
        for k in w:
            w[k] = max(w[k], np.percentile(r[k], 99))
        if q == 0.5:
            glo = np.percentile(r["g"], 0.5)
        if q == 1.0:
            ghi = np.percentile(r["g"], 99.5)
    print("%6d %9.4f %9.4f %9.4f %10.4f %10.4f" % (n, w["d01"], w["d11"], w["s"], glo, ghi))

print("\nPanel b (the first read): the 99% point of |P0 - 1/2|")
print("%6s %9s" % ("n", "|d|"))
for i, n in enumerate(NS):
    print("%6d %9.4f" % (n, np.percentile(panel_b(n, np.random.default_rng([SEED, 2, i])), 99)))

print("\nPanels c and d (sixteen pivots, n counts a pivot over the four detectors): 99% points, the widest over q")
print("rms_f, rms_l: a series' rms about its fit, whole pair and corner; t: the zero's leftover slope; k: the two")
print("fringes' sizes apart, (A0 - A2)/(A0 + A2); amp_l: a corner line's fitted size; lev_f, lev_l: a level off 1/4;")
print("e9, e8: |mean over nine pivots of C0W2 - C1W2|, and over eight less q/16")
print("%6s %8s %8s %8s %8s %8s %8s %8s %8s %8s" % ("n", "rms_f", "rms_l", "t", "k", "amp_l", "lev_f", "lev_l",
                                                 "e9", "e8"))
for i, n in enumerate(NS):
    w = {}
    for q in QS:
        r = panel_cd(n, q, np.random.default_rng([SEED, 3, i, int(q * 100)]))
        for k, x in r.items():
            w[k] = max(w.get(k, 0), np.percentile(x, 99))
    print("%6d %8.4f %8.4f %8.4f %8.4f %8.4f %8.4f %8.4f %8.4f %8.4f" % (
        n, w["rms_f"], w["rms_l"], w["t"], w["k"], w["amp_l"], w["lev_f"], w["lev_l"], w["e9"], w["e8"]))
