# OCD run 1 (plans/ocd-plan.md): the total gives the mass, on the Brezno tunnel's two profiles (data in runs/fcl/fcl11.py).
# Run from the repository's root: python3 runs/ocd/ocd.py
import numpy as np, re
src = open('runs/fcl/fcl11.py').read()
X = np.arange(0, 101, 5.0)
def arr(name): return np.array(eval(re.search(name + r' = np\.array\((\[.*?\])\)', src, re.S).group(1)))
P = {'P1': arr('P1'), 'P2': arr('P2')}
X0 = {'P1': 51.64, 'P2': 47.67}                      # FCL run 11's fitted places (a place, not a depth)
MID = {'P1': 16.25, 'P2': 17.25}; ROOF = {'P1': 12.5, 'P2': 13.5}; FLOOR = {'P1': 20.0, 'P2': 21.0}
OBSMIN = {'P1': -0.0455, 'P2': -0.0431}
G = 6.6743e-11
ends = (X <= 20) | (X >= 80)
def endline(y):                                       # the authors' regional: a straight line fitted on 0-20 and 80-100 m
    c = np.polyfit(X[ends], y[ends], 1); return y - np.polyval(c, X)
def unit(d, x0): return -d / ((X - x0) ** 2 + d * d)  # a unit line's curve; its whole-line integral is -pi
def F(d, x0):  return -np.trapezoid(endline(unit(d, x0)), X) / np.pi
out = []
def say(*a):
    s = ' '.join(str(v) for v in a); print(s); out.append(s)
say('OCD run 1, Brezno tunnel: the total gives the mass')
verdict = {}
for n, y in P.items():
    tot = np.trapezoid(y, X)                         # mGal m
    f_mid, f_roof, f_floor = F(MID[n], X0[n]), F(ROOF[n], X0[n]), F(FLOOR[n], X0[n])
    lam = lambda f: -tot * 1e-5 / (2 * np.pi * G * f) / 1000   # t/m
    l_mid, l_roof, l_floor = lam(f_mid), lam(f_roof), lam(f_floor)
    swing = abs(l_roof - l_floor) / l_mid
    # O3: predicted curve 2G lam / d at the built mid-height, end-line removed, its minimum against the observed minimum
    pred = endline(2 * G * l_mid * 1000 * unit(MID[n], X0[n]) / 1e-5)
    pk = pred.min()
    say(f'\n{n}: trapezoid total {tot:.4f} mGal m; window share F at mid {f_mid:.3f}, roof {f_roof:.3f}, floor {f_floor:.3f}')
    say(f'  lambda_direct {l_mid:.1f} t/m (roof {l_roof:.1f}, floor {l_floor:.1f}; swing {swing*100:.1f}%)')
    say(f'  predicted peak after end-line {pk:.4f} mGal against observed {OBSMIN[n]:.4f} ({(pk/OBSMIN[n]-1)*100:+.1f}%)')
    o1 = 60 <= l_mid <= 110; o2 = swing <= 0.15; o3 = abs(pk / OBSMIN[n] - 1) <= 0.25
    verdict[n] = (o1, o2, o3)
    say(f'  O1 {"not killed" if o1 else "KILLED"}, O2 {"not killed" if o2 else "KILLED"}, O3 {"not killed" if o3 else "KILLED"}')
    say(f'  O4: against FCL run 11 fit A/(2G) {"78.1" if n=="P1" else "48.9"} t/m; independent range 75-97 t/m')
# noise on the total: 21 stations, 0.004 mGal each, trapezoid weights
w = np.full(len(X), 5.0); w[0] = w[-1] = 2.5
se = 0.004 * np.sqrt((w ** 2).sum())
say(f'\nstation noise on the total: +- {se:.4f} mGal m (independent stations; the end-line removal not propagated)')
for n in P: say(f'  {n}: +- {se*1e-5/(2*np.pi*G*F(MID[n],X0[n]))/1000:.1f} t/m')
open('runs/ocd/ocd-run1.txt', 'w').write('\n'.join(out) + '\n')
