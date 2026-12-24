"""What in the world could put the next home at the kept place (plans/next-home.md). A home that is drawn to a thing.
Shares of a turn and angles are a writer's bookkeeping. Laws of motion are put in; no data."""
import math, random
from fractions import Fraction as F
import sympy as sp
random.seed(5)

print("1. A home that yields to a push ab/(a^2 + b^2), a and b how the thing stands from it: the leftover slope")
t, c, u0 = sp.symbols('t c u0', positive=True); u = u0*sp.exp(-c*t)
# turn rate of home = c*ab/(a^2+b^2) = c*u/(1+u^2); the leftover's angle falls so: du/dt = -(1+u^2) * c*u/(1+u^2)
print("   u = u0 e^(-ct) solves it exactly:", sp.simplify(sp.diff(u, t) + (1 + u**2)*c*u/(1 + u**2)) == 0)
s = sp.symbols('s', positive=True); k = sp.symbols('k', positive=True)
print("   an even start becomes the Cauchy of width k = e^(-ct):", sp.simplify((1/(1 + (s/k)**2))/k - k/(k**2 + s**2)) == 0)
for bits in (1, 8, 16): print(f"   half of all starts within 2^-{bits} of level after ct = {bits*math.log(2):.3f}")

print("2. Told only the side, home steps by a fixed row of steps, each r times the last (fractions; places on a line from 0 to 1)")
for r in (F(1, 2), F(3, 5), F(3, 4), F(9, 20), F(2, 5)):
    n = 24; worst = F(0); bad = 0
    for _ in range(3000):
        x = F(random.randrange(2**60), 2**60); h = F(1, 2); st = F(1, 2)*(1 - r)   # all later steps together reach the ends
        for _ in range(n): h += st if x >= h else -st; st *= r
        left = abs(x - h); worst = max(worst, left); bad += left > r**n
    print(f"   r = {float(r):.2f}: left over at most {float(worst):.2e} (r^{n} = {float(r**n):.2e}); farther off than r^n in {bad} of 3000")

print("3. With nothing lost it does not stay: a home with a mass, pushed to level")
for g in (0., .2, 2.):
    x, v, dt = 1., 0., 1e-3; far = 0
    for i in range(60000):
        v += (-x - g*v)*dt; x += v*dt
        if i > 55000: far = max(far, abs(x))
    print(f"   loss {g}: after about ten swings still goes out to {far:.4f} of its start")

print("4. A home that stays when the push is gone has a hold: it stops where the push is no more than the hold")
def settle(d, hold, n=4000):       # leftover d, push = d (in units of its slope), overdamped, stick when |push| <= hold
    for _ in range(n):
        if abs(d) <= hold: return d
        d -= (d - math.copysign(hold, d))*.02
    return d
for hold in (.1, .01, .001):
    ds = [settle(random.uniform(-.5, .5), hold) for _ in range(4000)]
    print(f"   hold {hold}: leftovers from {min(ds):+.4f} to {max(ds):+.4f}; {sum(abs(abs(d) - hold) < 1e-9 + hold*1e-3 for d in ds)/4000:.3f} stop at the edge, on the side they came from")

print("5. A row of dents as the hold: depth E, w apart, the push k d. Where it can rest, and the least coarse w")
def band(E, w, k_):                # farthest rest from level
    f = lambda y: k_*y + math.pi*E/w*math.sin(2*math.pi*y/w); N = 200000; top = 3*math.pi*E/(k_*w) + 3*w; far = 0; a = f(0)
    for i in range(1, N + 1):
        y = top*i/N; b = f(y)
        if a < 0 <= b: far = y
        a = b
    return far
for E in (.0001, .001):
    for w in (.01, .02, .05): print(f"   E = {E}, w = {w}: farthest rest {band(E, w, 1.):.4f}; pi E/(k w) = {math.pi*E/w:.4f}")
print("   coarseness max(w, 2 pi E/(k w)) is least at w = root(2 pi E/k). Kept a wait T0 against knocks takes E = kT ln(wait/tau); spread against spread:")
for lg in (3, 10, 20, 40): print(f"   wait 10^{lg} knocks' beats: {.5*math.log2(math.pi*lg*math.log(10)/6):.2f} bits coarser than the knocks' own spread")

print("6. The thing yields too: loosenesses p (home) and q (thing). Where they meet, from home h to thing x")
for p, q in ((1, 0), (9, 1), (1, 1)):
    h, x = 0., 1.
    for _ in range(4000): d = x - h; h += p*d*.001; x -= q*d*.001
    print(f"   p : q = {p} : {q}: level at {h:.4f}; the thing was moved {1 - x:.4f} = q/(p + q) = {q/(p+q):.4f}")
print("7. The push of 1 with a hold f: home stays while a b/(a^2 + b^2) <= f. By even weight, the share of things that leave it still")
for f in (.25, .1, .01):
    lo = (1 - math.sqrt(1 - 4*f*f))/(2*f)          # the slope where the push is f; its exchange 1/lo is the other
    N = 200001; near = far = 0
    for i in range(N):
        th = math.pi*(i + .5)/N; a, b = math.cos(th), math.sin(th)
        if abs(a*b) <= f: near += abs(b) < abs(a); far += abs(b) >= abs(a)
    print(f"   f = {f}: edges at slopes {lo:.4f} and {1/lo:.4f}; {near/N:.4f} near home, {far/N:.4f} near what lies across; {N/near:.2f} such right round, so K about {N/near/2:.2f}; pi/2 x (greatest push, a half, over the hold) = {math.pi/2*.5/f:.2f}")

print("8. The same push and hold, started evenly: where home ends")
for f in (.1, .01):
    n = 4000; edge = near = far = 0
    for i in range(n):
        d = math.pi*((i + .5)/n - .5); d0 = d
        for _ in range(6000):
            p = math.sin(d)*math.cos(d)
            if abs(p) <= f: break
            d -= (p - math.copysign(f, p))*.01 + math.copysign(1e-6, p)
        if d == d0: near += abs(d) < .8; far += abs(d) >= .8
        else: edge += 1
    print(f"   f = {f}: {edge/n:.3f} drawn to an edge of the hold, {near/n:.3f} near home never moved, {far/n:.3f} near across never moved")

print("9. A needle: push sin(angle), the slope of half the angle falls evenly:", end=" ")
v = sp.symbols('v', positive=True)       # v = tan(angle/2); d angle/dt = -c sin(angle) = -2cv/(1 + v^2); dv/dt = (1 + v^2)/2 d angle/dt
print(sp.simplify((1 + v**2)/2*(-2*c*v/(1 + v**2)) + c*v) == 0)

print("10. A plank or a wall with a hold of 0.1 in the share: the weight of its band about a level share m")
for m in (.1, .3, .5, .7, .9):
    a, b = max(0, m - .1), min(1, m + .1); w = lambda q: 2/math.pi*math.atan2(q, 1 - q); print(f"   m = {m}: {w(b) - w(a):.3f}", end=";" if m < .9 else "\n")
