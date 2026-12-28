"""CST: physics' constants, sorted (plans/constants-plan.md). Every entry of the CODATA 2022 list is written by a formula, with h and never h-bar, from the inputs below;
the formula has to give the published number; and what it is made of, its units and the wholes its pi's are of are carried along with it.
The list: https://physics.nist.gov/cuu/Constants/Table/allascii.txt, kept beside this file.   Run: python3 -I runs/constants/sort.py
"""
import re, math, os
from fractions import Fraction as F
from collections import Counter
L = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'codata2022.txt')).read().split('-----\n')[-1].splitlines():
    if l.strip():
        n, v, u, unit = l[:60].strip(), l[60:85].strip(), l[85:110].strip(), l[110:].strip()
        exact = 'exact' in u; w = v.replace('...', '').replace(' ', ''); m = re.match(r'(-?[\d.]+)(e-?\d+)?$', w); d = len(m[1].split('.')[1]) if '.' in m[1] else 0
        L[n] = (float(w), (10.0 ** -d * float('1' + (m[2] or '')) if '...' in v else 0) if exact else float(u.replace(' ', '')), unit)
class Q:
    """A value with its units (powers of kg m s A K mol cd), what it is made of, and its pi's by the whole they are of."""
    def __init__(s, v, dim='', made=(), pis=None, h=0): s.v = v; s.dim = Counter({k: F(p) for k, p in (dim if isinstance(dim, dict) else dict((x.split('^') + ['1'])[:2] for x in dim.split())).items() if p}); s.made = frozenset(made); s.pis = {k: p for k, p in (pis or {}).items() if p}; s.h = F(h)
    def __mul__(s, o):
        o = o if isinstance(o, Q) else Q(o); add = lambda a, b: {k: a.get(k, 0) + b.get(k, 0) for k in {**a, **b}}
        return Q(s.v * o.v, add(s.dim, o.dim), s.made | o.made, add(s.pis, o.pis), s.h + o.h)
    __rmul__ = __mul__
    def __pow__(s, p): p = F(p); return Q(s.v ** float(p) if s.v > 0 else s.v ** int(p), {k: x * p for k, x in s.dim.items()}, s.made, {k: x * p for k, x in s.pis.items()}, s.h * p)
    def __truediv__(s, o): return s * (o if isinstance(o, Q) else Q(o)) ** -1
    def __rtruediv__(s, o): return Q(o) * s ** -1
val = lambda n: L[n][0]; pi = math.pi
join = lambda n, dim, h=0: Q(val(n), dim, {'join'}, None, h); pure = lambda n: Q(val(n), '', {'pure'}); agreed = lambda v, dim: Q(v, dim, {'agreed'}); thing = lambda n, dim: Q(val(n), dim, {'thing'})
# the wholes: one round, all directions, a bell's weight on a line squared, and what is left
ROUND = Q(2 * pi, '', (), {'round': 1}); ALL = Q(4 * pi, '', (), {'directions': 1}); BELL2 = Q(pi, '', (), {'bell': 1}); SUM4 = Q(pi ** 4 / 90, '', (), {'sum over all frequencies': 4})
J = 'kg m^2 s^-2'; c = join('speed of light in vacuum', 'm s^-1'); h = join('Planck constant', 'kg m^2 s^-1', 1); e = Q(val('elementary charge'), 'A s', {'e'}); k = join('Boltzmann constant', J + ' K^-1'); NA = join('Avogadro constant', 'mol^-1'); G = join('Newtonian constant of gravitation', 'm^3 kg^-1 s^-2')
al = pure('fine-structure constant'); Ry = thing('Rydberg constant', 'm^-1'); hb = h / ROUND; me = 2 * h * Ry / (c * al ** 2); me.h = F(0); mu = me / pure('electron relative atomic mass')
P = ['alpha particle', 'deuteron', 'electron', 'helion', 'neutron', 'proton', 'triton']; M = {p: pure(p + ' relative atomic mass') * mu for p in P}; M['electron'] = me; M['muon'] = me * pure('muon-electron mass ratio'); M['tau'] = Q(val('tau mass in u'), '', {'pure'}) * mu; SH = {'alpha': 'alpha particle'}
eps = e ** 2 / (2 * al * h * c); mu0 = 1 / (eps * c ** 2); a0 = hb / (me * c * al); Eh = al ** 2 * me * c ** 2; muB = e * hb / (2 * me); muN = e * hb / (2 * M['proton']); re_ = al * hb / (me * c)
MM = {p: pure(p + ' mag. mom. to nuclear magneton ratio') * muN for p in ['deuteron', 'neutron', 'proton', 'triton', 'shielded helion', 'shielded proton', 'helion']}
MM['electron'] = -1 * (Q(1 + val('electron mag. mom. anomaly'), '', {'pure'})) * muB; MM['muon'] = -1 * Q(1 + val('muon mag. mom. anomaly'), '', {'pure'}) * (e * hb / (2 * M['muon']))
T0, atm, bar = agreed(273.15, 'K'), agreed(101325, 'kg m^-1 s^-2'), agreed(1e5, 'kg m^-1 s^-2'); KJ9, RK9 = agreed(483597.9e9, 'kg^-1 m^-2 s^2 A'), agreed(25812.807, 'kg m^2 s^-3 A^-2'); KJ, RK = 2 * e / h, h / e ** 2; V9, O9 = KJ9 / KJ, RK / RK9
def root(g, a, b):
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
    return a
