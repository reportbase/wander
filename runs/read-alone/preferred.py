"""One place preferred: the rule any-centre.html takes to break "No place is preferred" (plans/claim-demos.md, section 13).  Mathematics alone; no
evidence about the world.  p is a place's share of the way once round, home at 0, all b at 1/2, the nexus at 1/4; s = b/a = tan(pi p).  The even weight
is dp.  The rule gives the places near the nexus more: 1 + cos 2 pi(p - 1/4) of it, which is the read's own density squared, told from the nexus.
Run: python3 -I runs/read-alone/preferred.py [the page's numbers, as JSON]"""
from math import sin, cos, pi, tan
import json, sys
import sympy as sp

s, f, d, p, c = sp.symbols('s f d p c', real=True)
print("1. The weight, per unit of s, twice (1 + s)^2 / (1 + s^2)^2 over 2 pi")
lean = (1 + s)**2/(1 + s**2)                                       # 1 + cos 2 pi(p - 1/4) in s
th = sp.symbols('th', real=True)
print("   it is 1 + cos 2 pi(p - 1/4):", sp.simplify(sp.expand_trig(lean.subs(s, sp.tan(th)) - (1 + sp.cos(2*(th - sp.pi/4))))) == 0)
t = (s - 1)/(1 + s)                                                # the share seen from the nexus
print("   which is twice the read's own density told from the nexus, 2/(1 + t^2):", sp.simplify(lean - 2/(1 + t**2)) == 0)
w = lean/(1 + s**2)
print("   the names swapped, s to 1/s, leave it as it is:", sp.simplify(w.subs(s, 1/s)/s**2 - w) == 0, "; so its median from home to all b is still the nexus:",
      sp.integrate(w, (s, 0, 1)) == sp.integrate(w, (s, 1, sp.oo)))

print("2. Which recombinations of a and b leave a weight as it is.  (a, b) goes to (x a + y b, z a + v b)")
a, b, x, y, z, v = sp.symbols('a b x y z v', real=True)
def kept(form):
    """form is N/D, the weight's own, with a db - b da beside it.  The recombinations with x v - y z = e, 1 or -1, that leave it as it is."""
    out = []
    for e in (1, -1):
        N, D = sp.fraction(sp.together(form)); go = {a: x*a + y*b, b: z*a + v*b}
        eq = sp.Poly(sp.expand(N.subs(go, simultaneous=True)*D - N*D.subs(go, simultaneous=True)), a, b).coeffs()
        out.append(sp.groebner([q for q in eq if q != 0] + [x*v - y*z - e], x, y, z, v, order='lex'))
    return out
for name, form in (("the even weight, 1/(a^2 + b^2)", 1/(a**2 + b**2)), ("two buckets, 1/(a + b)^2", 1/(a + b)**2)):
    g = kept(form)[0]
    print("   %-52s a whole line of them, one for every step" % (name + ":"), "" if not g.is_zero_dimensional else "(NOT SO)")
g1, g2 = kept((a + b)**2/(a**2 + b**2)**2)
print("   %-52s" % "one place preferred, (a + b)^2/(a^2 + b^2)^2:", "only these" if g1.is_zero_dimensional and g2.is_zero_dimensional else "(NOT SO)")
for name, g in (("as they stand", g1), ("turned over", g2)):
    print("      %-14s" % name, [tuple(q) for q in sp.solve(list(g.exprs), [x, y, z, v], dict=False) if all(r.is_real for r in q)])
print("   that is, nothing done, and a and b swapped, each with both signs turned or not, which is the same place.  Neither takes the nexus to another place.")

print("3. The density seen from a centre, d of the way round from the nexus: 2 cos^2(pi(f - d)) cos^2(pi f), f from the centre")
print("   it is (cos pi(2f - d) + cos pi d)^2/2:", sp.simplify(sp.expand_trig(sp.expand(2*sp.cos(f - d)**2*sp.cos(f)**2 - (sp.cos(2*f - d) + sp.cos(d))**2/2))) == 0)
print("   so its peak is at f = d/2, half way between the centre and the nexus, and as high as 2 cos^4(pi d/2):", [round(2*cos(pi*q/2)**4, 4) for q in (0, .125, .25, .375, .5)], "at d = 0, 1/8, 1/4, 3/8, 1/2")
print("   at d = 1/2, the nexus across, it has two peaks alike, f = 1/4 and -1/4; the relation's own is 1 at the centre from every one")

M = lambda q: q + sin(2*pi*(q - .25))/(2*pi)                       # the weight up to a place
def back(m):
    lo, hi = m - 1, m + 1
    for _ in range(80):
        mid = (lo + hi)/2
        if M(mid) < m: lo = mid
        else: hi = mid
    return (lo + hi)/2
wr = lambda q: q - round(q)
def edges(c, K): return sorted(wr(back(M(c) + (j - .5)/K) - c) for j in range(1, K + 1))
print("4. K slots of equal weight, the centre in the middle of one.  How much of the ring the centre's own slot takes, times K (1 for the relation):")
for K in (2, 8, 16): print("   K = %2d:" % K, "  ".join("%.3f from %s" % (K*(back(M(q) + .5/K) - back(M(q) - .5/K)), n) for q, n in ((.25, "the nexus"), (0, "home"), (.75, "the nexus mirrored"))))
print("5. Half the weight on from the centre, against what lies across, half the ring on; the gap, in parts of the ring:",
      "  ".join("%+.3f from %s" % (wr(back(M(q) + .5) - q - .5), n) for q, n in ((.25, "the nexus"), (0, "home"), (.5, "all b"), (.75, "the nexus mirrored"))))
if len(sys.argv) > 1:
    page = json.load(open(sys.argv[1]))
    print("6. The page's slots at %d settings against these, farthest apart: %.1e" % (len(page), max(abs(wr(q - r)) for e in page for q, r in zip(sorted(e['edges']), edges(e['c'], e['K'])))))
