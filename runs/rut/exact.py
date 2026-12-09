"""RUT exact part (plans/rut-plan.md): E1, E2 symbolically; E3 a Coulomb trajectory integrated in pairs.
Usage: python3 exact.py > exact.txt"""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp

s, R, v, k, m, b, d, th = sp.symbols('s R v k m b d theta', positive=True)
chord = lambda t: 2*R*t/sp.sqrt(1 + t**2)
e1a = sp.simplify(chord(1/s) - 2*R/sp.sqrt(1 + s**2))
sol = sp.solve(sp.Eq(2*R/sp.sqrt(1 + s**2), 2*v*s/sp.sqrt(1 + s**2)), s)
sb = sp.simplify((R/v).subs(R, k/(m*v*b)) * b - (2*k/(m*v**2))/2)
print(f"E1: chord(1/s) - 2R/sqrt(1+s^2) = {e1a}; s = {sol}; s*b - d/2 = {sb}")

N = sp.pi*(d/2)**2/s**2                       # count past s, per unit n t_f
dsig = -sp.diff(N, s)                         # per unit s
dOm = 2*sp.pi*(2*s/(1 + s**2))*(2/(1 + s**2)) # dOmega per unit s
e2 = sp.simplify((dsig/dOm).subs(s, sp.tan(th/2)) - (d/4)**2/sp.sin(th/2)**4)
print(f"E2: dsigma/dOmega in slopes minus (d/4)^2/sin^4(theta/2) = {e2}; slope form {sp.factor(sp.simplify(dsig/dOm))}")

# E3: units m = 1, v = 1, k = 1/2 so d = 2k/(m v^2) = 1. Pairs only: no trig call.
K = 0.5; x0 = -1e6
def f(t, y):
    x, yy, vx, vy = y; r3 = (x*x + yy*yy)**1.5
    return [vx, vy, K*x/r3, K*yy/r3]
kills = []
for bd in [0.1, 0.25, 0.5, 1, 2, 5]:
    y0 = [x0, bd, 1.0, 0.0]
    sol = solve_ivp(f, [0, 2*abs(x0)], y0, method='DOP853', rtol=1e-12, atol=1e-12)
    vx, vy = sol.y[2, -1], sol.y[3, -1]
    vin = (1.0, 0.0); cross = vin[0]*vy - vin[1]*vx; dot = vin[0]*vx + vin[1]*vy; v2 = vx*vx + vy*vy
    sh = abs(cross)/(v2 + dot)                # half-slope of the deflection, from the pair
    ratio = sh*bd/0.5
    ok = abs(ratio - 1) <= 1e-3
    if not ok: kills.append(bd)
    print(f"E3: b/d {bd:5}: half-slope {sh:.8f}, s*b/(d/2) {ratio:.8f} -> {'ok' if ok else 'KILL'}")
print(f"E3 corner: at b = d/2 the half-slope should be 1 (above).  killed: {kills or 'none'}")

# Run 2. E4: the chord for t = -1/s (attraction, the position turning through pi + delta) equals that for t = 1/s.
e4 = sp.simplify(sp.Abs(chord(-1/s)) - chord(1/s))
print(f"\nE4: |chord(-1/s)| - chord(1/s) = {e4}")
# E5: attractive trajectories in pairs; units v = 1, GM = 1, so GM/v^2 = 1.
def fa(t, y):
    x, yy, vx, vy = y; r3 = (x*x + yy*yy)**1.5
    return [vx, vy, -x/r3, -yy/r3]
k5 = []
for bb in [0.5, 1, 2, 5]:
    sol = solve_ivp(fa, [0, 2*abs(x0)], [x0, bb, 1.0, 0.0], method='DOP853', rtol=1e-12, atol=1e-12)
    vx, vy = sol.y[2, -1], sol.y[3, -1]; v2 = vx*vx + vy*vy
    sh = abs(vy)/(v2 + vx)                 # half-slope from the pair: |v_in x v_out|/(v^2 + v_in . v_out), v_in = (1, 0)
    ok = abs(sh*bb - 1) <= 1e-3
    if not ok: k5.append(bb)
    print(f"E5: b/(GM/v^2) {bb:4}: half-slope {sh:.8f}, s*b*v^2/GM {sh*bb:.8f} -> {'ok' if ok else 'KILL'}")
print(f"E5 killed: {k5 or 'none'}")