def bose(q): return Q(root(lambda x: x - q * (1 - math.exp(-x)), 1, 9), '', {'pure'})
def ST(p):
    x = (2 * BELL2 * mu * k * agreed(1, 'K') / h ** 2) ** F(3, 2) * k * agreed(1, 'K') / p; assert not +x.dim and not -x.dim; return Q(2.5 + math.log(x.v), '', x.made, x.pis, x.h)
EN = {'joule': Q(1, J, {'agreed'}), 'electron volt': e * agreed(1, 'kg m^2 s^-3 A^-1'), 'atomic mass unit': mu * c ** 2, 'hartree': Eh, 'hertz': h * agreed(1, 's^-1'), 'inverse meter': h * c * agreed(1, 'm^-1'), 'kelvin': k * agreed(1, 'K'), 'kilogram': agreed(1, 'kg') * c ** 2}
V1 = agreed(1, 'kg m^2 s^-3 A^-1'); eV = e * V1; MeV = 1e6 * eV; GeV = 1e9 * eV; diff = Q(M['neutron'].v - M['proton'].v, 'kg', {'thing', 'pure', 'join'})
T = {'Angstrom star': 'm', 'Copper x unit': 'm', 'Molybdenum x unit': 'm', 'lattice parameter of silicon': 'm', 'hyperfine transition frequency of Cs-133': 's^-1', 'alpha particle rms charge radius': 'm', 'deuteron rms charge radius': 'm', 'proton rms charge radius': 'm'}
X = {n: thing(n, d) for n, d in T.items()}
X.update({n: pure(n) for n in ['electron mag. mom. anomaly', 'muon mag. mom. anomaly', 'fine-structure constant', 'weak mixing angle', 'W to Z mass ratio', 'helion shielding shift', 'shielding difference of d and p in HD', 'shielding difference of t and p in HT']})
asi = X['lattice parameter of silicon']; au = {'1st hyperpolarizability': e ** 3 * a0 ** 3 / Eh ** 2, '2nd hyperpolarizability': e ** 4 * a0 ** 4 / Eh ** 3, 'action': hb, 'charge': e, 'charge density': e / a0 ** 3, 'current': e * Eh / hb, 'electric dipole mom.': e * a0, 'electric field': Eh / (e * a0), 'electric field gradient': Eh / (e * a0 ** 2), 'electric polarizability': e ** 2 * a0 ** 2 / Eh, 'electric potential': Eh / e, 'electric quadrupole mom.': e * a0 ** 2, 'energy': Eh, 'force': Eh / a0, 'length': a0, 'mag. dipole mom.': 2 * muB, 'mag. flux density': hb / (e * a0 ** 2), 'magnetizability': e ** 2 * a0 ** 2 / me, 'mass': me, 'momentum': hb / a0, 'permittivity': ALL * eps, 'time': hb / Eh, 'velocity': al * c}
X.update({'atomic unit of ' + n: q for n, q in au.items()})
nat = {'action': hb, 'action in eV s': hb / e, 'energy': me * c ** 2, 'energy in MeV': me * c ** 2 / MeV, 'length': hb / (me * c), 'mass': me, 'momentum': me * c, 'momentum in MeV/c': me * c ** 2 / MeV, 'time': hb / (me * c ** 2), 'velocity': c}; X.update({'natural unit of ' + n: q for n, q in nat.items()})
X.update({'atomic mass constant': mu, 'unified atomic mass unit': mu, 'Avogadro constant': NA, 'Bohr magneton': muB, 'Bohr magneton in eV/T': muB / e, 'Bohr magneton in Hz/T': muB / h, 'Bohr magneton in inverse meter per tesla': muB / (h * c), 'Bohr magneton in K/T': muB / k, 'nuclear magneton': muN, 'nuclear magneton in eV/T': muN / e, 'nuclear magneton in MHz/T': muN / h * 1e-6, 'nuclear magneton in inverse meter per tesla': muN / (h * c), 'nuclear magneton in K/T': muN / k, 'Bohr radius': a0, 'Boltzmann constant': k, 'Boltzmann constant in eV/K': k / e, 'Boltzmann constant in Hz/K': k / h, 'Boltzmann constant in inverse meter per kelvin': k / (h * c), 'characteristic impedance of vacuum': mu0 * c, 'classical electron radius': re_, 'conductance quantum': 2 * e ** 2 / h, 'inverse of conductance quantum': h / (2 * e ** 2),
 'conventional value of ampere-90': V9 / O9, 'conventional value of coulomb-90': V9 / O9, 'conventional value of farad-90': 1 / O9, 'conventional value of henry-90': O9, 'conventional value of ohm-90': O9, 'conventional value of volt-90': V9, 'conventional value of watt-90': V9 ** 2 / O9, 'conventional value of Josephson constant': KJ9, 'conventional value of von Klitzing constant': RK9,
 'electron charge to mass quotient': -1 * e / me, 'proton charge to mass quotient': e / M['proton'], 'electron volt': eV, 'elementary charge': e, 'elementary charge over h-bar': e / hb, 'Faraday constant': NA * e, 'first radiation constant': 2 * h * c ** 2 * ALL / 4, 'first radiation constant for spectral radiance': 2 * h * c ** 2, 'second radiation constant': h * c / k, 'Hartree energy': Eh, 'Hartree energy in eV': Eh / e, 'inverse fine-structure constant': 1 / al, 'Josephson constant': KJ, 'von Klitzing constant': RK, 'mag. flux quantum': 1 / KJ, 'lattice spacing of ideal Si (220)': asi / 8 ** .5, 'Loschmidt constant (273.15 K, 100 kPa)': bar / (k * T0), 'Loschmidt constant (273.15 K, 101.325 kPa)': atm / (k * T0), 'luminous efficacy': agreed(683, 'cd kg^-1 m^-2 s^3'), 'molar gas constant': NA * k, 'molar mass constant': NA * mu, 'molar mass of carbon-12': 12 * NA * mu, 'molar Planck constant': NA * h, 'molar volume of ideal gas (273.15 K, 100 kPa)': NA * k * T0 / bar, 'molar volume of ideal gas (273.15 K, 101.325 kPa)': NA * k * T0 / atm, 'molar volume of silicon': NA * asi ** 3 / 8,
 'neutron-proton mass difference': diff, 'neutron-proton mass difference in u': diff / mu, 'neutron-proton mass difference energy equivalent': diff * c ** 2, 'neutron-proton mass difference energy equivalent in MeV': diff * c ** 2 / MeV, 'Newtonian constant of gravitation': G, 'Newtonian constant of gravitation over h-bar c': G / (hb * c ** 5) * GeV ** 2, 'Fermi coupling constant': Q(val('Fermi coupling constant'), '', {'thing'}), 'Planck constant': h, 'Planck constant in eV/Hz': h / e, 'Planck length': (hb * G / c ** 3) ** F(1, 2), 'Planck mass': (hb * c / G) ** F(1, 2), 'Planck mass energy equivalent in GeV': (hb * c / G) ** F(1, 2) * c ** 2 / GeV, 'Planck temperature': (hb * c ** 5 / G) ** F(1, 2) / k, 'Planck time': (hb * G / c ** 5) ** F(1, 2), 'proton mag. shielding correction': pure('proton mag. shielding correction'), 'quantum of circulation': h / (2 * me), 'quantum of circulation times 2': h / me, 'reduced Planck constant': hb, 'reduced Planck constant in eV s': hb / e, 'reduced Planck constant times c in MeV fm': hb * c / MeV * 1e15,
 'Rydberg constant': Ry, 'Rydberg constant times c in Hz': Ry * c, 'Rydberg constant times hc in J': Ry * h * c, 'Rydberg constant times hc in eV': Ry * h * c / e, 'Sackur-Tetrode constant (1 K, 100 kPa)': ST(bar), 'Sackur-Tetrode constant (1 K, 101.325 kPa)': ST(atm), 'speed of light in vacuum': c, 'standard acceleration of gravity': agreed(9.80665, 'm s^-2'), 'standard atmosphere': atm, 'standard-state pressure': bar, 'Stefan-Boltzmann constant': ALL / 4 * 2 * 6 * SUM4 * k ** 4 / (h ** 3 * c ** 2), 'Thomson cross section': ALL * re_ ** 2 * Q(2 / 3), 'vacuum electric permittivity': eps, 'vacuum mag. permeability': mu0, 'Wien frequency displacement law constant': bose(3) * k / h, 'Wien wavelength displacement law constant': h * c / k / bose(5)})
