# K for n independent parts under three criteria for telling two counts apart. Exact to rounding, under a second.
# R1659's parts route gave K = sqrt(pi e n / 2) by entropy (KMS). The same sqrt(n) law holds under any criterion;
# its constant is the criterion's, so two "routes" with different constants may be two criteria, not two things.
from math import pi, e, sqrt, lgamma, log, exp
from statistics import NormalDist
def H(n):  # entropy of Bin(n, 1/2), bits
    t = []
    for k in range(n + 1):
        lp = lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) - n * log(2)
        t.append(-exp(lp) * lp / log(2))
    return sum(t)
z75 = NormalDist().inv_cdf(0.75)
print("K / sqrt(n) for n parts, by criterion")
print(f"{'n':>7} {'entropy 2^H':>12} {'one sd apart':>13} {'75% choice':>11}")
for n in (16, 64, 256, 1024, 4096, 16384):
    ent = 2 ** H(n) / sqrt(n)
    sd = pi                    # the split's spread is sqrt(n)/2 over a step of the turn; slots one sd apart: pi*sqrt(n)
    ch = pi / (sqrt(2) * z75)       # a 75% two-way choice needs a step of the turn of z75/sqrt(2n), sqrt(2)*z75 = 0.954 of the spread
    # (put right 26 Dec 2026: it had 2*sqrt(2)*z75/sqrt(n) = 1.908/sqrt(n), KMS's step in ln of the ratio, which is twice the turn's)
    print(f"{n:>7} {ent:>12.4f} {sd:>13.4f} {ch:>11.4f}")
print(f"limits: sqrt(pi e / 2) = {sqrt(pi*e/2):.4f}, pi = {pi:.4f}, pi / (sqrt 2 z_0.75) = {pi/(sqrt(2)*z75):.4f}")
print(f"the 75% step in ln of the ratio, 2 sqrt(2) z_0.75 = {2*sqrt(2)*z75:.4f} (kms-plan.md: 1.908), in turns half of it")
