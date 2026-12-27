"""Sums for the cold read of Reads and Writes §10 and §11 (plans/section-10-11-cold.md)."""
from fractions import Fraction as F
import numpy as np

def comp(g1, g2):
    # R(g2)R(g1) in half-slope (Rodrigues) vectors, as §10 gives it
    g1, g2 = np.array(g1, float), np.array(g2, float)
    return (g1 + g2 + np.cross(g2, g1)) / (1 - g1 @ g2)

def angle(g):
    return 2 * np.degrees(np.arctan(np.linalg.norm(g)))

print("1. Three loops, two turns of 10 and 10 degrees, square axes")
a = b = np.radians(10); phi = np.pi / 2
c = 1 - 2 * np.sin(a/2)**2 * np.sin(b/2)**2 * np.sin(phi)**2
print("   formula Θ = %.4f deg, αβ sinφ = %.4f deg" % (np.degrees(2*np.arccos(c)), np.degrees(a*b*np.sin(phi))))
u = np.tan(a/2) * np.array([1, 0, 0]); v = np.tan(b/2) * np.array([0, 1, 0])
g = comp(comp(comp(u, v), -u), -v)
print("   loop u, v, -u, -v composed: Θ = %.4f deg" % angle(g))

print("2. Turn and stretch, α = 0.3, c = 2")
al, cc = 0.3, 2.0
z = np.arccosh(1 + 2*np.sin(al)**2 * np.sinh(0.5*np.log(cc))**2)
print("   ζ = %.4f, |α ln c| = %.4f" % (z, abs(al*np.log(cc))))

print("3. Small loop at ε: returned turn against 2ε²(g₂ × g₁)")
for eps in (1e-2, 1e-3):
    u = eps*np.array([1., 0, 0]); v = eps*np.array([0, 1., 0])
    g = comp(comp(comp(u, v), -u), -v)
    print("   ε=%g loop g = %s; 2(g₂×g₁) with g = εu, εv: %s; 2ε²(v×u): same" % (eps, g, 2*np.cross(v, u)))

print("4. Two quarter turns, the two orders")
print("  ", comp([1,0,0],[0,1,0]), comp([0,1,0],[1,0,0]))

print("5. Lambert equal-area chart, scale factors at angular distance c from its centre")
for deg in (30, 60, 90):
    cr = np.radians(deg)
    k_rad, k_tan = np.cos(cr/2), 1/np.cos(cr/2)
    print("   c=%d: radial %.4f, across %.4f, ratio %.4f" % (deg, k_rad, k_tan, k_tan/k_rad))

print("6. Doubling map from 3/7")
s = F(3, 7)
for n in range(1, 13):
    s = 2*s/(1 - s*s)
    if n >= 11:
        print("   step %d: denominator %d binary digits" % (n, abs(s.denominator).bit_length()))

print("7. Niven: tan at rational angles is rational only at 0, 1 and the horizon; chord share s/(1+s) then 0, 1/2, 1;")
print("   the Cauchy's share 1/(1+s^2) at 30 and 60 degrees:", 1/(1+np.tan(np.pi/6)**2), 1/(1+np.tan(np.pi/3)**2))

print("8. Euler: 1000 reads of π/1000")
n = 1000; th = np.pi
z = (1 + 1j*th/n)**n
print("   lands at %.5f %+.2e i, length %.5f" % (z.real, z.imag, abs(z)))

print("9. Machin by ⊕")
op = lambda s, t: (s + t)/(1 - s*t)
m = op(op(F(1,5), F(1,5)), op(F(1,5), F(1,5)))
print("  ", m, op(m, F(-1, 239)))

print("10. Screen of half-width slope 1.2 on 16:9")
A, B = 1.2, 1.2*9/16
om = 4*np.arctan(A*B/np.sqrt(1 + A*A + B*B))
print("   %.4f sr, %.4f of 2π" % (om, om/(2*np.pi)))
