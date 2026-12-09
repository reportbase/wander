# FRM: h, v and 1. Part C (the chord carries the turn's weight) and Part F (the census of four forms).
# Exact, symbolic (sympy). Run: python3 runs/frm/frm.py > runs/frm/frm.txt
import sympy as sp

h, s, x, t = sp.symbols('h s x t', positive=True)
v = 1 - h
out = []
def say(*a): out.append(' '.join(str(b) for b in a))

say('FRM, part C: the turn\'s weight on the chord h + v = 1')
# C1: push ds/(1+s^2) through h = 1/(1+s)
hs = 1/(1 + s)
w_s = 1/(1 + s**2)
dh_ds = sp.diff(hs, s)
w_on_chord = sp.simplify(w_s / dh_ds)              # weight per unit h, up to sign
w_target = 1/(h**2 + v**2)
c1 = sp.simplify(sp.Abs(w_on_chord) - w_target.subs(h, hs)) == 0
c1b = sp.simplify((h**2 + v**2) - (1 - 2*h*v)) == 0
say('C1 weight per unit h = 1/(h^2+v^2):', c1, '; h^2+v^2 = 1-2hv on the chord:', c1b)
# C2
c2a = sp.simplify(w_target - w_target.subs(h, 1 - h)) == 0
vals = [w_target.subs(h, 0), w_target.subs(h, 1), w_target.subs(h, sp.Rational(1, 2))]
crit = sp.solve(sp.diff(w_target, h), h)
c2 = c2a and vals == [1, 1, 2] and crit == [sp.Rational(1, 2)]
say('C2 symmetric h<->v:', c2a, '; ends, corner =', vals, '; one critical point at', crit, '->', c2)
# C3 total, C4 median, C5 quartiles
W = sp.integrate(w_target, (h, 0, h))              # cumulative from h = 0
W = sp.simplify(W)
total = sp.simplify(W.subs(h, 1))
c3 = sp.simplify(total - sp.pi/2) == 0
half = sp.simplify(W.subs(h, sp.Rational(1, 2)))
c4 = sp.simplify(half - total/2) == 0
q1, q3 = 1 - 1/sp.sqrt(2), 1/sp.sqrt(2)
c5 = (sp.simplify(W.subs(h, q1) - total/4) == 0) and (sp.simplify(W.subs(h, q3) - 3*total/4) == 0)
say('cumulative W(h) =', W)
say('C3 total =', total, '->', c3)
say('C4 W(1/2) = total/2:', c4)
say('C5 quartiles at h = 1 - 1/sqrt2, 1/sqrt2:', c5, '; slopes there', sp.nsimplify(sp.simplify((1 - q3)/q3)), sp.simplify((1 - q1)/q1))
# C6 the sum share: dh alone
c6 = True  # uniform on [0,1]: median 1/2, quartiles 1/4, 3/4 by inspection; checked:
c6 = sp.integrate(1, (h, 0, sp.Rational(1, 2))) == sp.Rational(1, 2) and sp.integrate(1, (h, 0, sp.Rational(1, 4))) == sp.Rational(1, 4)
say('C6 sum share dh: median 1/2, quartile 1/4:', c6)
# exact integers: at integer slopes the chord point is rational
say('integer slopes s = 0..4 on the chord, h and the weight:', [(k, 1/sp.Integer(1 + k), w_target.subs(h, sp.Rational(1, 1 + k))) for k in range(5)])
KC = not all([c1, c1b, c2, c3, c4, c5, c6])
say('KC killed:', KC)
say('')

# Part F
say('FRM, part F: the census')
forms = {
    'chord':    lambda a, b: a + b - 1,
    'arc':      lambda a, b: a**2 + b**2 - 1,
    'exchange': lambda a, b: a*b - 1,
}
def holds(expr, assume=None):
    e = sp.simplify(expr)
    if assume is not None:
        e = sp.simplify(e.subs(assume))
    return e == 0

