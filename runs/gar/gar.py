# GAR run 1 (plans/gar-plan.md): gravity's payload array read at the read's K equal-heat places. Exact, mpmath.
import mpmath as mp, random
mp.mp.dps = 60
TWO_PI_G = mp.mpf(1)            # 2πG set to 1: every pull below is in units of 2πG

def C(x, m, c): return c/(mp.pi*((x-m)**2 + c**2))
def payload(x, masses): return sum(M*C(x, m, c) for (M, m, c) in masses)
def places(K, d): return [d*mp.tan(-mp.pi/2 + (k+mp.mpf(1)/2)*mp.pi/K) for k in range(K)]
def RK(K, d, masses): return sum(payload(x, masses) for x in places(K, d))/K
def Rinf(d, masses): return sum(M*C(m, 0, c+d) for (M, m, c) in masses)
def a_of(m, c, d):
    z0 = mp.mpc(m, c); return -(z0 - 1j*d)/(z0 + 1j*d)
def E_formula(K, d, mass):
    M, m, c = mass; a = a_of(m, c, d); ab = mp.conj(a); eps = (-1)**(K+1)
    return M*mp.re((1+ab)**2*eps*ab**(K-1)/(1 - eps*ab**K))/(2*mp.pi*d)
def D_of(m, c, d): return mp.acosh(1 + (m**2 + (c-d)**2)/(2*c*d))

out = []
def say(s): print(s); out.append(s)
V = {}

# G1
cfgs = [(1, 0.3, 1.0, 2.0), (2.5, -1.7, 0.4, 1.0), (1, 4.0, 3.0, 0.5), (0.7, 0, 2.0, 0.6), (3, 10, 0.2, 5.0)]
worst = 0
for (M, m, c, d) in cfgs:
    mass = (mp.mpf(M), mp.mpf(m), mp.mpf(c)); d = mp.mpf(d)
    for K in range(1, 41):
        e = RK(K, d, [mass]) - Rinf(d, [mass]); f = E_formula(K, d, mass)
        worst = max(worst, abs(e - f)/max(abs(Rinf(d, [mass])), mp.mpf(10)**-60))
    say(f"G1 cfg M={M} m={m} c={c} d={d}: |a| {mp.nstr(abs(a_of(mass[1], mass[2], d)), 6)}, tanh(D/2) {mp.nstr(mp.tanh(D_of(mass[1], mass[2], d)/2), 6)}")
say(f"G1 worst |E - formula|/R_inf over 5 configs, K 1..40: {mp.nstr(worst, 3)}")
V['G1'] = worst < mp.mpf(10)**-40

# G2
mass = (mp.mpf(1), mp.mpf('0.8'), mp.mpf('1.3')); d = mp.mpf('0.7')
k = mp.mpf(37)/5; mass2 = (mp.mpf(4), mass[1]*k, mass[2]*k); d2 = d*k
a1, a2 = a_of(mass[1], mass[2], d), a_of(mass2[1], mass2[2], d2)
w2 = max(abs((RK(K, d, [mass]) - Rinf(d, [mass]))/Rinf(d, [mass]) - (RK(K, d2, [mass2]) - Rinf(d2, [mass2]))/Rinf(d2, [mass2])) for K in range(1, 31))
say(f"G2 |a1 - a2| {mp.nstr(abs(a1-a2), 3)}; worst difference of relative error K 1..30: {mp.nstr(w2, 3)} (the only other (m, c, d) with the same a is a scaled copy: a fixes z0/d)")
V['G2'] = w2 < mp.mpf(10)**-40

# G3
mass = (mp.mpf(1), mp.mpf(0), mp.mpf('1.6')); d = mp.mpf('1.6')
r = Rinf(d, [mass]); w3 = max(abs(RK(K, d, [mass]) - r) for K in range(2, 41))
e1 = RK(1, d, [mass]) - r
say(f"G3 read at the mirror: max |R_K - R_inf| K 2..40 {mp.nstr(w3, 3)}; K = 1 error / R_inf {mp.nstr(e1/r, 20)}")
V['G3'] = w3 < mp.mpf(10)**-50 and abs(e1/r - 1) < mp.mpf(10)**-50

