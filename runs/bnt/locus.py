# BNT run 3 (plans/bnt-plan.md): the map-free test. For one side's switch, at the other side's setting held, each scan
# file gives a point (E(s=0), E(s=1)); the points of a scan lie on one closed curve whatever the bias-to-angle map.
# Born: an ellipse x = v0 cos t, y = v1 cos(t + d). The linear share: a parallelogram x = v0 T(t), y = v1 T(t + d).
# Usage: python3 -I runs/bnt/locus.py <dir with Alice/ and Bob/>
import sys, os, re, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import weihs
from weihs import pairs_file, corr, tri
from scipy.optimize import minimize
weihs.ROOT = sys.argv[1]
TG = np.linspace(0, 2*np.pi, 3600, endpoint=False)

def files(folder):
    A = {os.path.basename(f)[:-6] for f in glob.glob(os.path.join(weihs.ROOT, 'Alice', 'Timetags', folder, '*_C.dat'))}
    B = {os.path.basename(f)[:-6] for f in glob.glob(os.path.join(weihs.ROOT, 'Bob', 'Timetags', folder, '*_C.dat'))}
    return sorted(A & B)

def chi(par, X, Y, SX, SY, f, centre=False):
    v0, v1, d = par[:3]; cx, cy = (par[3], par[4]) if centre else (0.0, 0.0)
    cx_ = cx + v0*f(TG); cy_ = cy + v1*f(TG + d)            # the curve on the grid of t
    D = ((X[:, None] - cx_[None])/SX[:, None])**2 + ((Y[:, None] - cy_[None])/SY[:, None])**2
    return D.min(axis=1).sum()

def fit(X, Y, SX, SY, f, centre=False):
    best = None
    for d0 in np.linspace(0.2, 2*np.pi - 0.2, 12):
        x0 = [max(np.abs(X).max(), 0.1), max(np.abs(Y).max(), 0.1), d0] + ([0, 0] if centre else [])
        r = minimize(chi, x0, args=(X, Y, SX, SY, f, centre), method='Nelder-Mead',
                     options=dict(xatol=1e-5, fatol=1e-4, maxiter=4000, maxfev=8000))
        if best is None or r.fun < best.fun: best = r
    return best

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

tot = {'cos': 0, 'tri': 0}; nonvoid = 0; okR2 = okR3 = okR4 = True
for folder in ['scanblue', 'scanred', 'sinered', 'sineblue', 'wignerscanalice']:
    pts = []
    for name in files(folder):
        p = pairs_file(folder, name)
        if len(p['t']) == 0: continue
        E = {}
        for x in (0, 1):
            for y in (0, 1): E[x, y] = corr(p, x, y)[:2]
        pts.append(E)
    say(f'{folder}: files with coincidences {len(pts)}')
    for side, held in [('Alice', 0), ('Alice', 1), ('Bob', 0), ('Bob', 1)]:
        key = (lambda s: (s, held)) if side == 'Alice' else (lambda s: (held, s))
        X = np.array([e[key(0)][0] for e in pts]); Y = np.array([e[key(1)][0] for e in pts])
        SX = np.array([e[key(0)][1] for e in pts]); SY = np.array([e[key(1)][1] for e in pts])
        ok = np.isfinite(X) & np.isfinite(Y); X, Y, SX, SY = X[ok], Y[ok], SX[ok], SY[ok]
        n = len(X)
        rc = fit(X, Y, SX, SY, np.cos); rt = fit(X, Y, SX, SY, tri); rcc = fit(X, Y, SX, SY, np.cos, centre=True)
        sd = abs(np.sin(rc.x[2])); void = sd < 0.5 or n < 10
        dof = n - 3
        tag = f'  {side} switch, other at {held}: n {n}, ellipse chi2 {rc.fun:.1f} ({rc.fun/dof:.2f}/dof) v {abs(rc.x[0]):.3f} {abs(rc.x[1]):.3f} delta {np.degrees(rc.x[2])%360:.1f};' \
              f' parallelogram chi2 {rt.fun:.1f} ({rt.fun/dof:.2f}/dof) v {abs(rt.x[0]):.3f} {abs(rt.x[1]):.3f}; diff {rt.fun - rc.fun:.1f};' \
              f' centre freed ({rcc.x[3]:+.3f}, {rcc.x[4]:+.3f}) chi2 {rcc.fun:.1f}; |sin d| {sd:.2f}{"  VOID" if void else ""}'
        say(tag)
        if not void:
            nonvoid += 1; tot['cos'] += rc.fun; tot['tri'] += rt.fun
            okR2 &= rc.fun/dof <= 3; okR3 &= (rt.fun - rc.fun) >= 25; okR4 &= max(abs(rcc.x[3]), abs(rcc.x[4])) < 0.05
say(f'non-void loci {nonvoid}; summed chi2 ellipse {tot["cos"]:.1f}, parallelogram {tot["tri"]:.1f}, diff {tot["tri"] - tot["cos"]:.1f}')
say('R1', 'not killed' if nonvoid >= 4 else 'KILLED')
if nonvoid:
    say('R2', 'not killed' if okR2 else 'KILLED')
    say('R3', 'not killed' if okR3 and tot['tri'] - tot['cos'] >= 200 else 'KILLED')
    say('R4', 'not killed' if okR4 else 'KILLED')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run3.txt'), 'w').write('\n'.join(out) + '\n')