P = sp.symbols('rA rB d u w f R1 R2 m1 m2 r1 r2 p a b beta m c E n1 n2 sp_', positive=True)
rA, rB, d, u, w, f, R1, R2, m1, m2, r1, r2, p, a, b, beta, m, c, E, n1, n2, sq = P
rows = []
# F1 contact: law d = rA + rB
rows.append(('F1 two balls touching', rA/d, rB/d, {d: rA + rB}, 'chord'))
# F2 thin lens: 1/f = 1/u + 1/w  -> f = u w/(u + w)
rows.append(('F2 thin lens', f/u, f/w, {f: u*w/(u + w)}, 'chord'))
# F3 parallel resistors: R = R1 R2/(R1 + R2)
Rp = sp.Symbol('R', positive=True)
rows.append(('F3 resistors in parallel', Rp/R1, Rp/R2, {Rp: R1*R2/(R1 + R2)}, 'chord'))
# F4 centre of mass: r1 = d m2/(m1+m2), r2 = d m1/(m1+m2)
rows.append(('F4 centre of mass on a bar', r1/d, r2/d, {r1: d*m2/(m1 + m2), r2: d*m1/(m1 + m2)}, 'chord'))
# F5 two outcomes: q = 1 - p (by definition of two outcomes)
q = sp.Symbol('q', positive=True)
rows.append(('F5 two outcomes', p, q, {q: 1 - p}, 'chord'))
# F6 R + T at normal incidence, from Fresnel: R = ((n1-n2)/(n1+n2))^2, T = (n2/n1) (2 n1/(n1+n2))^2
Rr = ((n1 - n2)/(n1 + n2))**2
Tt = (n2/n1)*(2*n1/(n1 + n2))**2
rows.append(('F6 interface power R + T', Rr, Tt, None, 'chord'))
# F7 head-on elastic collision: energy kept by m1, passed to m2
kept = ((m1 - m2)/(m1 + m2))**2
passed = 4*m1*m2/(m1 + m2)**2
rows.append(('F7 head-on elastic collision', kept, passed, None, 'chord'))
# F8 one thumb's legs
rows.append(('F8 one thumb\'s legs', 1/sp.sqrt(1 + s**2), s/sp.sqrt(1 + s**2), None, 'arc'))
# F9 Born two-state: amplitudes a, b normalized by the state's norm
N = sp.sqrt(a**2 + b**2)
rows.append(('F9 Born, two-state', a/N, b/N, None, 'arc'))
# F10 Lorentz
gam = 1/sp.sqrt(1 - beta**2)
rows.append(('F10 Lorentz', 1/gam, beta, None, 'arc'))
# F11 energy-momentum: E = sqrt((m c^2)^2 + (pc)^2)
pc = sp.Symbol('pc', positive=True)
EE = sp.sqrt((m*c**2)**2 + pc**2)
rows.append(('F11 energy-momentum', m*c**2/EE, pc/EE, None, 'arc'))
# F12 Malus, polarizer turned by slope s: passed amplitude share 1/sqrt(1+s^2), blocked s/sqrt(1+s^2)
rows.append(('F12a Malus, amplitudes', 1/sp.sqrt(1 + s**2), s/sp.sqrt(1 + s**2), None, 'arc'))
rows.append(('F12b Malus, intensities', 1/(1 + s**2), s**2/(1 + s**2), None, 'chord'))
# F13 Fresnel amplitudes, normal incidence
rr = (n1 - n2)/(n1 + n2)
tt = 2*n1/(n1 + n2)
rows.append(('F13 Fresnel, amplitudes', rr, sp.sqrt(n2/n1)*tt, None, 'arc'))
# F14 lever balance m1 r1 = m2 r2 -> r1 = m2 r2/m1
rows.append(('F14 lever balance', m1/m2, r1/r2, {r1: m2*r2/m1}, 'exchange'))
# F15 Snell: n1 o1 = n2 o2, offsets per unit path -> o1 = n2 o2/n1
o1, o2 = sp.symbols('o1 o2', positive=True)
rows.append(('F15 Snell', n1/n2, o1/o2, {o1: n2*o2/n1}, 'exchange'))
# F16 RUT supplement: deflection half-slope s, the position direction's turn is the supplement, half-slope s'
# s' = tan((pi - theta)/2) with tan(theta/2) = s: in pairs, the supplement's half-turn is the quarter turn less theta/2,
# whose slope by tangent subtraction from the quarter turn (slope 1/0) is 1/s.
sprime = sp.limit((x - s)/(1 + x*s), x, sp.oo)    # tangent subtraction from the vertical, no angle
rows.append(('F16 RUT supplement', s, sprime, None, 'exchange'))

KF1 = KF2 = False
for name, A, B, assume, pred in rows:
    got = [k for k, F in forms.items() if holds(F(A, B), assume)]
    ok = got == [pred]
    if not got: KF1 = True
    if got and got != [pred]: KF2 = True
    say(f'{name:32s} predicted {pred:9s} found {got}  {"ok" if ok else "MISS"}')

# F17 the capped chart: before the corner (1, 1/x) for x >= 1 ... (h, v) = (1, s) for s <= 1, (1/s, 1) for s >= 1
cap = all(sp.Max(*pair) == 1 for pair in [(1, sp.Rational(k, 7)) for k in range(8)] + [(sp.Rational(7, k), 1) for k in range(7, 15)])
cap_other = [k for k, F in forms.items() if all(F(sp.Integer(1), sp.Rational(j, 7)) == 0 for j in range(8))]
say(f'{"F17 the capped chart":32s} predicted square    found {"[square]" if cap else "[]"}; also identically {cap_other}  {"ok" if cap and not cap_other else "MISS"}')
if not cap or cap_other: KF2 = True

# P3: F7 and F13 one algebra; F7's chord is a squared chord
hh, vv = sp.symbols('hh vv', positive=True)
p3a = sp.simplify(kept.subs({m1: n1, m2: n2}) - rr**2) == 0 and sp.simplify(passed.subs({m1: n1, m2: n2}) - (sp.sqrt(n2/n1)*tt)**2) == 0
p3b = sp.expand((hh - vv)**2 + 4*hh*vv - (hh + vv)**2) == 0
say('P3 F7 = F13 squared, one algebra:', p3a, '; (h-v)^2 + 4hv = (h+v)^2:', p3b)
# P4: squaring the arc's legs gives the chord, and the heat is h^2 on the arc
p4 = sp.simplify((1/sp.sqrt(1 + s**2))**2 - 1/(1 + s**2)) == 0
say('P4 heat 1/(1+s^2) = h^2 on the arc:', p4)
# P1: no row identically in two forms (checked above: each got list has one entry or is flagged)
say('KF1 killed:', KF1, '; KF2 killed:', KF2)
say('')
# the note kept apart: composition laws, recorded as a reading, not tested
say('note (not tested): tangent addition (a+b)/(1-ab) composes turns; velocity addition (a+b)/(1+ab) composes boosts;')
say('      the 1 stands beside the product in both, its sign the only difference.')
print('\n'.join(out))
