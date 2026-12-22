"""Does a single vantage have three members of itself?  And what does a pair gain if a third can stand beside it?"""
from fractions import Fraction as Fr
import mpmath as mp, random
mp.mp.dps = 30; random.seed(3)
print("1. A vantage of two members with a rule that is not linear: the lemniscate's, share t = sl(x), x from 0 to L.")
f = lambda t: 1/mp.sqrt(1 - t**4)
L = mp.quad(f, [0, .5, .9, 1])
# the share s = b/a runs 0 to infinity; name it so the exchange x <-> L - x is s <-> 1/s:  cl^2 = (1-sl^2)/(1+sl^2)
# sl by root finding on its integral
def sl(x): return mp.re(mp.findroot(lambda t: mp.quad(f, [0, t]) - x, min(x, mp.mpf('.95')))) if 0 < x < L else (mp.mpf(0) if x <= 0 else mp.mpf(1))
def cl(x): t = sl(x)**2; return mp.sqrt((1 - t)/(1 + t))
S = lambda x: sl(x)/cl(x)
pts = [L*j/8 for j in range(1, 8)]; sh = [S(x) for x in pts]
print("   exchange kept:            worst |s(x)·s(L-x) - 1| =", mp.nstr(max(abs(sh[j]*sh[6-j] - 1) for j in range(7)), 3))
print("   nexus at the median:      s(L/2) =", mp.nstr(sh[3], 12))
print("   K = 8 equal slots, edges: ", [mp.nstr(s, 5) for s in sh], " (the last step lands on the first: the ring closes)")
print("   the Cauchy's edges:       ", [mp.nstr(mp.tan(mp.pi*j/16), 5) for j in range(1, 8)])
def cr(p): a, b, c, d = p; return (a - c)*(b - d)/((a - d)*(b - c))
print("   not linear: a step of the ring carries four shares' cross-ratio from", *[mp.nstr(cr([S(L*(j + k)/16) for j in (1, 2, 3, 5)]), 8) for k in range(0, 9, 2)])
print("   the same for the Cauchy:                                            ", *[mp.nstr(cr([mp.tan(mp.pi*(j + k)/32) for j in (1, 2, 3, 5)]), 8) for k in range(0, 9, 2)])

print("2. With a third member: shares added and multiplied by reads crossing, nothing added by hand.")
def x(p, q): return (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])     # the read through two places / where two reads cross
A, B, C, N = (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)
AB, AC, BC = x(A, B), x(A, C), x(B, C)
ok = lambda p: all(v >= 0 for v in p) or all(v <= 0 for v in p)
inside = [0, 0]
def meet(l, m):
    p = x(l, m); inside[0] += 1; inside[1] += ok(p); return p
def place(s): return (s.denominator, s.numerator, 0)
AC1 = meet(x(B, N), AC); H = x(B, AC1)              # the nexus of a and c; the read from b to it
def add(p, q):                                       # places on the edge a-b
    u = meet(x(C, p), H); far = meet(x(A, u), BC); v = meet(x(q, far), H); return meet(x(C, v), AB)
def mul(p, q):                                       # b/a = s and c/b = t give c/a = st; the nexus lines carry a share from edge to edge
    r = meet(x(C, q), x(A, N)); r = meet(x(B, r), AC)           # share t on the edge a-c
    BA = meet(x(C, N), AB)                                      # nexus of a and b
    m = meet(x(C, BA), x(B, r))                                 # (1, 1, t)
    e = meet(x(A, m), BC)                                       # share c/b = t
    w = meet(x(A, e), x(C, p)); w = meet(x(B, w), AC)           # (1, s, st) and then c/a = st
    z = meet(x(B, w), x(A, N)); return meet(x(C, z), AB)
val = lambda p: Fr(p[1], p[0]); bad = 0; n = 0
for _ in range(500):
    s, t = (Fr(random.randint(1, 40), random.randint(1, 40)) for _ in 'ab'); n += 1
    bad += val(add(place(s), place(t))) != s + t or val(mul(place(s), place(t))) != s*t
print(f"   {n} pairs of fractions: wrong {bad}; crossings that fell outside the relation space {inside[0]-inside[1]} of {inside[0]}")
row = []
U = meet(x(C, N), AB); p = U
for _ in range(5): row.append(str(val(p))); p = add(p, U)
print("   the nexus's share added to itself, over and over:", ", ".join(row))

print("3. A pair among more members, others free: the turn about c moves b/a the same way at every share of c.")
w = 0
for _ in range(300):
    a, b, c, p, q = (Fr(random.randint(1, 30)) for _ in range(5))
    a2, b2 = p*a - q*b, q*a + p*b
    if a2 <= 0: continue
    s, t = b/a, q/p; w += (b2/a2 != (s + t)/(1 - s*t)); 
print("   shares that did not compose as (s + t)/(1 - st), c left as it was:", w)
