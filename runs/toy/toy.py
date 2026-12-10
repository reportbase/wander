"""TOY: only the smallest faced things read; every pull is their reads summed (plans/toy-plan.md).
A simulation, not evidence. Units: G = 1, density 1, source radius a = 1."""
import os, math
import numpy as np

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

rng = np.random.default_rng(20261210)
W = {'spin': 2*math.pi, 'lambert': math.pi}

def unit(v): return v/np.linalg.norm(v, axis=-1, keepdims=True)
def frame(n):
    a = np.where(np.abs(n[:, :1]) < 0.9, np.array([[1., 0, 0]]), np.array([[0., 1, 0]]))
    e1 = unit(np.cross(n, a)); e2 = np.cross(n, e1); return e1, e2

def addresses(n, K, face):
    """K directions per part, drawn with density proportional to the face's weight (the focus)."""
    P = n.shape[0]
    U = rng.random((P, K))
    c = 2*np.sqrt(U) - 1 if face == 'spin' else np.sqrt(U)
    s = np.sqrt(np.clip(1 - c*c, 0, None)); f = 2*math.pi*rng.random((P, K))
    e1, e2 = frame(n)
    return c[..., None]*n[:, None, :] + s[..., None]*(np.cos(f)[..., None]*e1[:, None, :] + np.sin(f)[..., None]*e2[:, None, :])

def paint_ball(p, u, S):
    d = S - p[:, None, :]; b = (u*d).sum(-1); c = (d*d).sum(-1) - 1.0
    disc = b*b - c
    return np.where((disc > 0) & (b > 0), 2*np.sqrt(np.clip(disc, 0, None)), 0.0)

def paint_shell(p, u):
    pu = (u*p[:, None, :]).sum(-1); pp = (p*p).sum(-1)[:, None]
    r = -pu + np.sqrt(pu*pu + 1 - pp)
    return 1.0/(pu + r)          # 1/cos(psi) at the hit, the shell of radius 1 centred at 0

def reads(pos, fac, K, face, paint, chunk=400):
    R = np.empty((len(pos), 3))
    for i in range(0, len(pos), chunk):
        p, n = pos[i:i+chunk], fac[i:i+chunk]
        u = addresses(n, K, face)
        R[i:i+chunk] = (W[face]/K)*(paint(p, u)[..., None]*u).sum(1)
    return R

def ball_points(N, c0, rad=0.1):
    v = unit(rng.normal(size=(N, 3))); r = rad*rng.random(N)**(1/3)
    return c0 + v*r[:, None]

def balanced(Npairs, c0):
    p = ball_points(Npairs, c0); n = unit(rng.normal(size=(Npairs, 3)))
    return np.repeat(p, 2, 0), np.vstack([n, -n]).reshape(2, Npairs, 3).transpose(1, 0, 2).reshape(-1, 3)

M = 4*math.pi/3
shat = np.array([1., 2, 2])/3