def formula(n):
    if n in X: return X[n]
    if m := re.match(r'(.+?)-(.+) relationship$', n):
        a, b = EN[m[1]], EN[m[2]]; q = a / b
        for u, d in (('electron volt', None), ('atomic mass unit', None), ('hartree', None)):
            if m[2] == u: return q
        return q * {'joule': agreed(1, J), 'hertz': agreed(1, 's^-1'), 'inverse meter': agreed(1, 'm^-1'), 'kelvin': agreed(1, 'K'), 'kilogram': agreed(1, 'kg')}[m[2]]
    if n == 'tau energy equivalent': return M['tau'] * c ** 2 / MeV  # printed in MeV, its name not saying so
    if m := re.match(r'(.+?)(?: mass| constant)? energy equivalent(?: in (MeV))?$', n): q = (mu if m[1] == 'atomic mass' or m[1] == 'atomic mass constant' else M[m[1]]) * c ** 2; return q / MeV if m[2] else q
    if m := re.match(r'(.+) mass in u$', n): return M[m[1]] / mu
    if m := re.match(r'(.+) relative atomic mass$', n): return M[m[1]] / mu
    if m := re.match(r'(.+) molar mass$', n): return NA * M[m[1]]
    if m := re.match(r'(.+?)(?: to |-)(.+) mass ratio$', n): return M[SH.get(m[1], m[1])] / M[SH.get(m[2], m[2])]
    if m := re.match(r'(.+) mag\. mom\. to (Bohr|nuclear) magneton ratio$', n): return MM[m[1]] / (muB if m[2] == 'Bohr' else muN)
    if m := re.match(r'(.+?)(?: to |-)(.+) mag\. mom\. ratio$', n): return MM[m[1]] / MM[m[2]]
    if m := re.match(r'(.+) mag\. mom\.$', n): return MM[m[1]]
    if m := re.match(r'(.+) g factor$', n): return MM[m[1]] / (muB if m[1] == 'electron' else e * hb / (2 * M['muon']) if m[1] == 'muon' else muN) * (1 if m[1] == 'deuteron' else 2)
    if m := re.match(r'(.+) gyromag\. ratio( in MHz/T)?$', n): q = 2 * MM[m[1]] / hb; q = q if q.v > 0 else -1 * q; return q / ROUND * 1e-6 if m[2] else q
    if m := re.match(r'(reduced )?(.*?) ?Compton wavelength$', n): return (hb if m[1] else h) / (M[m[2] or 'electron'] * c)
    if m := re.match(r'(.+) mass$', n): return M[m[1]]
