"""The resolver converter beside the driven thumb (22 Dec 2026, plans/resolver-and-thumb.md). Exact where it can be:
whole numbers and fractions, slots by the handover's signs with no angle; floats only in part 6."""
from fractions import Fraction as F
import random, math
random.seed(22)
sg = lambda x: (x > 0) - (x < 0)
draw = lambda: F(random.randint(1, 400), random.randint(1, 40))

def slot(a, b, n):
    """Which of 2**n equal slots of one facing the pair (a, b) is in, by signs alone; a tie goes up."""
    k = 0
    for _ in range(n):
        if b >= a: k, a, b = 2*k + 1, 2*a*b, b*b - a*a
        else:      k, a, b = 2*k,     a*a - b*b, 2*a*b
    return k

N = 20000
print("1. One level condition. Held pair (p, q); what is left over is b p - a q.")
same = 0
for _ in range(N):
    a, b, t = draw(), draw(), draw()             # t = q/p, the place held
    res = b*1 - a*t                              # converter: held (1, t) up to its length
    c = t/(1 + t); plank = b*(1 - c) - a*c       # plank: pivot c from a's end, held (1 - c, c)
    w = 1/(1 + t); tube = b/(1 - w) - a/w        # tube: wall w from a's end, held (w, 1 - w)
    same += sg(res) == sg(plank) == sg(tube) and plank == res/(1 + t)
print(f"   the same sign at every place held, and plank = converter/(p + q): {same} of {N}")
ok = 0
for _ in range(N):
    a, b = draw(), draw(); t = b/a; c = b/(a + b); w = a/(a + b)
    ok += b - a*t == 0 and b*(1 - c) - a*c == 0 and b/(1 - w) - a/w == 0 and c/(1 - c) == t and (1 - w)/w == t
print(f"   all three level at the one share b/a: {ok} of {N}")

print("2. The converter answers with a slot; the driven thumb always stands half way.")
for a, b in ((8, 2), (2, 8), (5, 5), (100, 1)):
    m = F(b, a)
    print(f"   a={a:3} b={b:3}: converter slot {slot(F(a), F(b), 4):2} of 16;"
          f" in its own thumb (m a, b) slot {slot(m*a, F(b), 4)} (the edge at half way, tie up)")

print("3. A change of unit carries one ring to the other.")
ok = 0
for _ in range(4000):
    m, s = draw(), draw()
    ok += slot(m, s, 5) == slot(F(1), s/m, 5)
print(f"   slot of s on the ring counted in m = slot of s/m on the fixed ring: {ok} of 4000")

print("4. Count b in another unit (b becomes g b).")
moved = kept = 0
for _ in range(4000):
    a, b, s, g = draw(), draw(), draw(), F(random.choice((2, 3, 5, 10)))
    moved += slot(a, b, 5) != slot(a, g*b, 5)
    kept += slot(b/a, s, 5) == slot(g*b/a, g*s, 5)
print(f"   converter's answer changes: {moved} of 4000; what falls in the thumb's slots stays: {kept} of 4000")

print("5. The converter's answer is one thumb read on another's ring.")
ok = un = 0
for _ in range(4000):
    a, b, a0, b0, g = draw(), draw(), draw(), draw(), draw()
    x = slot(b0/a0, b/a, 5)
    ok += x == slot(g*b0/a0, g*b/a, 5)
    un += slot(b0/b0, b/a, 5) == slot(a, b, 5)
print(f"   reference thumb of a level pair gives the converter's slot: {un} of 4000")
print(f"   with a reference sent through the same two channels the unit drops out: {ok} of 4000")

print("6. A gain g left in one channel (floats): worst error, found and by (g - 1)/(2 sqrt g).")
for g in (1.01, 1.1, 2.0):
    worst = max((math.atan(g*t) - math.atan(t), t) for t in (math.tan(i*math.pi/200000) for i in range(1, 100000)))
    print(f"   g={g}: {worst[0]:.6f} at b/a={worst[1]:.4f}; {math.atan((g-1)/(2*math.sqrt(g))):.6f} at {1/math.sqrt(g):.4f}")

print("7. The ring. One turn of the converter is four facings; past all b it goes on to a = -b, not home.")
import cmath
K = 16
st = [(round(math.cos((j+.5)*2*math.pi/K), 3), round(math.sin((j+.5)*2*math.pi/K), 3)) for j in range(K)]
print("   steps with a, b both 0 or more:", sum(x >= 0 and y >= 0 for x, y in st), "of", K,
      "; the step after the last of them has a =", st[K//4][0])
