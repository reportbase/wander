# GSH run 3 (plans/gsh-plan.md): a body of 27 point masses and a closed octahedron; joins in mpmath, no pi in the joins.
# Run from the repository's root: python3 runs/gsh/gsh3.py
import mpmath as mp, itertools
from fractions import Fraction as Fr
mp.mp.dps = 60
TOL = mp.mpf(10) ** -40
ax = {'+x': (Fr(3,2),0,0), '-x': (Fr(-5,2),0,0), '+y': (0,Fr(7,2),0), '-y': (0,Fr(-9,2),0), '+z': (0,0,Fr(11,2)), '-z': (0,0,Fr(-13,2))}
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))
faces = []
for sx, sy, sz in itertools.product('+-', repeat=3):
    a, b, c = ax[sx+'x'], ax[sy+'y'], ax[sz+'z']
    sg = (1 if sx=='+' else -1, 1 if sy=='+' else -1, 1 if sz=='+' else -1)
    if dot(cross(sub(b,a), sub(c,a)), sg) < 0: b, c = c, b
    faces.append((a, b, c))
def inside(p):  # strictly inside: on the inner side of every face plane (exact rationals); 0 = on a face
    s = []
    for a, b, c in faces:
        n = cross(sub(b,a), sub(c,a)); s.append(dot(n, sub(p, a)))
    if all(v < 0 for v in s): return 1
    if all(v <= 0 for v in s): return 0
    return -1
def w(p, A, B, C):
    a, b, c = [mp.matrix([mp.mpf(Fr(v).numerator)/Fr(v).denominator - mp.mpf(Fr(q).numerator)/Fr(q).denominator for v, q in zip(X, p)]) for X in (A, B, C)]
    na, nb, nc = mp.norm(a), mp.norm(b), mp.norm(c)
    cr = mp.matrix([b[1]*c[2]-b[2]*c[1], b[2]*c[0]-b[0]*c[2], b[0]*c[1]-b[1]*c[0]])
    N = sum(a[i]*cr[i] for i in range(3))
    D = na*nb*nc + (a.T*b)[0]*nc + (a.T*c)[0]*nb + (b.T*c)[0]*na
    return mp.mpc(D, N)
def half(z):
    if abs(z.imag) <= TOL * abs(z):
        return 'zero' if z.real > 0 else 'up'
    return 'up' if z.imag > 0 else 'low'
def join(ws):
    P, k = mp.mpc(1, 0), 0
    for f in ws:
        hp, hf = half(P), half(f); Q = P * f; Q = Q / abs(Q); hq = half(Q)
        if hp == 'up' and hf == 'up' and hq != 'up': k += 1
        if hp == 'low' and hf == 'low' and hq == 'up': k -= 1
        P = Q
    return P, k
out = []
def say(*s): t = ' '.join(str(v) for v in s); print(t); out.append(t)
masses = [(Fr(1,2)+i, Fr(1,3)+j, Fr(1,4)+k) for i in (-1,0,1) for j in (-1,0,1) for k in (-1,0,1)]
fail1 = 0; nin = 0; nall = 0
for m in masses:
    st = inside(m)
    P, k = join([w(m, *f) for f in faces])
    ok = abs(P.imag) <= TOL and P.real > 0 and k == (1 if st == 1 else 0)
    fail1 += not ok; nin += (st == 1); nall += (k == 1 and abs(P.imag) <= TOL and P.real > 0)
say(f'Q1: 27 masses, {nin} inside by exact test; joins failing: {fail1} -> {"not killed" if fail1 == 0 else "KILLED"}')
# Q2: flux of the summed field through the octahedron by quadrature (no pi), against 4 pi x count
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(40); xg = (xg+1)/2; wg = wg/2
U, V = np.meshgrid(xg, xg, indexing='ij'); W = np.outer(wg, wg)
def ftri(a, b, c, m):
    a, b, c = [np.array([float(v) for v in t]) - np.array([float(v) for v in m]) for t in (a, b, c)]
    n = np.cross(b - a, c - a); Pp = a + U[..., None]*(b - a) + (U*V)[..., None]*(c - b)
    return float(np.sum(W*U*(Pp @ n)/np.linalg.norm(Pp, axis=-1)**3))
def fsub(a, b, c, m, dep):
    if dep == 0: return ftri(a, b, c, m)
    ab, bc, ca = [tuple((Fr(p) + Fr(q))/2 for p, q in zip(P1, P2)) for P1, P2 in ((a,b),(b,c),(c,a))]
    return sum(fsub(*t, m, dep-1) for t in ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)))
flux = sum(fsub(*f, m, 4) for m in masses for f in faces)
target = 4*float(mp.pi)*nall
say(f'Q2: "all" endings {nall}, inside {nin}; quadrature flux {flux:.12f} against 4pi x {nall} = {target:.12f}, rel {abs(flux-target)/target:.1e} -> {"not killed" if nall == nin and abs(flux-target)/target < 1e-9 else "KILLED"}')
# Q3: a mass at a face's centroid
f0 = faces[0]; cen = tuple(sum(Fr(v[i]) for v in f0)/3 for i in range(3))
st = inside(cen)
P, k = join([w(cen, *f) for f in faces if f is not f0] + [mp.mpc(-1, 0)])  # the face it sits on: D < 0, N = 0 (Omega 2pi)
P2, k2 = join([w(cen, *f) for f in faces if f is not f0])
say(f'Q3: centroid on face (exact test {st}); the other seven faces join to {mp.nstr(P2, 12)}, wraps {k2}')
ok3 = abs(P2.imag) <= TOL and P2.real < 0
say(f'   -> {"not killed" if ok3 else "KILLED"} (half: a negative real)')
open('runs/gsh/gsh-run3.txt','w').write('\n'.join(out)+'\n')