UN = {'J': J, 'N': 'kg m s^-2', 'W': 'kg m^2 s^-3', 'C': 'A s', 'V': 'kg m^2 s^-3 A^-1', 'T': 'kg s^-2 A^-1', 'Hz': 's^-1', 'Pa': 'kg m^-1 s^-2', 'F': 'kg^-1 m^-2 s^4 A^2', 'ohm': 'kg m^2 s^-3 A^-2', 'S': 'kg^-1 m^-2 s^3 A^2', 'H': 'kg m^2 s^-2 A^-2', 'Wb': 'kg m^2 s^-2 A^-1', 'lm': 'cd', 'sr': '', 'MHz': 's^-1'}
own = ('eV', 'GeV', 'u', 'E_h'); mismatch = []; worst = []; rows = []
for n, (v, u, unit) in L.items():
    q = formula(n); assert q, n; off = abs(q.v - v); ok = off <= 3 * u + 1e-15 * abs(v) if u else off <= 1e-12 * abs(v); worst.append((off / u if u else 0, n)); assert ok, (n, q.v, v, u)
    if unit and not any(w in unit for w in own):
        d = Q(1)
        for t in unit.split(): b, _, p = t.partition('^'); d = d * Q(1, UN.get(b, b)) ** int(p or 1)
        if {a: p for a, p in d.dim.items() if p} != q.dim and not n.startswith('conventional value of'): mismatch.append((n, unit, dict(q.dim)))
    if not unit and q.dim: mismatch.append((n, 'none', dict(q.dim)))
    kind = 'pure number' if not unit else "a thing's" if 'thing' in q.made else 'e alone' if 'e' in q.made and n not in ('electron volt',) and q.made <= {'e', 'agreed'} else 'agreed' if q.made <= {'agreed'} else 'a join'
    rows.append((n, kind, q, unit))
