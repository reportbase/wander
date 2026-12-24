"""Could a ridge between hollows keep one place of the K, act after act (plans/ridge.md)? Laws of motion put in; no data.
Angles are a writer's bookkeeping."""
import math, random
from fractions import Fraction as F
import numpy as np
rng = np.random.default_rng(3); random.seed(3)
Phi = lambda z: .5*(1 + math.erf(z/math.sqrt(2)))

print("1. A hilltop with M hollows evenly round it, a ball let go on top, pushed ever so little toward the thing (no knocks)")
# land: -r^2/2 + r^4/4 - .1 g(r) cos(M(th - pi/M)), g = r^M/(1 + r^M); hollows at slot middles, ridges at th = 2 pi j/M
def settle(M, tt, lean, off=0., dt=.04, n=3000):
    o = rng.uniform(0, 2*math.pi, len(tt)); x = off*np.cos(o); y = off*np.sin(o); lx, ly = lean*np.cos(tt), lean*np.sin(tt)
    for _ in range(n):
        r2 = x*x + y*y; r = np.sqrt(r2) + 1e-300; th = np.arctan2(y, x); q = r**M; g = q/(1 + q); gp = M*q/r/(1 + q)**2
        fr = r - r*r2 + .1*gp*np.cos(M*th - math.pi); ft = -.1*g/r*M*np.sin(M*th - math.pi)
        x, y = x + dt*(fr*x/r - ft*y/r + lx), y + dt*(fr*y/r + ft*x/r + ly)
    return np.arctan2(y, x) % (2*math.pi), np.hypot(x, y)
for M in (2, 3, 4, 8):
    tt = rng.uniform(0, 2*math.pi, 2000); th, r = settle(M, tt, 1e-4)
    w = 2*math.pi/M; print(f"   M = {M}: ends in the hollow of the slot the thing stands in: {np.mean(np.floor(tt/w) == np.floor(th/w)):.4f} of 2000 (lean 1/10,000)")

for M in (2, 4, 8):
    tt = rng.uniform(0, 2*math.pi, 2000); w = 2*math.pi/M; got = []
    for off in (1e-5, 1e-4, 1e-3): th, _ = settle(M, tt, 1e-4, off); got.append(f"{np.mean(np.floor(tt/w) == np.floor(th/w)):.2f}")
    print(f"   M = {M}, set off the top by a tenth of the lean, the lean, ten of it: right in {', '.join(got)}")
print("2. How long: a hill that steepens at pace 1, till it is one unit off")
for l in (1e-2, 1e-4, 1e-8): print(f"   lean {l:g}: {math.log(1 + 1/l):.2f}")

print("3. Does it stay when the thing is gone? A ball with a mass, hollows at -1 and 1, lean .05 taken away at a time picked at random")
def mass(loss, n=2000):
    x = np.zeros(n); v = np.zeros(n); off = rng.uniform(10, 40, n); dt = .01
    crossed = np.zeros(n, bool)
    for i in range(12000):
        t = i*dt; v += dt*(x - x**3 + np.where(t < off, .05, 0) - loss*v); x += dt*v
        if t > 10: crossed |= x < -.05
    return crossed.mean()
for g in (0., .01, .03, .3): print(f"   loss {g}: seen on the other side afterwards in {mass(g):.3f}")

print("4. Knocks: the share that fall the way of the thing is Phi(lean/spread), spread = root(D x the hill's pace)")
def dw(z, D=1e-4, n=20000):
    l = z*math.sqrt(D); x = np.zeros(n); dt = .01
    for _ in range(1500): x += dt*(x - x**3 + l) + math.sqrt(2*D*dt)*rng.standard_normal(n)
    return (x > 0).mean()
for z in (.1, .3, 1., 2., 3.): print(f"   lean {z} spreads: {dw(z):.3f} run, {Phi(z):.3f} worked out")
H = lambda p: 0 if p in (0, 1) else -p*math.log2(p) - (1 - p)*math.log2(1 - p)
for z in (10, 3, 1, .3, .1):
    print(f"   two hollows, thing anywhere round, greatest lean {z}: one bit kept, of the thing {1 - np.mean([H(Phi(z*math.cos(t))) for t in np.linspace(0, 2*math.pi, 4001)[:-1]]):.4f} of it")
