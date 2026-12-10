"""RAP: the boost's weight on collider data (plans/rap-plan.md).

Usage: python3 -I runs/rap/rap.py DATA_DIR
DATA_DIR holds the five HEPData tables as YAML (sha256 in runs/rap/sha256.txt).
Part E is exact (sympy); part M reads the measurements.
"""
import sys, re, math, os
import sympy as sp
import yaml

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

# ---------------- E: exact ----------------
say('== E: exact (sympy)')
c = sp.symbols('c', real=True)
t = sp.symbols('t', positive=True)
hh = sp.symbols('h', positive=True)
eta = sp.symbols('eta', real=True)
h = (1 - c)/2; v = (1 + c)/2
e1a = sp.simplify(h + v - 1) == 0
e1b = sp.simplify(v/h - (1 + c)/(1 - c)) == 0
# 1/2 ln(v/h) = artanh c, checked by derivative and value at c=0 on (-1,1)
d = sp.simplify(sp.diff(sp.log(v/h)/2, c) - sp.diff(sp.atanh(c), c))
e1c = d == 0 and (sp.log(v/h)/2).subs(c, 0) == 0
ct = (1 - t**2)/(1 + t**2)
e1d = sp.simplify((v/h).subs(c, ct) - 1/t**2) == 0
say('E1 h+v=1:', e1a, '| v/h=(1+c)/(1-c):', e1b, '| 1/2 ln(v/h)=artanh c:', e1c, '| v/h = 1/t^2 (so eta = -ln t):', e1d)
etah = sp.log((1 - hh)/hh)/2
e2a = sp.simplify(sp.diff(etah, hh) + 1/(2*hh*(1 - hh))) == 0
e2b = sp.simplify(sp.diff(-sp.log(t), t) + 1/t) == 0
say('E2 d eta/dh = -1/(2hv):', e2a, '| d eta/dt = -1/t:', e2b)
# E3: three laws, density per unit eta relative to eta=0
# with t = exp(-eta): c = (1-t^2)/(1+t^2) = tanh(eta); theta = 2 arctan t
ce = sp.tanh(eta)
sph = sp.simplify(sp.diff(ce, eta) - sp.sech(eta)**2)
th = 2*sp.atan(sp.exp(-eta))
trn = sp.simplify((-sp.diff(th, eta)).rewrite(sp.exp) - sp.sech(eta).rewrite(sp.exp))
e3a = sp.simplify(ct.subs(t, sp.exp(-eta)) - sp.tanh(eta)).rewrite(sp.exp).simplify() == 0
# per unit t
e3b = sp.simplify(sp.diff(ct, t) + 4*t/(1 + t**2)**2) == 0
e3c = sp.simplify(sp.diff(2*sp.atan(t), t) - 2/(1 + t**2)) == 0
# per unit h: sphere flat (dc/dh = -2), turn dtheta/dh = 1/sqrt(hv)
hv = sp.symbols('theta', positive=True)
hth = sp.sin(hv/2)**2
e3d = sp.simplify(sp.diff(hth, hv)**2 - hth*(1 - hth)) == 0   # dh/dtheta = sqrt(hv)
say('E3 c(t=e^-eta)=tanh eta:', e3a, '| sphere per eta = sech^2:', sp.simplify(sph.rewrite(sp.exp)) == 0,
    '| turn per eta = sech:', sp.simplify(trn) == 0, '| per t: sphere 4t/(1+t^2)^2:', e3b, ', turn 2/(1+t^2):', e3c,
    '| turn per h: (dh/dtheta)^2 = hv:', e3d)
sig = sp.Rational(208, 82)
say('E4 sigma = 208/82 =', sig, '| rapidity 1/2 ln sigma =', f'{0.5*math.log(208/82):.6f}',
    '| |.-0.465| < 5e-4:', abs(0.5*math.log(208/82) - 0.465) < 5e-4)
E_ok = all([e1a, e1b, e1c, e1d, e2a, e2b, e3a, e3b, e3c, e3d, sig == sp.Rational(104, 41),
            abs(0.5*math.log(208/82) - 0.465) < 5e-4])
say('E: all hold:', E_ok)

# ---------------- M: measured ----------------
D = sys.argv[1]
def load(name, col=0):
    y = yaml.safe_load(open(os.path.join(D, name)))
    iv = y['independent_variables'][0]['values']
    dv = y['dependent_variables'][col]['values']
    xs, ys = [], []
    for a, b in zip(iv, dv):
        x = a['value'] if 'value' in a else (a['low'] + a['high'])/2
        val = b['value']
        if isinstance(val, str):
            val = float(re.match(r'\s*([-+0-9.eE]+)', val).group(1))
        xs.append(float(x)); ys.append(float(val))
    return xs, ys

def mean_where(xs, ys, f):
    sel = [y for x, y in zip(xs, ys) if f(x)]
    return sum(sel)/len(sel), len(sel)

laws = {'boost': lambda e: 1.0, 'turn': lambda e: 1/math.cosh(e), 'sphere': lambda e: 1/math.cosh(e)**2}
def fit(xs, ys):
    res = {}
    for k, f in laws.items():
        r = [math.log(y) - math.log(f(x)) for x, y in zip(xs, ys)]
        m = sum(r)/len(r)
        res[k] = math.sqrt(sum((q - m)**2 for q in r)/len(r))
    return res

