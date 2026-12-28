"""Checks for the cold reading of section 8 of papers/reads-and-writes-physics.md (plans/physics-cold-10.md).
Run: python3 -I runs/physics-cold/tenth.py   (numpy and sympy; a few seconds; draws are seeded)"""
import numpy as np, sympy as sp
rng = np.random.default_rng(2026)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1]).astype(complex)
def ket(t, p=0): return np.array([np.cos(t/2), np.exp(1j*p)*np.sin(t/2)])        # Bloch polar t, azimuth p
def head(n, s): print(f"\n[{n}] {s}")

head(1, "a turn by 360 degrees: of the ray's own angle theta, and of the Bloch point")
ray = lambda th: np.array([np.cos(th), np.sin(th)])
print("  theta + 2pi gives", np.round(ray(.4+2*np.pi)/ray(.4), 12), "; Bloch angle + 2pi gives", np.round(ket(.8+2*np.pi).real/ket(.8).real, 12))

head(2, "the weak value: the formula, and its law under an even turn, unweighted and weighted by the chance of success")
ti, d = .5, .7
w = (ray(ti+d)@Z.real@ray(ti))/(ray(ti+d)@ray(ti)); print("  formula off by", w-(np.cos(2*ti)-np.sin(2*ti)*np.tan(d)))
c, V = np.cos(2*ti), np.sin(2*ti); dl = rng.uniform(-np.pi/2, np.pi/2, 2_000_000); W = c-V*np.tan(dl)
keep = rng.random(dl.size) < np.cos(dl)**2; q = lambda a: np.round((np.quantile(a, [.25, .5, .75])-c)/V, 3)
print("  quartiles about <sz> in V: settings evenly", q(W), "; over the runs that succeed", q(W[keep]))
x = sp.symbols('x', real=True); f = 2/sp.pi/(1+x**2)**2
print("  over the successes: total", sp.integrate(f, (x, -sp.oo, sp.oo)), " variance in V^2", sp.integrate(x*x*f, (x, -sp.oo, sp.oo)), "(the Cauchy has none)")

head(3, "two copies twirled together: over every turn, and over the phase alone")
def twirl(r, us): return sum(np.kron(u, u)@r@np.kron(u, u).conj().T for u in us)/len(us)
ph = [np.diag([1, np.exp(1j*a)]) for a in np.arange(12)*2*np.pi/12]
# the 24-element Clifford group is a unitary 2-design
H = (X+Z)/np.sqrt(2); S = np.diag([1, 1j]); G = [np.eye(2, dtype=complex)]
key = lambda u: tuple(np.round((u*np.exp(-1j*np.angle(u.flat[np.argmax(abs(u.ravel()) > 1e-9)]))).ravel(), 6)+0)
seen = {key(G[0])}; i = 0
while i < len(G):
    for g in (H, S):
        n = g@G[i]; k = key(n)
        if k not in seen: seen.add(k); G.append(n)
    i += 1
def pair(a, b): v = np.kron(a, b); return np.outer(v, v.conj())
g = 1.1; A = pair(ket(.2), ket(.2+g)); B = pair(ket(1.3), ket(1.3+g))       # one overlap, two places
print(f"  {len(G)} Cliffords; same overlap, two places: differ after every turn {np.abs(twirl(A,G)-twirl(B,G)).max():.1e}, after the phase alone {np.abs(twirl(A,ph)-twirl(B,ph)).max():.3f}")

head(4, "the read's share at the fitted v 'gives 2.729': S and v come from the same four numbers")
E = np.array([.614, .708, .696, .709]); print("  S =", E.sum(), "; 2 sqrt2 times the plain mean of the four v's =", 2*np.sqrt(2)*(E*np.sqrt(2)).mean())

head(5, "a loop's phase, spin 1/2 and spin 1 (a photon's helicity), over the solid angle")
J1 = [np.array(m, complex) for m in ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], [[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]], [[np.sqrt(2), 0, 0], [0, 0, 0], [0, 0, -np.sqrt(2)]])]; J1 = [m/np.sqrt(2) for m in J1]
for name, J in (("1/2", [X/2, Y/2, Z/2]), ("1", J1)):
    th, N = 1.0, 4000; vs = []
    for p in np.linspace(0, 2*np.pi, N, endpoint=False):
        vs.append(np.linalg.eigh(np.sin(th)*np.cos(p)*J[0]+np.sin(th)*np.sin(p)*J[1]+np.cos(th)*J[2])[1][:, -1])
    P = 1
    for a, b in zip(vs, vs[1:]+vs[:1]): P *= np.vdot(a, b)/abs(np.vdot(a, b))
    om = 2*np.pi*(1-np.cos(th)); print(f"  spin {name}: phase {abs(np.angle(P)):.4f}, solid angle {om:.4f}, phase/solid angle {min(abs(np.angle(P)), 2*np.pi-abs(np.angle(P)))/om:.4f} or {(2*np.pi-abs(np.angle(P)))/om:.4f}")

head(6, "entanglement 2hv and the Bell maximum along the Schmidt slope: one order, two maps")
for s in (0, .1, .25, .5, 1): C = 2*s/(1+s*s); print(f"  s {s}: 2hv {C:.3f}, S_max {2*np.sqrt(1+C*C):.3f}, (S_max-2)/(2 sqrt2-2) {(np.sqrt(1+C*C)-1)/(np.sqrt(2)-1):.3f}")

