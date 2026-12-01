# SEC run 1: where the elliptic completion comes from. Predictions in plans/sec-plan.md, committed before this script.
# Run: python3 runs/sec/sec.py
import mpmath as mp
mp.mp.dps = 320
V = {}
def real(rel, fns):                       # a relation is real only if it holds at 600 digits
    if rel is None: return False
    old = mp.mp.dps; mp.mp.dps = 620
    r = abs(sum(c * f() for c, f in zip(rel, fns))); mp.mp.dps = old
    print('     residual at 600 digits:', mp.nstr(r, 5))
    return r < mp.mpf(10) ** -580
def perim(c): c = mp.mpf(c); return 4 * mp.ellipe(1 - c * c)

# S1
mp.mp.dps = 300
r1 = mp.pslq([perim(1), 1, mp.pi], maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('S1 c = 1, PSLQ on [P, 1, pi]:', r1)
V['S1'] = r1 in ([1, 0, -2], [-1, 0, 2])

# S2
ok = True
for num, den in [(1, 2), (1, 3), (2, 3), (9, 10)]:
    def basis(num=num, den=den):
        c = mp.mpf(num) / den; s = mp.sqrt(1 - c * c)
        return [lambda: perim(c), lambda: 1, lambda: mp.pi, lambda: mp.pi ** 2, lambda: s, lambda: mp.pi * s,
                lambda: mp.log(c), lambda: mp.log(1 + s), lambda: s * mp.log((1 + s) / c)]
    mp.mp.dps = 300
    rel = mp.pslq([f() for f in basis()], maxcoeff=10 ** 12, maxsteps=10 ** 6)
    print(f'S2 c = {num}/{den}, P = {mp.nstr(perim(mp.mpf(num) / den), 15)}, relation: {rel}')
    if rel is not None:
        # recompute the basis at 620 digits
        def fresh(num=num, den=den):
            c = mp.mpf(num) / den; s = mp.sqrt(1 - c * c)
            return [perim(c), 1, mp.pi, mp.pi ** 2, s, mp.pi * s, mp.log(c), mp.log(1 + s), s * mp.log((1 + s) / c)]
        old = mp.mp.dps; mp.mp.dps = 620; vals = fresh(); mp.mp.dps = old
        if real(rel, [lambda v=v: v for v in vals]): ok = False
V['S2'] = ok

# S3
mp.mp.dps = 320
ok, prev = True, None
for k in [2, 3, 4, 6]:
    c = 1 - mp.mpf(10) ** -k
    q = (perim(c) - mp.pi * (1 + c)) / (1 - c) ** 2
    gap = abs(q - mp.pi / 8)
    print(f'S3 c = 1 - 1e-{k}: (P - pi(1+c))/(1-c)^2 = {mp.nstr(q, 12)}, gap from pi/8 {mp.nstr(gap, 4)}')
    if prev is not None: ok &= gap < prev
    prev = gap
ok &= prev < mp.mpf('1e-3')
V['S3'] = ok

# S4
c = mp.mpf(1) / 2; h = ((1 - c) / (1 + c)) ** 2
target = perim(c) / (mp.pi * (1 + c))
s, ok, prev = mp.mpf(0), True, None
for n in range(0, 41):
    s += mp.binomial(mp.mpf(1) / 2, n) ** 2 * h ** n
    err = abs(target - s)
    if n in (1, 2, 5, 10, 20, 40): print(f'S4 N = {n}: error {mp.nstr(err, 5)}' + ('' if prev is None else f', ratio to N-1 {mp.nstr(prev / err, 5)}'))
    ok &= err > 0
    prev = err
ok &= prev < mp.mpf(10) ** -35
V['S4'] = ok

# S5
f = lambda x: mp.sqrt(1 + x ** -4)
a1 = mp.quad(f, [mp.mpf(1) / 2, mp.mpf(3) / 4, 1]); a2 = mp.quad(f, [1, mp.mpf(3) / 2, 2])
print('S5 xy = 1: arc [1/2, 1] - arc [1, 2] =', mp.nstr(a1 - a2, 5))
ok = abs(a1 - a2) < mp.mpf(10) ** -250
Hyp = lambda: mp.quad(lambda t: mp.sqrt(mp.cosh(2 * t)), [0, mp.log(2) / 2, mp.log(2)])
mp.mp.dps = 300
s2, s3 = mp.sqrt(2), mp.sqrt(3)
rel = mp.pslq([Hyp(), 1, s2, s3, mp.log(2), mp.log(3), mp.log(1 + s2), mp.pi, mp.pi * s2], maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('S5 unit hyperbola (1,0) to (5/4,3/4), arc =', mp.nstr(Hyp(), 15), 'relation:', rel)
if rel is not None:
    old = mp.mp.dps; mp.mp.dps = 620
    vals = [Hyp(), 1, mp.sqrt(2), mp.sqrt(3), mp.log(2), mp.log(3), mp.log(1 + mp.sqrt(2)), mp.pi, mp.pi * mp.sqrt(2)]
    mp.mp.dps = old
    if real(rel, [lambda v=v: v for v in vals]): ok = False
V['S5'] = ok

V['S6'] = all(V.values())
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
