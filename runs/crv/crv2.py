# CRV run 2: prediction 1's sphere chart again, the sum written as d/R + beta/R so sympy's expand_trig opens it
# (run 1 wrote tan((d + beta)/R), which expand_trig leaves shut), and checked at 20 random points to 30 digits besides.
import sympy as sp, mpmath as mp, random
mp.mp.dps = 40
R, d, b = sp.symbols('R d beta', positive=True)
u, w = R*sp.tan(d/R), R*sp.tan(b/R)
sym = sp.simplify(sp.expand_trig(R*sp.tan(d/R + b/R)) - (u + w)/(1 - u*w/R**2)) == 0
random.seed(1690); worst = 0
for _ in range(20):
    RR, dd, bb = (mp.mpf(random.uniform(0.2, 3)) for _ in range(3))
    if abs(mp.cos((dd + bb)/RR)) < 1e-3: continue
    U, W = RR*mp.tan(dd/RR), RR*mp.tan(bb/RR)
    worst = max(worst, abs(RR*mp.tan((dd + bb)/RR) - (U + W)/(1 - U*W/RR**2)))
print('1  sphere, symbolic', sym, ' numeric worst', mp.nstr(worst, 3))
print('1 charts', 'PASS' if sym and worst < mp.mpf('1e-30') else 'KILLED')