print(f'{len(L)} entries, every one given back by its formula; the farthest off by {max(worst)[0]:.1f} of its printed uncertainty: {max(worst)[1]}')
print('units printed and units worked out differ in:', mismatch or 'none')
print('\n1. DOES ITS NUMBER TURN ON THE UNITS'); K = Counter(r[1] for r in rows)
for a, b in K.most_common(): print(f'   {a:12s} {b:4d}')
print('   joins with e in them and no thing named:', sum(1 for r in rows if 'e' in r[2].made and 'thing' not in r[2].made and r[3])); print('   pure, with an agreed amount inside:', [r[0] for r in rows if r[1] == 'pure number' and 'agreed' in r[2].made])
byv = {}
for n, (v, u, unit) in L.items(): byv.setdefault(v, []).append((n, unit))
tw = [x for x in byv.values() if any(a[1] for a in x) and any(not a[1] for a in x)]; print(f'   one number printed twice, once with a unit and once with none: {len(tw)}, as', tw[0])
net = lambda q: sum(q.pis.values()); 
print("\n2. DOES IT CARRY A PI (with h)"); W = Counter(tuple(sorted(r[2].pis)) for r in rows)
for a, b in W.most_common(): print(f'   {" and ".join(a) or "none":52s} {b:4d}')
for kd in K: print(f'   of {kd}: {sum(1 for r in rows if r[1] == kd and r[2].pis)} of {K[kd]}')
left = [r for r in rows if set(r[2].pis) - {'round', 'directions'}]; print('   with a pi left when the round and the directions are taken out (the strict break):'); [print('     ', r[0], {a: str(b) for a, b in r[2].pis.items()}) for r in left]
print('\n3. IN ROUNDS OR IN RADIANS: the power of pi with h, and with h-bar, a mass, the Rydberg constant and the fine-structure constant being given'); H = [(r[0], net(r[2]), net(r[2]) + r[2].h) for r in rows if r[1] != 'pure number' or r[2].pis]
print(f'   none with h, some with h-bar: {sum(1 for x in H if not x[1] and x[2])}; some with h, none with h-bar: {sum(1 for x in H if x[1] and not x[2])}; some with both: {sum(1 for x in H if x[1] and x[2])}; none with either: {sum(1 for x in rows) - sum(1 for x in H if x[1] or x[2])}'); print('   some with both:', '; '.join(f'{a} {b}, {d}' for a, b, d in H if b and d))
print('\n4. ONE CONSTANT TWICE: the ratio, over pi')
for a, b in (('Planck constant', 'reduced Planck constant'), ('Compton wavelength', 'reduced Compton wavelength'), ('muon Compton wavelength', 'reduced muon Compton wavelength'), ('neutron Compton wavelength', 'reduced neutron Compton wavelength'), ('proton Compton wavelength', 'reduced proton Compton wavelength'), ('tau Compton wavelength', 'reduced tau Compton wavelength'), ('first radiation constant', 'first radiation constant for spectral radiance')): print(f'   {a} / {b}: {val(a) / val(b) / pi:.10f}')
for p in ('electron', 'neutron', 'proton', 'shielded helion', 'shielded proton'): print(f'   {p} gyromag. ratio / in cycles: {val(p + " gyromag. ratio") / val(p + " gyromag. ratio in MHz/T") / 1e6 / pi:.10f}')
print('\n5. THE NUMBER THAT IS 4 PI WITH NONE IN ITS FORMULA'); m = val('vacuum mag. permeability'); print(f'   vacuum mag. permeability / (4 pi 1e-7) - 1 = {m / (4e-7 * pi) - 1:.2e}, its uncertainty {L["vacuum mag. permeability"][1] / m:.1e}')
print('\nEVERY ENTRY')
for n, kd, q, unit in rows: print(f'   {n:60s} {kd:12s} {", ".join(f"{a} {b}" for a, b in q.pis.items()) or "-"}')
