# DEG run 2 (run 1: git history): what sets the kind of completion. Predictions in plans/deg-plan.md, committed before this script.
# Run: python3 runs/deg/deg.py
import mpmath as mp
mp.mp.dps = 320
V = {}
TOL = mp.mpf(10) ** -250

def divide(c, r):                      # c highest first, divided by (x - r); remainder dropped (r a root)
    out = [c[0]]
    for a in c[1:-1]: out.append(a + out[-1] * r)
    return out
def poly(c, x):
    s = mp.mpf(0)
    for a in c: s = s * x + a
    return s
def between(c, a, b, N=lambda x: 1):   # int_a^b N(x)/sqrt(P(x)) dx, a < b simple roots of P, P > 0 between
    q = divide(divide(c, a), b); q = [-t for t in q]      # P = (x - a)(b - x) Q
    def f(p):
        x = a + (b - a) * mp.sin(p) ** 2
        return 2 * N(x) / mp.sqrt(poly(q, x))
    return mp.quad(f, [0, mp.pi / 4, mp.pi / 2])
def roots(c): return mp.polyroots(c, maxsteps=400, extraprec=600)
def realroots(c): return sorted([mp.re(r) for r in roots(c) if abs(mp.im(r)) < mp.mpf(10) ** -200])
def pslq(vals): return mp.pslq(vals, maxcoeff=10 ** 12, maxsteps=10 ** 6)
def holds(rel, fresh):
    old = mp.mp.dps; mp.mp.dps = 620; vals = fresh(); mp.mp.dps = old
    r = abs(sum(a * v for a, v in zip(rel, vals))); print('     residual at 600 digits:', mp.nstr(r, 5))
    return r < mp.mpf(10) ** -580

I = {}
# ---- the cases' integrals ----
def C1(): return mp.quad(lambda s: 1 / (1 + s * s), [-mp.inf, 0, mp.inf])
def C2(): e = mp.mpf(3) / 5; return mp.quad(lambda t: 1 / (1 + e * mp.cos(t)) ** 2, [0, mp.pi, 2 * mp.pi])
def C3(): return mp.quad(lambda x: mp.sqrt(1 + 4 * x * x), [-1, 0, 1])
def C4(): return mp.quad(lambda p: mp.mpf(1) / 2 * mp.cos(p) ** 2, [-mp.pi / 2, 0, mp.pi / 2])   # x = sin p
def C5():
    k2 = mp.mpf(3) / 4
    return 2 * between([k2, 0, -(1 + k2), 0, 1], -1, 1, lambda x: 1 - k2 * x * x)
def C6(): return between([-1, 0, 0, 0, 1], -1, 1) / 2
def C7(): k2 = mp.mpf(9) / 25; return between([k2, 0, -(1 + k2), 0, 1], -1, 1)
def C8(): return 2 * between([-mp.mpf(1) / 2, 0, -1, 0, mp.mpf(3) / 2], -1, 1)
def C9():
    c = [-mp.mpf(2) / 3, -1, 0, mp.mpf(1) / 6]
    e3, e2, e1 = realroots(c)
    return 2 * between(c, e2, e1), (e1, e2, e3)
def C10():
    c = [-mp.mpf(1) / 3, 0, 0, 0, -1, 0, 1]
    rr = realroots(c); x1 = max(rr)
    return 2 * between(c, -x1, x1), x1
def C11():
    c = [-mp.mpf(2) / 5, 0, 0, -1, 0, mp.mpf(1) / 5]
    rr = realroots(c); a = max(r for r in rr if r < 0); b = min(r for r in rr if r > 0)
    return 2 * between(c, a, b), (a, b)

# ---- D1 ----
ok = True
v = C1(); print('C1 steady turn:', mp.nstr(v, 15), ' - pi:', mp.nstr(v - mp.pi, 3)); ok &= abs(v - mp.pi) < TOL
v = C2(); r = pslq([v, mp.pi]); print('C2 Kepler:', mp.nstr(v, 15), ' PSLQ [I, pi]:', r); ok &= r in ([32, -125], [-32, 125])
v = C3(); r = pslq([v, 1, mp.sqrt(5), mp.log(2 + mp.sqrt(5))]); print('C3 parabola:', mp.nstr(v, 15), ' PSLQ:', r)
ok &= r in ([2, 0, -2, -1], [-2, 0, 2, 1])
v = C4(); r = pslq([v, mp.pi]); print('C4 ellipse area:', mp.nstr(v, 15), ' PSLQ [I, pi]:', r); ok &= r in ([4, -1], [-4, 1])
V['D1'] = ok

