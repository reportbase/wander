# BOR run 1: the Boris pusher read as pairs (plans/bor-plan.md, predictions B1-B5).
from fractions import Fraction as F
import random, math
import numpy as np
random.seed(1)
def rq(): return F(random.randint(-50, 50), random.randint(1, 30))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def add(a, b): return tuple(x+y for x, y in zip(a, b))
def scl(k, a): return tuple(k*x for x in a)
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def boris_rot(v, tvec):
    t2 = dot(tvec, tvec); svec = scl(F(2)/(1+t2), tvec)
    vp = add(v, cross(v, tvec)); return add(v, cross(vp, svec))
def oplus(a, b): return (a+b)/(1-a*b)
print("B1: slope after one step against sigma (+) (t (+) t), B along z, E = 0, 1000 rational cases")
eq_plus = eq_minus = n = 0
for _ in range(1000):
    vx, vy, t = rq(), rq(), rq()
    if vx == 0 or t*t == 1: continue
    w = boris_rot((vx, vy, F(0)), (F(0), F(0), t))
    sig = vy/vx
    tt = oplus(t, t); ttm = oplus(-t, -t)
    if w[0] == 0 or sig*tt == 1 or sig*ttm == 1: continue
    n += 1
    eq_plus += (w[1]/w[0] == oplus(sig, tt)); eq_minus += (w[1]/w[0] == oplus(sig, ttm))
print(f"  cases {n}: equal to sigma (+) (t (+) t): {eq_plus}; equal to sigma (+) (-t (+) -t): {eq_minus}")
print("B2: |v+|^2 = |v-|^2 exactly, 3D, B in a random rational direction, 1000 cases")
ok = 0
for _ in range(1000):
    v = (rq(), rq(), rq()); tv = (rq(), rq(), rq())
    ok += dot(boris_rot(v, tv), boris_rot(v, tv)) == dot(v, v)
print(f"  equal: {ok} of 1000")
print("B3: phase lag per gyration, float")
def borisf(v, t):  # 2D, B along z
    s = 2*t/(1+t*t); vpx = v[0]+v[1]*t; vpy = v[1]-v[0]*t
    return np.array([v[0]+vpy*s, v[1]-vpx*s])
for t in (0.05, 0.02, 0.01, 0.005):
    # steps per true gyration N = pi/t; count turned angle by summing atan2 of successive steps
    N = int(round(math.pi/t)); v = np.array([1.0, 0.0]); ang = 0.0
    for _ in range(N):
        w = borisf(v, t); ang += math.atan2(v[0]*w[1]-v[1]*w[0], v.dot(w)); v = w
    lag = 2*math.pi - abs(ang); pred = 2*math.pi*(1-math.atan(t)/t); low = 2*math.pi*t*t/3
    # N rounded: correct the true angle to N*2t
    lag_c = N*2*t - abs(ang)
    print(f"  t={t}: lag over N={N} steps {lag_c:.6e}; N*(2t - 2 atan t) {N*(2*t-2*math.atan(t)):.6e}; 2pi(1-atan(t)/t) {pred:.6e}; (2pi/3)t^2 {low:.6e}; ratio {pred/low:.5f}")
print("B4 (corrected check; run1_first.txt fitted a line through a gyrating path, whose leftover oscillation set the")
print("    6e-9, not averaged over whole gyrations as B4 asks): the drift E x B / B^2 is the step's fixed point, exactly,")
print("    in fractions, for 1000 random rational (q/m, B, E, dt), E perpendicular to B along z")
ok = 0
for _ in range(1000):
    qm_, Bz_, Ex_, Ey_, dt_ = abs(rq())+1, rq() or F(1), rq(), rq(), abs(rq())+F(1,7)
    tq = qm_*Bz_*dt_/2; a = (qm_*Ex_*dt_/2, qm_*Ey_*dt_/2, F(0))
    vd = (Ey_/Bz_, -Ex_/Bz_, F(0))  # E x B / B^2 with B along z
    vm = add(vd, a); vr = boris_rot(vm, (F(0), F(0), tq)); vn = add(vr, a)
    ok += vn == vd
print(f"  fixed point exact: {ok} of 1000")
qm, Bz, Ex, dt = 1.0, 1.0, 0.3, 0.2; t = qm*Bz*dt/2
print("B5 (corrected check; run1_first.txt's central differences in float carry about 1e-11 of their own error): the")
print("    step is affine in (x, v) for fixed fields, so its matrix is had exactly in fractions; its determinant, 3D, B and E")
print("    in random rational directions, 200 cases")
def step3(z, tv, a, dt_):
    x, v = z[:3], z[3:]; vm = add(v, a); vn = add(boris_rot(vm, tv), a); return add(x, scl(dt_, vn)) + vn
def det(M):
    M = [row[:] for row in M]; n = len(M); d = F(1)
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c+1, n):
            f = M[r][c]/M[c][c]; M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    return d
ok = 0
for _ in range(200):
    tv = (rq(), rq(), rq()); a = (rq(), rq(), rq()); dt_ = abs(rq())+F(1, 5)
    z0 = tuple(F(0) for _ in range(6)); b = step3(z0, tv, a, dt_)
    cols = [tuple(x - y for x, y in zip(step3(tuple(F(int(i == j)) for i in range(6)), tv, a, dt_), b)) for j in range(6)]
    M = [[cols[j][i] for j in range(6)] for i in range(6)]
    ok += det(M) == 1
print(f"  det = 1 exactly: {ok} of 200")
