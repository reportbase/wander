"""What in the world could lay a kept place over the whole again (plans/stretch.md). Places are shares of the ring
(0 to 1), a writer's bookkeeping. Exact in fractions where it says so; no data."""
from fractions import Fraction as F
import random, math
random.seed(3); R = lambda: F(random.randrange(1, 2**90), 2**90)
def om(s, t):                       # relate two ratios; None is the horizon
    if s is None and t is None: return F(0)
    if s is None or t is None:
        x = t if s is None else s; return None if x == 0 else -1/x
    d = 1 - s*t; return None if d == 0 else (s + t)/d

print("1. The same turn gone through K times is the handover of the turn (exact in ratios)")
ok = n = 0
for _ in range(2000):
    t = F(random.randrange(-99, 100), random.randrange(1, 100))
    for K in (2, 3, 4, 8):
        a, x = F(0), F(0)
        for _ in range(K): x = om(x, t)          # K goes, one after another, from home
        z = (1, 0); w = (t.denominator, t.numerator)
        for _ in range(K): z = (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])
        ok += x == (None if z[0] == 0 else F(z[1], z[0])); n += 1
print(f"   {ok} of {n}")

print("2. Read j after K^j goes, each from one known start, 2K places right round: the digits of the turn (fractions)")
for K in (2, 3, 8):
    good = 0
    for _ in range(500):
        t = R(); lo, w = F(0), F(1)
        for j in range(12):
            g = K**j; d = int((g*t % 1)*2*K)
            if j == 0: lo, w = F(d, 2*K), F(1, 2*K); continue
            c = [x for x in (F(d, 2*K*g) + F(m, g) for m in range(int(lo*g) - 1, int(lo*g) + 3)) if lo <= x < lo + w]
            assert len(c) == 1; lo, w = c[0], F(1, 2*K*g)
        good += lo <= t < lo + w and w == F(1, 2*K**12)
    print(f"   K = {K}: 12 reads, log2 2K at the first and log2 K at each after, one place left, {good} of 500; goes in all {sum(K**j for j in range(12))}")

print("4. Steadiness, K = 2, whole numbers of 2^-160: depth to which the digits are the thing's own (median of 400)")
B = 160; W = 2**B
def depth(e, kind):
    ds = []
    for _ in range(400):
        t = random.randrange(W); slip = random.gauss(0, e); d = 0; tot = 0; g = 1
        while d < 150:
            err = slip*g if kind == 's' else random.gauss(0, e)*math.sqrt(g) if kind == 'i' else random.gauss(0, e)
            if (g*t % W) >> (B-1) != ((g*t + int(err*W)) % W) >> (B-1): break
            d += 1; g *= 2
        ds.append(d)
    return sorted(ds)[200]
for e in (1e-3, 1e-6, 1e-9):
    print(f"   e = {e:g}, log2 1/e = {math.log2(1/e):.1f}: goes all slipping alike {depth(e,'s')}; each go its own slip {depth(e,'i')}")

print("5. Two alike met: (a, b) with (c, d) goes to (ac - bd, ad + bc). Alike it is the handover, unlike it is s with t; exact")
ok = 0
for _ in range(4000):
    a, b, c, d = (random.randrange(1, 99) for _ in range(4)); s, t = F(b, a), F(d, c)
    f = lambda p, q: None if p == 0 else F(q, p)
    ok += f(a*a - b*b, 2*a*b) == om(s, s) and f(a*c - b*d, a*d + b*c) == om(s, t)
print(f"   {ok} of 4000")

print("6. A row of doublers, each act knocked by about e (K = 2): whose bits are they?")
for e in (1e-2, 1e-4, 1e-6):
    same = [0]*40; N = 4000; ones = [0]*40
    for _ in range(N):
        x = random.randrange(2**80); y = x
        for j in range(40):
            bx, by = x >> 79, y >> 79; same[j] += bx == by; ones[j] += by
            x = (2*x) % 2**80; y = (2*y + int(random.gauss(0, e)*2**80)) % 2**80
    dep = next(j for j in range(40) if same[j] < .75*N)
    print(f"   e = {e:g}: the thing's own first place is told to about {dep} bits (log2 1/e = {math.log2(1/e):.1f}); at act 40 agree {same[39]/N:.3f}, ones {ones[39]/N:.3f}")

