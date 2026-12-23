# Packaging and the primes (R1795): reads in order and in no order, exact in pairs.
# A relation is (a, b), a > 0, b >= 0, whole numbers; its share is b/a. The ring of a read runs
# from home (all a) to the horizon (all b), closed by the join; a read of K slots tells which
# K-th of the ring the share is in. Everything is exact in whole numbers: no angle, no pi.
# Run: python3 -I runs/prime-share/packaging.py  (about 13 s)
from math import gcd, atan2, pi
from itertools import product

def quad(c, d):
    # which quarter of the full turn the relation (c, d) points into, 0..3
    if c > 0 and d >= 0: return 0
    if c <= 0 and d > 0: return 1
    if c < 0 and d <= 0: return 2
    return 3

def mul(z, w):
    a, b = z; c, d = w
    x, y = a*c - b*d, a*d + b*c
    g = gcd(x, y) or 1
    return (x//g, y//g)

def slot(z, K):
    # the slot of K a share is in: the quarter turns passed while the relation
    # is related with itself K times (each step turns it less than a quarter)
    w, q, j = (1, 0), 0, 0
    for _ in range(K):
        w = mul(w, z); q2 = quad(*w); j += (q2 - q) % 4; q = q2
    return j

def fold(z, K):
    # the K-fold on the ring: relate K times, then turn back the quarter turns passed
    w = (1, 0)
    for _ in range(K): w = mul(w, z)
    for _ in range(quad(*w)): w = (w[1], -w[0])        # turn back a quarter: times -i
    return w

def factorizations(K):
    return [(m, K//m) for m in range(2, K) if K % m == 0]

def prime_powers(K):
    out, p = [], 2
    while p*p <= K:
        if K % p == 0:
            e = 1
            while K % p == 0: K //= p; e *= p
            out.append(e)
        p += 1
    if K > 1: out.append(K)
    return out

R = [(a, b) for a in range(1, 26) for b in range(0, 26) if gcd(a, b) == 1]
print(f"{len(R)} relations, a in 1..25, b in 0..25, lowest terms\n")

print("1. The slot by quarter turns passed, against the angle (floats as a check only)")
bad = 0
for K in range(2, 61):
    for z in R:
        x = atan2(z[1], z[0]) / (pi/2)
        f = K*x
        if abs(f - round(f)) < 1e-9: continue           # exact edges: home and the nexus
        bad += slot(z, K) != int(f)
print(f"   K = 2..60: {bad} disagreements\n")

print("2. In order: read K1, lay the kept slot out (the K1-fold), read K2")
bad = tot = 0
for K in range(4, 61):
    for K1, K2 in factorizations(K):
        for z in R:
            tot += 1
            bad += slot(z, K) != slot(z, K1)*K2 + slot(fold(z, K1), K2)
print(f"   every factoring K1 x K2 of K = 4..60, both orders: {tot} reads, {bad} wrong")
z = (7, 5)
print(f"   (7, 5) at K = 6: slot {slot(z, 6)}; 2 then 3 records "
      f"({slot(z, 2)}, {slot(fold(z, 2), 3)}), 3 then 2 records ({slot(z, 3)}, {slot(fold(z, 3), 2)})\n")

print("3. In no order: read K1 of the K2-fold and K2 of the K1-fold")
rows = []
for K in range(4, 61):
    for K1, K2 in factorizations(K):
        if K1 > K2: continue
        okmod = all(slot(fold(z, K2), K1) == slot(z, K) % K1 and
                    slot(fold(z, K1), K2) == slot(z, K) % K2 for z in R)
        seen, coll = {}, False
        for z in R:
            key = (slot(fold(z, K2), K1), slot(fold(z, K1), K2))
            if seen.setdefault(key, slot(z, K)) != slot(z, K): coll = True
        labels = len({(j % K1, j % K2) for j in range(K)}) == K
        rows.append((K, K1, K2, gcd(K1, K2) == 1, okmod, not coll, labels))
print(f"   each part gives the slot's remainder: {all(r[4] for r in rows)} ({len(rows)} factorings)")
agree = all((r[3] == r[5]) and (r[3] == r[6]) for r in rows)
print(f"   the two parts give the slot exactly when they share no factor: {agree}")
for r in rows:
    if r[0] in (4, 6, 8, 12, 30):
        print(f"     K = {r[0]:2} = {r[1]} x {r[2]}: share no factor {r[3]!s:5}, slot told {r[5]}")
print()

print("4. The finest split in no order is into prime powers, one way")
ok = True
for K in range(2, 61):
    pp = prime_powers(K)
    for z in R:
        j = slot(z, K)
        parts = [slot(fold(z, K//q), q) for q in pp]
        ok &= all(parts[i] == j % q for i, q in enumerate(pp))
        # the parts give j back, one way
        ok &= [i for i in range(K) if all(i % q == parts[n] for n, q in enumerate(pp))] == [j]
print(f"   K = 2..60, each prime-power part read of the rest's fold, the slot back one way: {ok}")
print(f"   prime powers below 61 with no split in no order: "
      f"{[K for K in range(2, 61) if len(prime_powers(K)) == 1 and K not in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59)]}")
z = (11, 3)
print(f"   (11, 3) at 256: slot {slot(z, 256)}; eight reads of 2 in order give "
      f"{''.join(str(slot(fold(z, 2**k), 2)) for k in range(8))}, read as binary "
      f"{int(''.join(str(slot(fold(z, 2**k), 2)) for k in range(8)), 2)}")
ok = True
for K in range(2, 1001):
    phi = sum(1 for i in range(1, K+1) if gcd(i, K) == 1)
    prod = 1
    for q in prime_powers(K):
        prod *= sum(1 for i in range(1, q+1) if gcd(i, q) == 1)
    ok &= phi == prod
print(f"   the cost of laying edges exactly splits the same way, phi(K) = product over prime powers, K <= 1000: {ok}\n")

print("5. Members packaged add; slots in order multiply")
def trees(n):
    # every way to package n members down to pairs; count the relations of two in each
    if n == 1: return [0]
    out = []
    for k in range(1, n):
        for l in trees(k):
            for r in trees(n - k): out.append(l + r + 1)
    return out
print("   " + ", ".join(f"n = {n}: {len(trees(n))} packagings, relations {sorted(set(trees(n)))}" for n in range(2, 8)))
ok = all(len(set(trees(m))) == 1 and list(set(trees(m)))[0] == m - 1 for m in range(1, 9))
print(f"   a package of m as one member of n: m + n - 1 members, (m - 1) + (n - 1) relations, for m, n <= 8: {ok}")
