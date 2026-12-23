"""J under aggregation (23 Dec 2026; Tom: "Maybe any distoration would make aggregations of larger structures
impossible, so aggregatsions must discover a J that is small enough that makes larger aggregations even possible.";
"yes", to the check offered).

J(K) = 1 - sinc^2(pi/2K), what a read of K even slots misses of the whole (Reads and Writes §3, "What K slots hold").
On the stage the turn is even, so a relation lumped into its slot (taken at the slot's middle) is off in its turn by an
error even over one slot, width pi/K. Composing relations adds turns (tangent addition), so m lumped parts composed are
off by the sum of m such errors.

  1. J's leading term is the lumping variance (pi/K)^2/12: exact series, and the ratio at K = 2 ... 4096.
  2. Composing relations as pairs is adding turns: m lumped parts, the aggregate's error variance against
     m (pi/K)^2 / 12 = m J0, simulated (floats, seeded).
  3. How often the aggregate falls in another slot than the true aggregate, by m and K, and with K grown as sqrt(m).
  4. n J for K grown with n by four laws: sqrt (two criteria, R1802), n^0.4, log n, and n.
Seeded, floats; a reading, classical (quantization noise adds: Bennett 1948; Widrow 1956), not searched.
"""
import math, random
from fractions import Fraction

def J(K): x = math.pi / (2 * K); return 1 - (math.sin(x) / x) ** 2
def J0(K): return math.pi ** 2 / (12 * K * K)

print("1. J against the lumping variance (pi/K)^2/12")
# sinc^2(x) = 1 - x^2/3 + 2x^4/45 - ...; with x = pi/2K: J = x^2/3 - 2x^4/45 + ... = pi^2/(12K^2) - pi^4/(360K^4) + ...
print("   series: J = pi^2/(12 K^2) - pi^4/(360 K^4) + ...   (sinc^2 x = 1 - x^2/3 + 2x^4/45 - ..., x = pi/2K)")
for K in (2, 3, 4, 8, 16, 64, 256, 4096):
    print(f"   K = {K:5d}   J = {J(K):.6e}   (pi/K)^2/12 = {J0(K):.6e}   ratio {J(K) / J0(K):.6f}")

rng = random.Random(1803)
def lump(t, K):                       # a turn in (-pi/2, pi/2) to its slot's middle
    w = math.pi / K; j = min(K - 1, int((t + math.pi / 2) / w)); return -math.pi / 2 + (j + 0.5) * w
def slot(t, K):
    t = (t + math.pi / 2) % math.pi - math.pi / 2; return min(K - 1, int((t + math.pi / 2) / (math.pi / K)))
def oplus(s, u):                      # tangent addition, the composition of two relations as slopes
    d = 1 - s * u; return math.inf if d == 0 else (s + u) / d
def times(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])   # two relations composed
def wrap(e): return (e + math.pi / 2) % math.pi - math.pi / 2

print("\n2. m lumped parts composed: the aggregate's error variance against m (pi/K)^2/12")
T = 20000
for K in (4, 16, 64):
    for m in (1, 4, 16, 64):
        v = 0.0; vs = 0.0; ns = 0
        for _ in range(T):
            ts = [rng.uniform(-math.pi / 2, math.pi / 2) for _ in range(m)]
            e = wrap(sum(lump(t, K) for t in ts) - sum(ts)); v += e * e
            if m <= 4:                # the same as relations, pairs composed, no turn added (a slope passes the horizon)
                p1 = (1.0, 0.0); p2 = (1.0, 0.0)
                for t in ts: p1 = times(p1, (math.cos(t), math.sin(t))); p2 = times(p2, (math.cos(lump(t, K)), math.sin(lump(t, K))))
                es = wrap(math.atan2(p2[1], p2[0]) - math.atan2(p1[1], p1[0])); vs += es * es; ns += 1
        v /= T; extra = f"   as pairs {vs / ns / (m * J0(K)):.3f}" if ns else ""
        print(f"   K = {K:3d}  m = {m:3d}   var / (m (pi/K)^2/12) = {v / (m * J0(K)):.3f}{extra}")

print("   (K = 4 at m = 16 and 64: the error has spread over the whole half turn, its variance pi^2/12 at most)")
print("\n3. the aggregate in another slot than the true one (the aggregate read at the parts' K)")
def wrong(K, m, T=8000):
    w = 0
    for _ in range(T):
        ts = [rng.uniform(-math.pi / 2, math.pi / 2) for _ in range(m)]
        w += slot(sum(ts), K) != slot(sum(lump(t, K) for t in ts), K)
    return w / T
for K in (8, 64):
    print(f"   K = {K:3d}: " + "  ".join(f"m={m}: {wrong(K, m):.3f}" for m in (1, 2, 4, 16, 64)))
print("   the aggregate read at K_agg = 8, its parts at K = 8 sqrt(m) (odd):")
for m in (1, 4, 16, 64, 256):
    Kp = int(8 * math.sqrt(m)) | 1; w = 0; Tm = 6000
    for _ in range(Tm):
        ts = [rng.uniform(-math.pi / 2, math.pi / 2) for _ in range(m)]
        w += slot(sum(ts), 8) != slot(sum(lump(t, Kp) for t in ts), 8)
    print(f"     m = {m:4d}  parts' K = {Kp:4d}   wrong slot {w / Tm:.3f}   m J0(parts) = {m * J0(Kp):.5f}")
print("   the same with the parts' K held at 8 (not grown):")
for m in (1, 4, 16, 64, 256):
    w = 0; Tm = 6000
    for _ in range(Tm):
        ts = [rng.uniform(-math.pi / 2, math.pi / 2) for _ in range(m)]
        w += slot(sum(ts), 8) != slot(sum(lump(t, 8) for t in ts), 8)
    print(f"     m = {m:4d}  parts' K =    8   wrong slot {w / Tm:.3f}   m J0(parts) = {m * J0(8):.5f}")

print("\n4. n J(K) as K grows with n")
laws = [("sqrt(pi e n / 2)  (entropy, R1659)", lambda n: math.sqrt(math.pi * math.e * n / 2)),
        ("pi sqrt(n)        (one sd apart)", lambda n: math.pi * math.sqrt(n)),
        ("n^0.4", lambda n: n ** 0.4), ("log2 n", lambda n: math.log2(n)), ("n", lambda n: n)]
ns = (16, 256, 4096, 65536, 2 ** 20)
for name, f in laws:
    print(f"   K = {name:36s} " + "  ".join(f"{n * J(max(2, round(f(n)))):9.4f}" for n in ns))
print(f"   columns n = {ns}; limits: pi/(6e) = {math.pi / (6 * math.e):.5f}, 1/12 = {1 / 12:.5f};"
      f" J(2) = 1 - 8/pi^2 = {1 - 8 / math.pi ** 2:.5f} (not the same number)")