print("7. Bounces. One bounce of rays from a point L off: 1 + 2L/r. To and fro between two round things L apart, act after act")
for u in (F(1, 4), F(1, 2), F(1), F(2)):
    u = float(u); k = 0.; f = []                          # curvature of the front, thin bundle, lengths in r
    for _ in range(60): f.append(1 + u*k); k = k/(1 + u*k) + 2
    print(f"   L/r = {u}: one bounce {1 + 2*u:.4f}; act after act {f[-1]:.6f}, by 1 + u + root(u(u + 2)) {1 + u + math.sqrt(u*(u+2)):.6f}")

print("8. A clock of hands. Hand j goes K^j times as fast; one glance at n hands is n reads at once")
good = 0
for _ in range(500):
    t = R(); hands = [(12**j*t) % 1 for j in range(5)]; d = [int(h*12) for h in hands]
    good += sum(F(v, 12**(j+1)) for j, v in enumerate(d)) <= t < sum(F(v, 12**(j+1)) for j, v in enumerate(d)) + F(1, 12**5)
print(f"   five hands of twelve: {good} of 500")
print("9. What a kept place saves. Homes set beforehand: parts of the ring told, never more than 2K times all the goes")
worst = 0
for _ in range(3000):
    K = random.randrange(2, 9); gs = [random.randrange(1, 40) for _ in range(random.randrange(1, 9))]; cut = set()
    for g in gs:
        h = F(random.randrange(10**6), 10**6)
        cut |= {((h + F(i, 2*K))/g + F(j, g)) % 1 for i in range(2*K) for j in range(g)}
    worst = max(worst, len(cut)/(2*K*sum(gs)))
print(f"   3000 lots of reads: parts over 2K x goes at most {worst:.4f}")
print("   At K = 2, what n bits take (reads, goes), 2^n parts alike:")
for n in (8, 16, 32):
    m = 0; parts = 1; reads = goes = 0; g = 1
    while parts < 2**n: parts = 4 if reads == 0 else parts*2; goes += g; g *= 2; reads += 1
    print(f"   {n} bits: one start, waits doubled ({reads}, {goes}); one go each, homes spread beforehand ({2**n//4}, {2**n//4}); each kept place sets the next home ({n-1}, {n-1})")

print("10. The Mixmaster step on the ring of Kasner's three shares (p1 + p2 + p3 = 1 = sum of squares): how it winds")
def kas(x): return [(1 + 2*math.cos(x + 2*math.pi*i/3))/3 for i in range(3)]
def step(x):
    p = kas(x); m = min(p); q = [(-m if v == m else v + 2*m)/(1 + 2*m) for v in p]
    return math.atan2(-(q[1] - q[2])*math.sqrt(3)/2*1.0, (3*q[0] - 1)/2)
N = 200000; tot = 0; lo = 9; hi = 0; prev = step(0.0001)
for i in range(1, N + 1):
    cur = step(0.0001 + 2*math.pi*i/N); d = (cur - prev + math.pi) % (2*math.pi) - math.pi; tot += d; r = abs(d)*N/(2*math.pi); lo = min(lo, r); hi = max(hi, r); prev = cur
chk = max(abs(a - b) for x in (0.3, 1.7, 4.4) for a, b in zip(kas(step(x)), (lambda p, m: [(-m if v == m else v + 2*m)/(1 + 2*m) for v in p])(kas(x), min(kas(x)))))
print(f"   once round the ring goes {tot/(2*math.pi):.4f} times round; stretch from {lo:.4f} to {hi:.4f}; the ring's chart agrees to {chk:.1e}")