head(7, "a mixture's fringe where the loop encloses a quarter of the sphere")
for r in (1, .5, .13, 0): z = (1+r)/2*np.exp(-.5j*np.pi)+(1-r)/2*np.exp(.5j*np.pi); print(f"  r {r}: size {abs(z):.3f}, phase {np.degrees(np.angle(z)) if abs(z)>1e-12 else 'none'}")

head(8, "Gleason's theorem and a qubit: a weight on directions that adds to 1 over every pair of ends and is not Born's")
u = rng.normal(size=(5, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; fz = lambda n: (1+n[:, 2]**3)/2
print("  f(u) + f(-u) =", np.round(fz(u)+fz(-u), 12), "; f - Born, largest", np.abs(fz(u)-(1+u[:, 2])/2).max().round(3))

head(9, "log-odds: the sweep's weight on p, Jeffreys's, and the Bloch sphere's area")
L = sp.symbols('L', real=True); p = 1/(1+sp.exp(-L)); dp = sp.diff(p, L)
print("  ", [float((e).subs(L, 1.3)) for e in (dp/(p**2+(1-p)**2)*2/sp.pi*sp.Rational(1, 1)-1/(sp.pi*sp.cosh(L))*sp.Rational(1, 1), dp/(sp.pi*sp.sqrt(p*(1-p)))-1/(2*sp.pi*sp.cosh(L/2)))], "both 0 if the two forms stand (each totals 1 over p)")

head(10, "the gold foil in contrast: amplitude 0.447 of the empty at a = 0.226")
a = .226; print(f"  C/C0 = {2*.447/(1+a):.3f} against 2hv = {2*np.sqrt(a)/(1+a):.3f}; P = {(1-a)/(1+a):.3f}; V^2+P^2 = {(2*.447/(1+a))**2+((1-a)/(1+a))**2:.3f}; the chopper's, a = 0.242: {(2*.243/1.242)**2+((1-.242)/1.242)**2:.3f}")

head(11, "single photons: the bound from the counts")
for m, n in ((9026, 10465), (11993, 11891)): print("  ", 2*np.sqrt(m*n)/(m+n))

head(12, "CHSH at 0, 1 | 2/5, -2/5 and at sqrt2 - 1")
e = lambda m, n: sp.nsimplify(2*(1+m*n)**2/((1+m**2)*(1+n**2))-1)
for b in (sp.Rational(2, 5), sp.sqrt(2)-1): print("  ", sp.simplify(e(0, b)+e(0, -b)+e(1, b)-e(1, -b)))

head(13, "which law on p: the even turn of the amplitudes, and of the parts themselves")
from math import asin, sqrt, atan, pi
n = 400_000; a = np.sort(np.cos(rng.uniform(0, np.pi/2, n))**2); th = rng.uniform(0, np.pi/2, n); b = np.sort(np.cos(th)/(np.cos(th)+np.sin(th)))
F = (np.arange(n)+.5)/n; J = 2/np.pi*np.arcsin(np.sqrt(a)); W2 = lambda x: .5+np.arctan((2*x-1))*2/np.pi
print(f"  amplitudes even in their angle: KS to Jeffreys's {np.abs(F-J).max():.4f}; parts even in theirs: KS to dp/(p^2+(1-p)^2) {np.abs(F-W2(b)).max():.4f}, to Jeffreys's {np.abs(F-2/np.pi*np.arcsin(np.sqrt(b))).max():.3f}")
print("  half the angle or the whole, an even turn is one law; the parts' slope (1-p)/p is the square of the amplitudes' slope")

head(14, "a state written over the measurement's two ends, or over its own")
nn, uu = .7, 1.9                                                               # Bloch polar angles in one plane
s = ket(nn); up, dn = ket(uu), ket(uu+np.pi); print("  over u:", abs(np.vdot(dn, s)/np.vdot(up, s)).round(6), "= tan(half the angle between)", np.tan((uu-nn)/2).round(6), "; over n itself:", abs(np.vdot(ket(nn+np.pi), s)/np.vdot(ket(nn), s)).round(12))

head(15, "random orientations: the mean polarization against sqrt(8/(3 pi N))")
for N in (1, 2, 5, 100):
    v = rng.normal(size=(40000, N, 3)); v /= np.linalg.norm(v, axis=2)[:, :, None]; m = np.linalg.norm(v.mean(1), axis=1); print(f"  N {N}: mean {m.mean():.4f}, spread {m.std():.4f}, formula {np.sqrt(8/(3*np.pi*N)):.4f}")

head(16, "a state moving by itself does not keep the phase held")
h = (X+Z)/np.sqrt(2)
for t in (.2, .6, 1.0, 1.4): z = (np.cos(t)*I2-1j*np.sin(t)*h)@np.array([1, 0]); r = z[1]/z[0]; print(f"  t {t}: |slope| {abs(r):.3f}, phase {np.degrees(np.angle(r)):.1f}")

head(17, "source 1315-46's slip across the band's gap, by the two values its rotation measure can have")
C = 299792458.; gap = (C/1.914893e9)**2-(C/5.375487e9)**2; turned = -.4501550745          # the last kept channels, and the unwrapped angle's turn between them in half turns (runs/frd/frd.py's steps on Anderson et al.'s table 6)
for rm in (-710.62, -648.69): print(f"  gap {gap:.4f} m^2; at {rm} the angle turns {rm*gap/np.pi:.2f} half turns, unwrapped {turned:.2f}: short by {abs(rm*gap/np.pi-turned):.2f}")
