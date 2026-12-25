"""Two swings make a swing (two-swings.html): the page's numbers again, from the known formulas and not by steps.
Heights are told by the widest, 1, and time by a narrow swing's crossing, pi.  Classical throughout; no evidence of anything.
Run: python3 -W ignore -I runs/two-swings/check.py   (about ten seconds)"""
import numpy as np
from math import pi, sin, radians, sqrt
from scipy.special import ellipj, ellipk, ellipkinc

CUBE = (1.8540746773/(pi/2))**2                                  # the cube's pull, set so that its crossing takes as long
T = np.linspace(0, 12*pi, 12*64 + 1)

# each swing as (its height at time t when let go from its top `w`; how long from the top until its height is x)
def even(w): return (lambda t: w*np.cos(t)), (lambda x: np.arccos(x/w))
def real(w, wide):                                               # sin(angle/2) = k sn(K + t): cd is sn a quarter on
    k = sin(w*wide/2); m = k*k
    def h(t): sn, cn, dn, _ = ellipj(t, m); return 2*np.arcsin(k*cn/dn)/wide
    return h, (lambda x: ellipk(m) - ellipkinc(np.arcsin(min(1, sin(x*wide/2)/k)), m))
def cube(w):                                                     # x'' = -c x^3 : x = w cn(w sqrt(c) t, 1/2)
    r = w*sqrt(CUBE)
    return (lambda t: w*ellipj(r*t, .5)[1]), (lambda x: ellipkinc(np.arccos(min(1, x/w)), .5)/r)

def three(pull, wide, b):
    """The sum of the two parts, and the third swing let go as they stood."""
    a = 1 - b
    if pull == "even":
        A = np.cos(T); B = np.sin(T); w = sqrt(a*a + b*b); h, when = even(w)
    elif pull == "real":
        h1, _ = real(1, wide); Q = ellipk(sin(wide/2)**2); A = h1(T); B = h1(T - Q)
        v = b*2*sin(wide/2)/wide                                 # its rate at the start; its top from the energy
        k = sqrt(sin(a*wide/2)**2 + (v*wide/2)**2); w = 2*np.arcsin(k)/wide; h, when = real(w, wide)
    else:
        h1, _ = cube(1); Q = ellipk(.5)/sqrt(CUBE); A = h1(T); B = h1(T - Q)
        v = b*sqrt(CUBE/2); w = (a**4 + 2*v*v/CUBE)**.25; h, when = cube(w)
    return a*A + b*B, h(T - when(a)), w

def off(pull, wide, b):
    s, x, w = three(pull, radians(wide), b)
    d = np.abs(s - x)/np.max(np.abs(x)); return [float(d[64*k:64*k + 65].max()) for k in range(12)]

print("How far the sum has left the third swing at most, as a part of how wide that swing goes, by crossings 1, 2, 4, 8, 12")
print("  the pull            wide    a : b")
for pull, name in (("even", "in proportion"), ("real", "as a real swing's"), ("cube", "as the cube")):
    for wide in ((60,) if pull != "real" else (10, 30, 60, 90)):
        for b in (.25, .5):
            o = off(pull, wide, b); print(f"  {name:18} {wide:3}°   {1-b:.2f} : {b:.2f}   " + "  ".join(f"{o[k-1]:.3f}" for k in (1, 2, 4, 8, 12)))
print()
print("The page's figure: shares kept on, all 17 shares and 12 crossings together (1 is every square full)")
for pull, wide in (("even", 10), ("even", 90), ("real", 10), ("real", 30), ("real", 60), ("real", 90), ("cube", 10), ("cube", 90)):
    print(f"  {pull:5} {wide:3}°  {np.mean([[max(0, 1 - v) for v in off(pull, wide, r/16)] for r in range(17)]):.4f}")
