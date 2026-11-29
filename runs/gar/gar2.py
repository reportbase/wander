# GAR run 2 (plans/gar-plan.md): G5' and G6' from the closed form (G1 holds to 1e-58).
import mpmath as mp, random
mp.mp.dps = 30
def C(x, m, c): return c/(mp.pi*((x-m)**2 + c**2))
def Rinf(d, ms): return sum(M*C(m, 0, c+d) for (M, m, c) in ms)
def a_of(m, c, d):
    z0 = mp.mpc(m, c); return -(z0 - 1j*d)/(z0 + 1j*d)
def seeded(n):
    return [(mp.mpf(random.uniform(0.2, 5)), mp.mpf(random.uniform(-20, 20)), mp.mpf(random.uniform(0.3, 8))) for _ in range(n)]
class Mass:
    def __init__(s, x, d):
        M, m, c = x; s.ab = mp.conj(a_of(m, c, d)); s.pre = M*(1+s.ab)**2/(2*mp.pi*d); s.p = s.ab**0
    def E(s, K):   # K-th term; s.p tracks ab^(K-1)
        eps = (-1)**(K+1); r = mp.re(s.pre*eps*s.p/(1 - eps*s.p*s.ab)); s.p *= s.ab; return r
def series(ms, d, Kmax):
    obj = [Mass(x, d) for x in ms]; return [sum(o.E(K) for o in obj) for K in range(1, Kmax+1)]
out = []
def say(s): print(s); out.append(s)
d = mp.mpf('1.5')
random.seed(1129); ms = seeded(12)
amax = max(abs(a_of(x[1], x[2], d)) for x in ms)
E = series(ms, d, 800)
pts = []
for w0 in range(400, 800, 25):
    j = max(range(w0, w0+25), key=lambda K: abs(E[K-1])); pts.append((j, mp.log(abs(E[j-1]))))
n = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
sxx = sum(p[0]**2 for p in pts); sxy = sum(p[0]*p[1] for p in pts)
slope = (n*sxy - sx*sy)/(n*sxx - sx**2)
say(f"G5' envelope slope {mp.nstr(slope, 8)} against ln max|a| {mp.nstr(mp.log(amax), 8)}: ratio {mp.nstr(slope/mp.log(amax), 6)}")
g5 = abs(slope/mp.log(amax) - 1) < mp.mpf('0.01')
def Kneed(E, ref, tol=mp.mpf(10)**-6):
    bad = [K for K in range(1, len(E)+1) if abs(E[K-1]) > tol*ref]
    return (bad[-1] + 1) if bad else 1
g6 = True
for n in (1, 12, 120):
    random.seed(7 + n); ms = seeded(n)
    i = max(range(n), key=lambda j: abs(a_of(ms[j][1], ms[j][2], d)))
    ref = Rinf(d, ms); Kmax = 20000
    Ea = series(ms, d, Kmax); Eb = series([ms[i]], d, Kmax)
    Ka, Kb = Kneed(Ea, ref), Kneed(Eb, ref)
    second = sorted((abs(a_of(x[1], x[2], d)) for x in ms), reverse=True)[1] if n > 1 else None
    g6 &= Ka < Kmax and Kb < Kmax and abs(Ka - Kb) <= 1
    say(f"G6' n={n}: max|a| {mp.nstr(abs(a_of(ms[i][1], ms[i][2], d)), 6)}, next {mp.nstr(second, 6) if second else '-'}; places for 1e-6: all masses {Ka}, nearest alone {Kb}")
say(f"G5' {'not killed' if g5 else 'KILLED'}"); say(f"G6' {'not killed' if g6 else 'KILLED'}")
open('runs/gar/gar-run2.txt', 'w').write('\n'.join(out) + '\n')