# G4
ok4 = True
for (c, d, kind) in [(1, 2.5, 'higher'), (1, 1.3, 'higher'), (2, 0.5, 'lower'), (3, 2.9, 'lower')]:
    mass = (mp.mpf(1), mp.mpf(0), mp.mpf(c)); d = mp.mpf(d); signs = []
    for K in range(1, 31):
        e = RK(K, d, [mass]) - Rinf(d, [mass]); signs.append(1 if e > 0 else -1 if e < 0 else 0)
    want = [1 if K % 2 else -1 for K in range(1, 31)] if kind == 'higher' else [1]*30
    good = signs == want; ok4 &= good
    say(f"G4 c={c} d={d} ({kind}): signs K 1..12 {signs[:12]} {'as predicted' if good else 'NOT as predicted'}")
V['G4'] = ok4

# G5, G6
random.seed(1129)
def seeded(n):
    return [(mp.mpf(random.uniform(0.2, 5)), mp.mpf(random.uniform(-20, 20)), mp.mpf(random.uniform(0.3, 8))) for _ in range(n)]
d = mp.mpf('1.5')
ms = seeded(12)
w5 = max(abs((RK(K, d, ms) - Rinf(d, ms)) - sum(E_formula(K, d, x) for x in ms)) for K in (1, 5, 17, 40))
amax = max(abs(a_of(x[1], x[2], d)) for x in ms)
heavy = max(ms, key=lambda x: x[0]); nearline = min(ms, key=lambda x: abs(x[1]))
iN = max(range(12), key=lambda i: abs(a_of(ms[i][1], ms[i][2], d)))
K = 200; E200 = abs(sum(E_formula(K, d, x) for x in ms))
# |E_K|^(1/K) oscillates with the angle of a; take the envelope as max over a window of K
env = max(abs(sum(E_formula(K2, d, x) for x in ms))**(mp.mpf(1)/K2) for K2 in range(190, 211))
say(f"G5 sum-of-formulas worst {mp.nstr(w5, 3)}; max|a| {mp.nstr(amax, 6)} (mass {iN}); envelope |E_K|^(1/K), K 190..210: {mp.nstr(env, 6)}, ratio {mp.nstr(env/amax, 5)}")
say(f"G5 nearest in the hyperbolic sense is mass {iN}; heaviest is mass {ms.index(heavy)}; nearest on the line is mass {ms.index(nearline)}")
V['G5'] = w5 < mp.mpf(10)**-40 and abs(env/amax - 1) < mp.mpf('0.02')

def Kneed(ms, d, ref, tol=mp.mpf(10)**-6, cap=400):
    for K in range(1, cap):
        if all(abs(sum(E_formula(K2, d, x) for x in ms)) <= tol*ref for K2 in range(K, K+6)): return K
    return None
ok6 = True
for n in (1, 12, 120):
    random.seed(7 + n); ms = seeded(n)
    i = max(range(n), key=lambda j: abs(a_of(ms[j][1], ms[j][2], d)))
    ref = Rinf(d, ms); Ka = Kneed(ms, d, ref); Kb = Kneed([ms[i]], d, ref)
    ok6 &= Ka is not None and Kb is not None and abs(Ka - Kb) <= 1
    say(f"G6 n={n}: max|a| {mp.nstr(abs(a_of(ms[i][1], ms[i][2], d)), 5)}, places for 1e-6 with all masses {Ka}, with the nearest alone {Kb}")
V['G6'] = ok6

for g in sorted(V): say(f"{g} {'not killed' if V[g] else 'KILLED'}")
open('runs/gar/gar-run1.txt', 'w').write('\n'.join(out) + '\n')