for M in (4, 8, 16, 32):
    lo, hi = .1, 1000.; tt = rng.uniform(0, 2*math.pi, 40000); g = rng.standard_normal((2, 40000)); w = 2*math.pi/M
    for _ in range(40):
        z = math.sqrt(lo*hi); ok = np.mean(np.floor(((np.arctan2(z*np.sin(tt) + g[1], z*np.cos(tt) + g[0])) % (2*math.pi))/w) == np.floor(tt/w)); lo, hi = (z, hi) if ok < .9 else (lo, z)
    print(f"   {M} hollows: nine in ten in the thing's own takes a lean of {z:.1f} spreads")

print("5. Flat first, then a ridge: lean over spread after a wait T on the flat = lean root(T/2D): each halving of the lean takes four times the wait")

print("6. A stream that forks evenly, nothing mixing: q the flow between the stick and the left bank, of a whole Q")
bad = 0
for _ in range(2000):
    x = F(random.randrange(1, 2**40), 2**40); q, Q = x, F(1); left = F(0); tree = []
    y = x
    for _ in range(20):
        Q /= 2; bit = q >= Q
        if bit: q -= Q
        tree.append(int(bit)); y = 2*y % 1
        bad += q/Q != y
    bad += sum(F(b, 2**(i + 1)) for i, b in enumerate(tree)) != F(math.floor(x*2**20), 2**20)
print(f"   share of the branch's flow = 2 x (share of the whole) less a whole, and the branches taken are the digits: wrong in {bad} of 42000")
for p in (F(1, 2), F(1, 3), F(1, 10)):
    tot = 0; N = 4000
    ends = {}
    for i in range(N):
        x = F(2*i + 1, 2*N); w = ''
        for _ in range(6):
            if x < p: x, w = x/p, w + '0'
            else: x, w = (x - p)/(1 - p), w + '1'
        ends[w] = ends.get(w, 0) + 1
    print(f"   forks of {p}: bits a fork, counted {-sum(c/N*math.log2(c/N) for c in ends.values())/6:.4f}, worked out {H(float(p)):.4f}")
print("   its edges against the read's own, even in the turn (as b/a): four places")
print("   the stream's:", [str(F(j, 4)/(1 - F(j, 4))) for j in (1, 2, 3)], " the read's:", [round(math.tan(j*math.pi/8), 4) for j in (1, 2, 3)])
print("   mixing: a knock of e of the branch's width before each fork; how much the branches taken tell of the stick's first place")
for e in (.1, .01, .001):
    n = 60000; x0 = rng.uniform(0, 1, n); x = x0.copy(); s = []
    for i in range(14):
        x = np.abs(x + e*rng.standard_normal(n)); x = np.where(x >= 1, 2 - x, x); x = np.clip(x, 0, 1 - 1e-15)
        b = x >= .5; x = 2*x - b; s.append(b == ((x0*2**(i + 1)).astype(np.int64) % 2 == 1)); word = b*.5**(i + 1) + (word if i else 0)
    d = word - x0; sd = d[(x0 > .1) & (x0 < .9)].std(); ok = [v.mean() for v in s]
    print(f"   e = {e}: digit right at forks 1..14: {' '.join(f'{p:.2f}' for p in ok)}; the branches as one number miss the stick's place by {sd:.2e} (worked out {e*math.sqrt(4/3):.2e}), so together tell {-math.log2(sd*math.sqrt(2*math.pi*math.e)):.1f} bits; every fork still halves them: {b.mean():.3f}")

print("   In ratios r = b/a the even fork gives (r - 1)/2 or 2r/(1 - r); the handover gives (r - 1/r)/2 or 2r/(1 - r^2), the half past the nexus and the half by home")
print("8. Ridge under ridge: the lean goes as what is left over, so on flat ground first the wait goes up fourfold an act; n acts take", [sum(4**k for k in range(n)) for n in (1, 2, 4, 8)], "of the first wait")

print("7. A magnet's grain cooling in the earth's field, a rough size only: cube 50 nm, 1.5e5 A/m at the blocking heat of 800 K, 50 microtesla")
z = 1.5e5*(50e-9)**3*50e-6/(1.380649e-23*800); print(f"   lean over warmth {z:.3f}: {100*(1 + math.tanh(z))/2:.0f} in 100 fall the field's way, axis along the field; {100*(1 + np.mean([math.tanh(z*c) for c in (np.arange(1000) + .5)/1000]))/2:.0f} with axes every way")
