# TPS: TPG's four rules spun about the line through the pivots; areas 2*pi*int y ds.
# Predictions in plans/tps-plan.md. Run 2: the lemniscate's cos 2t taken absolutely (it rounds below 0 at the end).
import mpmath as mp

def pieces(a, b, n=16):
    return [a + (b - a)*mp.mpf(k)/n for k in range(n + 1)]

def sphere_ratio(q=mp.mpf(1)/2):  # the circle found ray by ray from A = (-1, 0)
    q = mp.mpf(q)
    def r(p):
        c = mp.cos(p); return (-2*q*q*c + 2*q*mp.sqrt(q*q*c*c + 1 - q*q))/(1 - q*q)
    def dr(p):
        c, s = mp.cos(p), mp.sin(p); D = q*q*c*c + 1 - q*q
        return (2*q*q*s - 2*q**3*c*s/mp.sqrt(D))/(1 - q*q)
    return 2*mp.pi*mp.quad(lambda p: r(p)*mp.sin(p)*mp.sqrt(r(p)**2 + dr(p)**2), pieces(0, mp.pi))

def spheroid(a, b):
    a, b = mp.mpf(a), mp.mpf(b)
    return 2*mp.pi*mp.quad(lambda t: b*mp.sin(t)*mp.sqrt(a*a*mp.sin(t)**2 + b*b*mp.cos(t)**2), pieces(0, mp.pi))

def cap(a, b, U):
    a, b = mp.mpf(a), mp.mpf(b)
    t1 = mp.acosh(U)
    return 2*mp.pi*mp.quad(lambda t: b*mp.sinh(t)*mp.sqrt(a*a*mp.sinh(t)**2 + b*b*mp.cosh(t)**2), pieces(0, t1, 8))

def cassini(b4):  # polar r^2 from the rule r1 r2 = beta^2, pivots at +-1; y ds = r sin t sqrt(r^2 + r'^2)
    b4 = mp.mpf(b4)
    def rho(t): return mp.cos(2*t) + mp.sqrt(b4 - mp.sin(2*t)**2)
    def drho(t): return -2*mp.sin(2*t) - 2*mp.sin(2*t)*mp.cos(2*t)/mp.sqrt(b4 - mp.sin(2*t)**2)
    f = lambda t: mp.sqrt(rho(t))*mp.sin(t)*mp.sqrt(rho(t) + drho(t)**2/(4*rho(t)))
    return 2*mp.pi*mp.quad(f, pieces(0, mp.pi))

def lemniscate():  # r^2 = 2 cos 2t; one loop t in [-pi/4, pi/4], upper half t in [0, pi/4]; t = pi/4 - w^2
    def f(w):
        t = mp.pi/4 - w*w
        if w == 0: return mp.mpf(0)
        c = mp.cos(2*t); r = mp.sqrt(2*abs(c)); dr = -2*mp.sin(2*t)/r
        return r*mp.sin(t)*mp.sqrt(r*r + dr*dr)*2*w
    one = 2*mp.pi*mp.quad(f, pieces(0, mp.sqrt(mp.pi/4), 8))
    return 2*one  # both loops

def check(name, fn, names, basisf, dps=300):
    mp.mp.dps = dps
    X = fn()
    rel = mp.pslq([X] + basisf(), maxcoeff=10**12, maxsteps=10**6)
    print(f'{name}: {mp.nstr(X, 30)}')
    if rel is None:
        print('   no relation in the basis (coefficients up to 1e12, 300 digits)'); return None
    print('   relation: ' + ' + '.join(f'{c}*{n}' for c, n in zip(rel, ['X'] + names) if c) + ' = 0')
    mp.mp.dps = 2*dps
    res = abs(sum(c*v for c, v in zip(rel, [fn()] + basisf())))
    print(f'   at {2*dps} digits the relation leaves {mp.nstr(res, 5)}')
    mp.mp.dps = dps
    return rel

print('S1 the ratio')
check('sphere (q = 1/2), area', sphere_ratio, ['pi'], lambda: [mp.pi])
print('\nS2 the sum')
check('spheroid a = 5/3, b = 4/3, area', lambda: spheroid(mp.mpf(5)/3, mp.mpf(4)/3), ['pi', 'pi*asin(3/5)'],
      lambda: [mp.pi, mp.pi*mp.asin(mp.mpf(3)/5)])
check('spheroid a = 5/4, b = 3/4, area', lambda: spheroid(mp.mpf(5)/4, mp.mpf(3)/4), ['pi', 'pi*asin(4/5)'],
      lambda: [mp.pi, mp.pi*mp.asin(mp.mpf(4)/5)])
print('\nS3 the difference')
check('cap a = 3/5, b = 4/5 to u = 109/100, area', lambda: cap(mp.mpf(3)/5, mp.mpf(4)/5, mp.mpf(109)/100),
      ['pi', 'pi*ln2', 'pi*ln3', 'pi*ln5'], lambda: [mp.pi, mp.pi*mp.log(2), mp.pi*mp.log(3), mp.pi*mp.log(5)])
print('\nS4 the product')
check('lemniscate surface (beta = 1), area', lemniscate, ['pi', 'pi*sqrt2'], lambda: [mp.pi, mp.pi*mp.sqrt(2)])
BN = ['1', 'pi', 'pi*sqrt2', 'pi*sqrt3', 'pi*sqrt5', 'pi*ln2', 'pi*ln3', 'pi*ln5', 'pi*ln(1+sqrt2)', 'pi*G(1/4)^2/sqrt(pi)']
BF = lambda: [mp.mpf(1), mp.pi, mp.pi*mp.sqrt(2), mp.pi*mp.sqrt(3), mp.pi*mp.sqrt(5), mp.pi*mp.log(2), mp.pi*mp.log(3),
              mp.pi*mp.log(5), mp.pi*mp.log(1 + mp.sqrt(2)), mp.pi*mp.gamma(mp.mpf(1)/4)**2/mp.sqrt(mp.pi)]
check('Cassini beta^2 = 2, area', lambda: cassini(4), BN, BF)
check('Cassini beta^2 = 4, area', lambda: cassini(16), BN, BF)

mp.mp.dps = 50
print('\nthe closed forms, for comparison (50 digits)')
print('  spheroid 5/3:', mp.nstr(spheroid(mp.mpf(5)/3, mp.mpf(4)/3) - (32*mp.pi/9 + 200*mp.pi/27*mp.asin(mp.mpf(3)/5)), 5))
print('  cap:', mp.nstr(cap(mp.mpf(3)/5, mp.mpf(4)/5, mp.mpf(109)/100) - 4*mp.pi/5*(mp.mpf(1919)/10000 - mp.mpf(9)/25*mp.log(mp.mpf(10)/9)), 5))
print('  lemniscate:', mp.nstr(lemniscate() - 4*mp.pi*(2 - mp.sqrt(2)), 5))
for b4 in (4, 16):  # the y ds formula with the root sqrt(beta^4 - sin^2 2t)
    b4m = mp.mpf(b4)
    g = 2*mp.pi*mp.sqrt(b4m)*mp.quad(lambda t: mp.sin(t)*(1 + mp.cos(2*t)/mp.sqrt(b4m - mp.sin(2*t)**2)), pieces(0, mp.pi))
    print(f'  Cassini beta^4 = {b4}: geometry minus formula', mp.nstr(cassini(b4) - g, 5))