say('\n== M1: which law on the plateau, |eta| <= 2')
K1 = False
pp = [('CMS 13 TeV', 'cms13.yaml', False), ('ALICE 5.02 TeV', 'alice502pp.yaml', False), ('CMS-TOTEM 8 TeV', 'cmstotem8.yaml', True)]
for lab, f, absx in pp:
    xs, ys = load(f)
    sel = [(x, y) for x, y in zip(xs, ys) if abs(x) <= 2.0 + 1e-9]
    r = fit([a for a, _ in sel], [b for _, b in sel])
    hi, nh = mean_where(xs, ys, lambda x: 1.6 - 1e-9 <= abs(x) <= 2.0 + 1e-9)
    lo, nl = mean_where(xs, ys, lambda x: abs(x) <= 0.4 + 1e-9)
    R = hi/lo
    best = min(r, key=r.get)
    ok = best == 'boost' and r['boost'] < 0.06 and r['turn'] > 0.25 and r['sphere'] > 0.5 and 0.95 <= R <= 1.25
    K1 |= not ok
    say(f'{lab}: {len(sel)} bins; RMS log residual boost {r["boost"]:.4f}, turn {r["turn"]:.4f}, sphere {r["sphere"]:.4f};'
        f' R = {hi:.3f}/{lo:.3f} = {R:.4f} ({nh}, {nl} bins); holds: {ok}')
say('K1 killed:', K1)

say('\n== M2: where the weight stops')
xs, ys = load('cmstotem8.yaml')
fw, nf = mean_where(xs, ys, lambda x: 5.3 - 1e-9 <= abs(x) <= 6.4 + 1e-9)
ce_, nc = mean_where(xs, ys, lambda x: abs(x) <= 0.5 + 1e-9)
r8 = fw/ce_
say(f'CMS-TOTEM 8 TeV: forward 5.3-6.4 mean {fw:.3f} ({nf} bins) / central |eta|<=0.5 {ce_:.3f} ({nc}) = {r8:.4f}')
say('   bins:', ', '.join(f'{x:.2f}:{y:.2f}' for x, y in zip(xs, ys)))
xs, ys = load('alice502pp.yaml')
fw2, nf2 = mean_where(xs, ys, lambda x: 4.0 - 1e-9 <= x <= 5.0 + 1e-9)
ce2, nc2 = mean_where(xs, ys, lambda x: abs(x) <= 0.5 + 1e-9)
r5 = fw2/ce2
say(f'ALICE 5.02 pp: 4.0-5.0 mean {fw2:.3f} ({nf2}) / |eta|<=0.5 {ce2:.3f} ({nc2}) = {r5:.4f}')
say('   bins:', ', '.join(f'{x:.3f}:{y:.3f}' for x, y in zip(xs, ys)))
K2 = r8 >= 0.9 or r5 >= 0.9
say('written expectation for CMS-TOTEM 0.5-0.75:', 0.5 <= r8 <= 0.75, '| K2 killed:', K2)

say('\n== M3: read against the beam (limiting fragmentation), Pb-Pb 0-5%')
mN = 0.9389
yb276 = math.log(2760/mN); yb502 = math.log(5020/mN)
say(f'y_beam 2.76: {yb276:.4f}; 5.02: {yb502:.4f}; sigma_beam ratio (5.02/2.76)^2 = {(5020/2760)**2:.4f}')
x1, y1 = load('pbpb276.yaml', 0)
x2, y2 = load('pbpb502.yaml', 0)
p1 = sorted(zip(x1, y1)); p2 = sorted(zip(x2, y2))
def interp(p, x):
    for (a, ya), (b, yb) in zip(p, p[1:]):
        if a <= x <= b:
            return ya + (yb - ya)*(x - a)/(b - a)
    return None
K3 = False
say('eta(5.02)  eta\'   eta(2.76)  dN(5.02)  dN(2.76)  ratio')
for x, y in p2:
    ep = x - yb502
    if ep <= -3.59 + 1e-9 and ep >= -4.5 - 1e-9:
        y_ = interp(p1, ep + yb276)
        if y_ is None: continue
        rr = y/y_
        K3 |= not (0.88 <= rr <= 1.12)
        say(f'{x:8.3f} {ep:7.3f} {ep + yb276:9.3f} {y:9.1f} {y_:9.1f} {rr:7.4f}')
m1 = interp(p1, 0.0) if interp(p1, 0.0) else None
m2 = interp(p2, 0.0)
# mid: mean over |eta|<=0.5
a1, _ = mean_where(x1, y1, lambda x: abs(x) <= 0.5 + 1e-9)
a2, _ = mean_where(x2, y2, lambda x: abs(x) <= 0.5 + 1e-9)
rm = a2/a1
K3 |= not (1.1 <= rm <= 1.35)
say(f'mid |eta|<=0.5: 5.02 {a2:.1f} / 2.76 {a1:.1f} = {rm:.4f} (window [1.1, 1.35])')
say('2.76 bins:', ', '.join(f'{x:.3f}:{y:.0f}' for x, y in p1))
say('5.02 bins:', ', '.join(f'{x:.3f}:{y:.0f}' for x, y in p2))
say('K3 killed:', K3)

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rap.txt'), 'w').write('\n'.join(out) + '\n')