# T1 and T4: the ball
say('== T1: Newton from directions alone (balanced spin pairs, N = 20000, K = 2000)')
N, K = 20000, 2000
pos, fac = balanced(N//2, np.zeros(3))
Ds = [10, 20, 40, 70, 100]; mags = []; rel = []; T1 = True
for D in Ds:
    S = D*shat
    R = reads(pos, fac, K, 'spin', lambda p, u: paint_ball(p, u, S))
    take = R.sum(0); se = R.std(0, ddof=1)*math.sqrt(N)
    mag = np.linalg.norm(take); pred = 0.5*N*M/D**2
    ang = math.acos(min(1, take @ shat/mag))
    se_mag = abs(se @ (take/mag))
    z = (mag - pred)/se_mag
    ok = ang < 0.02 and abs(z) < 3
    T1 &= ok; mags.append(mag); rel.append(se_mag/mag)
    say(f'D = {D:4d}: |take| = {mag:.5e}, predicted 1/2 N M/D^2 = {pred:.5e}, ratio {mag/pred:.5f}, z = {z:+.2f}; angle off {ang:.2e} rad; relative s.e. {se_mag/mag:.4f}; ok {ok}')
slope = np.polyfit(np.log(Ds), np.log(mags), 1)[0]
T1 &= abs(slope + 2) <= 0.03
say(f'log-log slope {slope:.4f} (predicted -2 +/- 0.03) | T1 holds: {T1}')

# T2: the shell
say('\n== T2: the shell theorem from faced reads')
T2 = True
for c in [0.0, 0.3, 0.6]:
    c0 = np.array([0, 0, c])
    pos2, fac2 = balanced(N//2, c0)
    R = reads(pos2, fac2, K, 'spin', paint_shell)
    take = R.sum(0); se = R.std(0, ddof=1)*math.sqrt(N); z = take/se
    ok = np.all(np.abs(z) < 3); T2 &= bool(ok)
    say(f'centre at {c}: take {np.array2string(take, precision=2)}, s.e. {np.array2string(se, precision=2)}, z {np.array2string(z, precision=2)}; ok {ok}')
for face in ['spin', 'lambert']:
    n1 = unit(np.array([[0.3, -0.5, 0.8]])); p1 = np.zeros((1, 3))
    Kb, reps = 200000, 10
    Rs = np.array([reads(p1, n1, Kb, face, paint_shell)[0] for _ in range(reps)])
    m = Rs.mean(0); se = Rs.std(0, ddof=1)/math.sqrt(reps); pred = (2*math.pi/3)*n1[0]
    z = (m - pred)/se; ok = np.all(np.abs(z) < 3); T2 &= bool(ok)
    say(f'one smallest thing at the centre, {face} face (K = {Kb*reps}): read {np.array2string(m, precision=4)}, predicted (2pi/3) n = {np.array2string(pred, precision=4)}, z {np.array2string(z, precision=2)}; ok {ok}')
say(f'T2 holds: {T2}')

# T3: the faces' residue (far field, exact per part)
say('\n== T3: the faces\' residue (spread of |take| over 2000 source directions)')
dirs = unit(rng.normal(size=(2000, 3)))
def wgt(face, n, s):
    x = s @ n.T
    return ((1 + x)/2 if face == 'spin' else np.maximum(0, x)).sum(1)
def spread(face, n):
    m = wgt(face, n, dirs); return (m.max() - m.min())/m.mean()
Ns = [10, 100, 1000, 10000]; T3 = True
for face in ['spin', 'lambert']:
    sp_r = [np.mean([spread(face, unit(rng.normal(size=(Nn, 3)))) for _ in range(20)]) for Nn in Ns]
    e = np.polyfit(np.log(Ns), np.log(sp_r), 1)[0]; ok = abs(e + 0.5) <= 0.05; T3 &= ok
    say(f'{face}, random facings: spreads {", ".join(f"{x:.4f}" for x in sp_r)}; exponent {e:.4f}; ok {ok}')
bs = max(spread('spin', np.vstack([n, -n])) for n in [unit(rng.normal(size=(Nn//2, 3))) for Nn in Ns])
ok = bs < 1e-12; T3 &= ok
say(f'spin, balanced pairs: largest spread {bs:.1e}; ok {ok}')
bl = [np.mean([spread('lambert', np.vstack([n, -n])) for n in [unit(rng.normal(size=(Nn//2, 3))) for _ in range(20)]]) for Nn in Ns]
e = np.polyfit(np.log(Ns), np.log(bl), 1)[0]; ok = min(bl) > 0 and abs(e + 0.5) <= 0.05; T3 &= ok
say(f'lambert, balanced pairs: spreads {", ".join(f"{x:.4f}" for x in bl)}; exponent {e:.4f}; ok {ok}')
say(f'T3 holds: {T3}')

# T4
say('\n== T4: the cost of the cull')
s4 = np.polyfit(np.log(Ds), np.log(rel), 1)[0]; T4 = abs(s4 - 1) <= 0.1
say(f'relative s.e. {", ".join(f"{x:.4f}" for x in rel)} at D = {Ds}; log-log slope {s4:.4f} (predicted 1.0 +/- 0.1) | T4 holds: {T4}')
say('KT killed:', not (T1 and T2 and T3 and T4))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'toy.txt'), 'w').write('\n'.join(out) + '\n')
