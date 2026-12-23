# Which K a read uses: what the premises and the primes say of K, and what they leave.
# Run: python3 -I runs/which-k/check.py  (about 4 s; R1796)
# Relations (a, b) are whole numbers; the slot is told by signs only, with no angle and no root.
from math import gcd, atan2, pi, sin, log2, log, erf, sqrt, atan

def quad(c, d):
    if c > 0 and d >= 0: return 0
    if c <= 0 and d > 0: return 1
    if c < 0 and d <= 0: return 2
    return 3

def slot_by_signs(z, K):
    # relate (a, b) with itself K times; each step turns it less than a quarter, so the
    # quarter turns passed, read off the signs of the two parts, are the slot of K
    a, b = z; c, d = 1, 0; q = j = 0; big = 0
    for _ in range(K):
        c, d = c*a - d*b, c*b + d*a
        q2 = quad(c, d); j += (q2 - q) % 4; q = q2
        big = max(big, len(str(abs(c))), len(str(abs(d))))
    return j, big

def phi(n): return sum(1 for i in range(1, n+1) if gcd(i, n) == 1)

R = [(a, b) for a in range(1, 31) for b in range(0, 31) if gcd(a, b) == 1]

print("1. The slot of any K is told by signs, with no root")
bad = n = 0; digits = {}
for K in range(2, 121):
    for z in R:
        f = K * atan2(z[1], z[0]) / (pi/2)
        if abs(f - round(f)) < 1e-9: continue
        j, big = slot_by_signs(z, K); n += 1; bad += j != int(f)
        digits[K] = max(digits.get(K, 0), big)
print(f"   {len(R)} relations (a, b <= 30), K = 2..120: {n} slots, {bad} unlike the angle's (floats as a check only)")
print(f"   the whole numbers grow with K: at most {digits[2]}, {digits[12]}, {digits[60]}, {digits[120]} digits at K = 2, 12, 60, 120")
print("   naming the edges as shares costs phi(K), the edges' degree (Lehmer 1933; Niven 1956; checked in §6a for K = 2..13):")
print("   " + ", ".join(f"{K}: {phi(K)}" for K in (2, 3, 4, 5, 6, 7, 8, 12, 16, 30, 60, 120)))
print(f"   K with phi(K) = 1, the edges in fractions: {[K for K in range(2, 1001) if phi(K) == 1]} (K <= 1000)\n")

print("2. What the stage says of K runs one way as K grows")
info = [sin(pi/(2*K))**2 / (pi/(2*K))**2 for K in range(2, 257)]
print(f"   each slot 1/K of the weight; bits log2 K; the share of the whole held, sinc^2(pi/2K):")
print("   " + ", ".join(f"K = {K}: {sin(pi/(2*K))**2/(pi/(2*K))**2:.4f}" for K in (2, 3, 4, 8, 16, 64, 256)))
print(f"   rising at every step K = 2..256: {all(b > a for a, b in zip(info, info[1:]))}; no K inside is singled out\n")

print("3. Nor does the paint single one out: the bits the kept slot carries, H_K = log2 K - D_K")
def cdf_even(s): return 2/pi*atan(s)
def cdf_bl(s): return s/(1+s)                       # even on the chord a = 1/(1 + s)
def cdf_cube(s): return 1 - 1/(1+s)**2              # 2/(1 + s)^3, not kept by the exchange
def cdf_logn(mu, sg):
    return lambda s: 0.0 if s <= 0 else 0.5*(1+erf((log(s)-mu)/(sg*sqrt(2))))
paints = [("even (the stage)", cdf_even), ("Bayes-Laplace", cdf_bl), ("2/(1 + s)^3", cdf_cube),
          ("lognormal, median e, sd 1", cdf_logn(1, 1)), ("lognormal, median e^3, sd 0.3", cdf_logn(3, 0.3))]
def HD(cdf, K):
    e = [0.0] + [cdf(atan_inv) for atan_inv in [__import__('math').tan(j*pi/(2*K)) for j in range(1, K)]] + [1.0]
    p = [max(e[j+1]-e[j], 0.0) for j in range(K)]
    H = max(0.0, -sum(x*log2(x) for x in p if x > 0))
    return H, log2(K) - H
for name, c in paints:
    Hs = [HD(c, K)[0] for K in range(2, 129)]
    dbl = [HD(c, 2**m)[0] for m in range(1, 8)]
    print(f"   {name:31}: H at K = 2, 4, 16, 64 = {HD(c,2)[0]:.3f}, {HD(c,4)[0]:.3f}, {HD(c,16)[0]:.3f}, {HD(c,64)[0]:.3f}; "
          f"D = {HD(c,2)[1]:.4f}, {HD(c,4)[1]:.4f}, {HD(c,16)[1]:.4f}, {HD(c,64)[1]:.4f}")
    print(f"   {'':31}  H rising along doublings {all(b >= a for a, b in zip(dbl, dbl[1:]))}, "
          f"at every K = 2..128 {all(b >= a - 1e-12 for a, b in zip(Hs, Hs[1:]))}"
          f"{'' if all(b >= a - 1e-12 for a, b in zip(Hs, Hs[1:])) else ' (falls at ' + str(sum(b < a - 1e-12 for a, b in zip(Hs, Hs[1:]))) + ' steps from K to K + 1)'}"
          f", from K to every multiple of K {all(Hs[K*m-2] >= Hs[K-2] - 1e-12 for K in range(2, 65) for m in range(2, 128//K + 1))}; "
          f"H_K / log2 K, the share of the capacity used: {HD(c,2)[0]/1:.3f} at 2, {HD(c,128)[0]/7:.3f} at 128")
print()

print("4. Every K is reads of its primes in order (R1795); only 2 is free to name")
def pf(n):
    out, p = [], 2
    while p*p <= n:
        while n % p == 0: out.append(p); n //= p
        p += 1
    if n > 1: out.append(n)
    return out
print("   " + ", ".join(f"{K} = {' x '.join(map(str, pf(K)))}" for K in (6, 12, 30, 60, 120, 256)))
print("   the most slots for a naming cost of 1, 2, 4, 8, 16, 32: " +
      ", ".join(str(max(K for K in range(2, 2000) if phi(K) == c)) for c in (1, 2, 4, 8, 16, 32)))