# ---- D2 ----
ok = True
def elem(v): return [v, 1, mp.pi, 1 / mp.pi, mp.pi ** 2, mp.sqrt(2), mp.sqrt(3), mp.sqrt(5), mp.log(2), mp.log(3), mp.log(5)]
def check(name, v, closed, fresh_v, search=True):
    global ok
    gap = abs(v - closed); print(f'{name}: {mp.nstr(v, 15)}, closed form gap {mp.nstr(gap, 3)}')
    ok &= gap < TOL
    if search:
        rel = pslq(elem(v)); print('     elementary relation:', rel)
        if rel is not None and rel[0] != 0 and holds(rel, lambda: elem(fresh_v())): ok = False
check('C5 ellipse rim', C5(), 4 * mp.ellipe(mp.mpf(3) / 4), C5)
check('C6 lemniscate', C6(), mp.gamma(mp.mpf(1) / 4) ** 2 / (4 * mp.sqrt(2 * mp.pi)), C6, search=False)
check('C7 large swing', C7(), 2 * mp.ellipk(mp.mpf(9) / 25), C7)
check('C8 Duffing', C8(), 4 * mp.ellipk(mp.mpf(1) / 4) / mp.sqrt(2), C8)
v9, (e1, e2, e3) = C9(); m = (e1 - e2) / (e1 - e3)
check('C9 cubic oscillator', v9, 2 * mp.sqrt(mp.mpf(3) / 2) * 2 * mp.ellipk(m) / mp.sqrt(e1 - e3), lambda: C9()[0])
print('     roots', [mp.nstr(t, 8) for t in (e1, e2, e3)], ' m', mp.nstr(m, 10))
v10, x1 = C10(); u1 = x1 ** 2; b1 = -u1 / 2; a1s = u1 ** 2 + 3 - u1 ** 2 / 4
A = mp.sqrt((u1 - b1) ** 2 + a1s); B = mp.sqrt(b1 ** 2 + a1s); m10 = (u1 ** 2 - (A - B) ** 2) / (4 * A * B)
check('C10 even sextic oscillator', v10, 4 * mp.sqrt(3) * mp.ellipk(m10) / mp.sqrt(A * B), lambda: C10()[0])
print('     u1', mp.nstr(u1, 10), ' m', mp.nstr(m10, 10))
V['D2'] = ok

# ---- D3 ----
v11, (a, b) = C11()
def b11(v): return [v, 1, mp.pi, 1 / mp.pi, mp.pi ** 2, mp.sqrt(2), mp.sqrt(5), mp.log(2), mp.log(5), mp.gamma(mp.mpf(1) / 4) ** 2 / mp.pi ** 1.5]
rel = pslq(b11(v11)); print('C11 quintic oscillator:', mp.nstr(v11, 15), ' turning points', mp.nstr(a, 8), mp.nstr(b, 8), ' relation:', rel)
V['D3'] = not (rel is not None and rel[0] != 0 and holds(rel, lambda: b11(C11()[0])))

# ---- D4: the cut against the degree ----
kinds = {'C1': ('elem', True), 'C2': ('elem', True), 'C3': ('elem', False), 'C4': ('elem', True), 'C5': ('ell', True),
         'C6': ('ell', False), 'C7': ('ell', True), 'C8': ('ell', True), 'C9': ('ell', True), 'C10': ('ell', True), 'C11': ('hyp', True)}
miss = [c for c, (k, cut) in kinds.items() if (k != 'elem') != cut]
print('D4 cases the cut misplaces:', miss)
V['D4'] = V['D1'] and V['D2'] and V['D3'] and miss == ['C1', 'C2', 'C4', 'C6']
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
