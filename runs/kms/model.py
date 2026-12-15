"""KMS model: K from a thing's own parts (plans/kms-plan.md). Written with the plan, before any data are read.

Reading (c) of the hypothesis: a thing of n parts, each with a face (one bit, fair), read as the faces summed, keeps
H(Bin(n, 1/2)) bits; its capacity K_eff = 2^H ~ sqrt(pi e n / 2), and the smallest step it resolves at the corner,
w = pi / K_eff ~ sqrt(2 pi / (e n)), falls as n^(-1/2). Readings (a) K = n and (b) K = 2^n given beside it.
Part 2: the test statistic on photon bins. A bin of length T holds n photons; a photon's face is the half of the bin it
arrived in; S = first - second. Under independent parts S | n has variance n (the binomial's, on +-1 faces), so
V = sum S^2 / sum n is 1; its sampling spread for B bins is checked here by simulation at Poisson counts, so the band
rule 1 +- (4 sqrt(2/B) + 0.01) can be read against it. Seed 20261228.
"""
import numpy as np, math, os, time
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def Hbin(n):
    if n > 20000: return 0.5 * math.log2(math.pi * math.e * n / 2)
    k = np.arange(n + 1); lp = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k]) - n * math.log(2)
    p = np.exp(lp); return float(-np.sum(p * lp) / math.log(2))
say("KMS model: K from a thing's own parts; seed 20261228")
say("\n1. Three readings of K for a thing of n one-bit parts: (a) K = n, log2 n bits; (b) K = 2^n, n bits;")
say("   (c) faces summed, H(Bin(n, 1/2)) bits, K_eff = 2^H, against sqrt(pi e n / 2); the corner step w = pi / K_eff")
say(f"   {'n':>7} {'(a) bits':>9} {'(b) bits':>9} {'(c) bits':>9} {'K_eff':>9} {'sqrt(pien/2)':>13} {'w = pi/K':>9} {'w sqrt(n)':>9}")
for n in [1, 2, 4, 16, 64, 256, 1024, 4096, 16384, 65536]:
    h = Hbin(n); K = 2 ** h
    say(f"   {n:>7} {math.log2(n):9.3f} {n:9d} {h:9.4f} {K:9.3f} {math.sqrt(math.pi * math.e * n / 2):13.3f} {math.pi / K:9.5f} {math.pi / K * math.sqrt(n):9.5f}")
say(f"   the limit of w sqrt(n): sqrt(2 pi / e) = {math.sqrt(2 * math.pi / math.e):.5f}; a 75% two-choice step on the same")
say(f"   sum, in ln of the faces' ratio, is 4 x 0.4769 / sqrt(n) = {4 * 0.47694:.5f} / sqrt(n): the same law, n^(-1/2), its")
say("   constant set by the criterion")
say("\n2. V = sum S^2 / sum n for B bins of Poisson(mu) photons, faces fair and independent: 400 simulated hours a case;")
say("   median, 0.5th-99.5th percentile, and the band rule 1 +- (4 sqrt(2/B) + 0.01)")
rng = np.random.default_rng(20261228)
for mu, B in [(20, 300000), (200, 30000), (2000, 3000), (20000, 300)]:
    v = []
    for _ in range(400):
        n = rng.poisson(mu, B); a = rng.binomial(n, 0.5); S = 2 * a - n
        v.append((S.astype(float) ** 2).sum() / n.sum())
    v = np.array(v); half = 4 * math.sqrt(2 / B) + 0.01
    say(f"   mu = {mu:>5}, B = {B:>6}: median {np.median(v):.4f}, band {np.percentile(v, 0.5):.4f}-{np.percentile(v, 99.5):.4f}; "
        f"rule 1 +- {half:.4f}")
say("\n3. What a trend in the rate does to V: a rate changing by a fraction g over one bin shifts S by about n g / 4 in mean;")
say("   V - 1 ~ n g^2 / 16. For a background changing 5% in 600 s at 2,000 photons a second:")
for Tb in [0.01, 0.1, 1, 10, 100, 300]:
    n = 2000 * Tb; g = 0.05 * Tb / 600
    say(f"   T = {Tb:>6} s: n ~ {n:>8.0f}, V - 1 ~ {n * g * g / 16:.3g}")
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
