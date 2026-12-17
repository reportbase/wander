"""FPK: K of a Fabry-Perot cavity by two routes, width and contrast.
  python3 -I fpk.py exact  -> part E, in exact fractions (sympy)
  python3 -I fpk.py run    -> part D on the eight conventional spectra of Zenodo 17139355
Data in /tmp/fpk-cache/z (not committed)."""
import sys, os, hashlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import fin, R_from_C, R_from_fwhm, airy, routes

DIR = '/tmp/fpk-cache/z'
LENS = [1.3, 1.8, 2.3, 2.8, 3.3, 3.8, 4.3, 4.8]
MD5 = {'1.3mm': '8756df53ef287b5f8f73c4e4dc37b2cc', '1.8mm': 'bfd2dced6db0ef7863876cdad5dedb9c',
       '2.3mm': '83b46bdc2aee6fdb0aad1813eea137f3', '2.8mm': 'd48c84634844715b2ff819fb92ee510f',
       '3.3mm': '8dafb9fda71b684b1929c66f971f4766', '3.8mm': '726ebe0e79d8b6adbf4494b7d685fe72',
       '4.3mm': 'd40c20f5f6484293d3977e7a1e371b01', '4.8mm': '2e4c1e67be30554ed9b68f8e6870c184'}

def exact():
    import sympy as sp
    R, u = sp.symbols('R u', positive=True)
    g = (1 - R) / (1 + R)
    cosd = (1 - u**2) / (1 + u**2)
    T = (1 - R)**2 / (1 - 2*R*cosd + R**2)
    heat_ratio = (1 / (1 + (u/g)**2)) / (1 / (1 + u**2))
    print('E1 Airy minus heat ratio, simplified:', sp.simplify(T - heat_ratio))
    for Rv in [sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(9, 10), sp.Rational(99, 100)]:
        C = sp.simplify(T.subs({R: Rv, u: 0}) / sp.limit(T.subs(R, Rv), u, sp.oo))
        F = sp.pi*sp.sqrt(Rv)/(1 - Rv)
        print('E2 R=%s contrast %s = ((1+R)/(1-R))^2: %s;  1+(2F/pi)^2 = %s, ratio %.6f' % (
            Rv, C, sp.simplify(C - ((1+Rv)/(1-Rv))**2) == 0, sp.nsimplify(1 + (2*F/sp.pi)**2),
            float(C / (1 + (2*F/sp.pi)**2))))
        # half width in u: T = 1/2 at u_h; in the read's slope the step is gamma-scaled
        uh = sp.solve(sp.Eq(T.subs(R, Rv), sp.Rational(1, 2)), u)
        uh = [x for x in uh if x.is_positive][0]
        print('   half-height slope u_h = %s ; gamma = %s ; u_h/gamma = %s' % (sp.nsimplify(uh), g.subs(R, Rv),
              sp.nsimplify(sp.simplify(uh / g.subs(R, Rv)))))

def load(name):
    p = os.path.join(DIR, name + '.CSV')
    assert hashlib.md5(open(p, 'rb').read()).hexdigest() == MD5[name], name
    # some files are written without commas after the header's fields and carry NUL padding; the trace is the
    # lines after '[TRACE DATA]', wavelength and level, comma or tab apart
    txt = open(p, 'rb').read().replace(b'\x00', b'').decode('latin-1')
    body = txt.split('[TRACE DATA]', 1)[1].splitlines()[1:]
    d = np.array([[float(x) for x in l.replace('\t', ',').split(',')[:2]] for l in body
                  if l.strip() and l.replace('\t', ',').split(',')[0].strip()])
    return d[:, 0], d[:, 1]

def table(L, Rs):
    """blurred forward model: K by width and by contrast for each R, at length L (mm)."""
    fsr = 1096**2 / (2*L*1e6)
    fine = np.arange(1091, 1101, 0.0005); phi = 4*np.pi*L*1e6/fine
    s = 0.02/2.3548; ker = np.exp(-0.5*(np.arange(-0.06, 0.06+1e-9, 0.0005)/s)**2); ker /= ker.sum()
    kw, kc = [], []
    for R in Rs:
        tb = np.convolve(airy(phi, R), ker, 'same')[::20]
        a, b = routes(tb[10:-10], 0.01, fsr); kw.append(a); kc.append(b)
    return np.array(kw), np.array(kc)

def run():
    Rs = np.linspace(0.05, 0.97, 93)
    out = []
    for L in LENS:
        lam, y = load('%.1fmm' % L)
        fsr = 1096**2/(2*L*1e6)
        # keep the orders whose peak stands at least 100 times the trace's noise (the rms of the first and last 0.5 nm)
        noise = np.std(np.r_[y[:50], y[-50:]])
        ok = y > 0
        # floor: subtract the dark level, the median of the two 0.5 nm ends
        dark = np.median(np.r_[y[:50], y[-50:]])
        z = y - dark
        per = fsr/0.01; Kw, Kc = [], []
        top = z.max()
        for k in range(int(len(z)/per)):
            a, b = int(k*per), int((k+1)*per)
            if b >= len(z) - 1: break
            seg = z[a:b]
            if seg.max() < max(100*noise, 0.2*top): continue
            kw, kc = routes(z[max(0, a-int(per)):min(len(z), b+int(per))], 0.01, fsr)
            if np.isfinite(kw) and np.isfinite(kc) and seg.min() > 0: Kw.append(kw); Kc.append(kc)
        kw, kc = np.median(Kw), np.median(Kc)
        tw, tc = table(L, Rs)
        Rw = np.interp(kw, tw, Rs); Rc = np.interp(kc, tc, Rs)
        out.append((L, len(Kw), kw, kc, Rw, Rc))
        print('L %.1f mm  orders %2d  K width %6.2f  K contrast %6.2f  -> R by width %.3f  R by contrast %.3f' %
              (L, len(Kw), kw, kc, Rw, Rc))
    a = np.array(out)
    mc = np.median(a[:, 5]); mw = np.median(a[:, 4])
    print('median R by contrast %.3f, by width %.3f' % (mc, mw))
    print('D1 max |R_c - median R_c| = %.3f' % np.max(np.abs(a[:, 5] - mc)))
    print('D2 max |R_w - median R_c| = %.3f' % np.max(np.abs(a[:, 4] - mc)))
    print('D3 raw K_w < K_c at every length: %s' % bool(np.all(a[:, 2] < a[:, 3])))
    print('D4 raw K_w falls with L (Spearman):', round(float(np.corrcoef(np.argsort(np.argsort(a[:, 0])),
          np.argsort(np.argsort(a[:, 2])))[0, 1]), 3))

if __name__ == '__main__':
    {'exact': exact, 'run': run}[sys.argv[1]]()
