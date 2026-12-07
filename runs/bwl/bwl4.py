"""BWL run 4 (plans/bwl-plan.md): the same pair on nuclear spins.

Run from the repository's root, with the arXiv sources of quant-ph/0305054, quant-ph/0509139 and 0710.5804 unpacked
elsewhere (they are not committed; the figures' hashes are checked here and recorded in the plan), and Ghostscript on
the path:

  python3 -I runs/bwl/bwl4.py <0305054 Fig1.ps> <0509139 fig6.eps> <0509139 fig7.eps> <0710.5804 4.eps> \
      > runs/bwl/bwl-run4.txt

Counted (the plan's rules and the set-up written before any number was read): Du et al. 2003, Fig. 3, the phase of a
mixture of purity r carried round a lune of solid angle 180, 240 and 300 degrees; Ghosh and Kumar, Fig. 6, the
fringe's shift for lunes of 60, 90 and 120 degrees, and Fig. 7, its visibility for 120, 180 and 360 degrees; Du et al.
2007, Fig. 4, Sjoqvist's phase (the red circles) against r on cones tilted pi/6 and pi/4, and against the tilt
theta_s at r = 1/3 and 2/3. All by NMR.

  B6: on each source, chi2 of the differences over their errors has p > 0.001, and one straight line of measured
      against predicted has slope 1 and intercept 0 within 3 standard errors; killed on a source if either fails.
      The prediction is the pair in the writer's form, Phi = atan2(-s r sin h, cos h) with h = Omega/2
      (pi (1 - cos theta_s) on the cone), a fringe slope r times the pure loop's (R793); its sign s and branch from
      the series' own drawn curve. A measured phase is taken on the turn nearest its prediction.
  B7: over Ghosh and Kumar's visibilities, chi2 has p > 0.001, the prediction v0 sqrt(cos^2 h + r^2 sin^2 h) with
      v0 = 1 as the curves are drawn; and at Omega = 180 degrees v/v0 equals r within 3 errors at every point.
  B8: in each series with a point at r = 1, that point's phase Phi1 stands for the loop as run and the others are
      predicted as the pair on it, arg(cos Phi1 + i r sin Phi1), Phi1's error carried in; on each source chi2 over
      the others has p > 0.001.
  B9: where a series stands at a quarter turn as set (Omega = 180 degrees; theta_s = 60 degrees), each phase stands a
      quarter turn from zero on the side its curve draws, within 3 errors.

Errors. No figure draws bars. Du et al. 2007 state +-3 degrees; the others take half the smallest tick (HOL's rule):
5 degrees for Du et al. 2003's phases and Ghosh and Kumar's shifts, 0.05 and 0.1 for the visibilities. The settings
carry none.

The figures are vector drawings, turned into PDF by Ghostscript and read with pdfplumber. Du et al. 2003 (CorelDRAW):
one panel drawn turned a quarter, its tick labels and legend outlines, so its axes are set from the ticks with the
labels' values read from the picture (-180 to -90 degrees across, every 10; r 0 to 1 down, every 0.1) and the legend
read as circles 180, squares 240, diamonds 300; each marker a white-filled shape with a stroked outline, its centre
the point; the theory curves polylines of straight segments. Ghosh and Kumar (Bruker): each point a stroke of no
length with a round cap; each curve a polyline; the axes from text labels on ticks. Du et al. 2007 (MATLAB): each red
circle a stroked outline, its centre the point; each curve a polyline of 13 vertices; the axes from text labels on
ticks. By the set-up, Du et al. 2003's r is taken as the figure places each point (the text's cos(n pi/12) runs to
-0.97 and cannot be given to points that lie between 0.13 and 1), Ghosh and Kumar's likewise (not every alpha is
stated), and Du et al. 2007's settings as set (theta_s = 7.5 k degrees, r = k/12; the upper panels' r = 1/3 and
2/3 as their titles give them).

Reported, not counted: the places against the settings, the curves read back, chi2 by series, each line on its own
scatter, the phases where the two phase factors are one, B8's form put to run 3's figure (its points file), and
Klepp et al. 2005's eight phases from its text. Found in reading, and reported: Du et al. 2007's two upper panels
draw the curve of the other title's r (each panel's curve read back at its own title's r misses by about 11 degrees
r.m.s., at the other's by hundredths), so B6 there is also given with the two r exchanged, beside the four settings
the figure measures twice (theta_s = 30 and 45 degrees at r = 1/3 and 2/3, once above and once below).
"""
import sys, os, json, hashlib, math, subprocess, tempfile
from collections import defaultdict
import numpy as np
from scipy import stats
import pdfplumber

DU03, GK6, GK7, DU07 = sys.argv[1:5]
EXPECT = {
    DU03: '7d32a1ba63898191d4b937b958105cc47f79e331412cdc1a96d83fa42d45ab96',
    GK6: 'ecf122cbad12c9022518b9a75d47d30b1eb8d16ba524fce20a130a0fff58ec76',
    GK7: '98b9ada842826ba1e4e4b25bc3086bf57b279a1ac19d2b2e98d2a8d1e19dcd28',
    DU07: '166ede4d85fb9e2e460d7413145de7a9cc8f5c955df7ff29c722057f8887eb34',
}
HERE = os.path.dirname(os.path.abspath(__file__))
RUN3 = os.path.join(HERE, 'ericsson2005-fig3-points.json')
OUT = os.path.join(HERE, 'bwl4-points.json')


def sha256(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def fp(p):
    if p >= 0.001:
        return f'{p:.3f}'
    m, e = f'{p:.1e}'.split('e')
    return f'{m}e{int(e)}'


print('BWL run 4: the same pair on nuclear spins (Du et al. 2003; Ghosh and Kumar; Du et al. 2007)')
for p, want in EXPECT.items():
    got = sha256(p)
    print(f'  {os.path.basename(p)}: sha256 {got} ({"as recorded" if got == want else "DIFFERS from " + want})')
    assert got == want
gsv = subprocess.run(['gs', '--version'], capture_output=True, text=True).stdout.strip()
print(f'  Ghostscript {gsv}, pdfplumber {pdfplumber.__version__}, numpy {np.__version__}, '
      f'scipy {__import__("scipy").__version__}')
TMP = tempfile.mkdtemp(prefix='bwl4-')


def page(path, name):
    pdf = os.path.join(TMP, name + '.pdf')
    subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-dEPSCrop', '-sDEVICE=pdfwrite', '-o', pdf, path],
                   check=True)
    pg = pdfplumber.open(pdf).pages[0]
    assert not pg.images, name + ' holds a raster'
    return pg


def axis(pos, val, name):
    """A straight line through the ticks: value from a position. Prints the fit and its largest residual."""
    pos = np.asarray(pos, float); val = np.asarray(val, float)
    b, a = np.polyfit(pos, val, 1)
    res = val - (a + b * pos)
    print(f'    {name}: {len(pos)} ticks, {abs(1 / b):.4f} pt a unit, largest residual {np.abs(res).max():.2g}')
    return (lambda p: a + b * np.asarray(p, float)), abs(b)


def num(t):
    try:
        return float(t.replace('−', '-'))
    except ValueError:
        return None


def centre(o):
    return ((o['x0'] + o['x1']) / 2, (o['top'] + o['bottom']) / 2)


def wrap(d):
    return (d + 180.0) % 360.0 - 180.0


def pair(h, r, s):
    """The writer's form of the pair: arg(cos h - i s r sin h), in degrees; h the pure loop's phase, in degrees."""
    h = math.radians(h)
    return math.degrees(math.atan2(-s * r * math.sin(h), math.cos(h)))


def vis(h, r, v0=1.0):
    h = math.radians(h)
    return v0 * math.sqrt(math.cos(h) ** 2 + r * r * math.sin(h) ** 2)


def anchored(p1, r):
    """The pair on the loop its own pure point measures: arg(cos Phi1 + i r sin Phi1), in degrees."""
    p = math.radians(p1)
    return math.degrees(math.atan2(r * math.sin(p), math.cos(p)))


def anchored_d1(p1, r):            # dPhi/dPhi1
    p = math.radians(p1); c, s = math.cos(p), math.sin(p)
    return r / (c * c + r * r * s * s)


def anchored_dr(p1, r):            # dPhi/dr, degrees a unit of r
    p = math.radians(p1); c, s = math.cos(p), math.sin(p)
    return math.degrees(s * c / (c * c + r * r * s * s))


def chi2(z):
    z = np.asarray(z, float)
    c = float(np.sum(z * z))
    return c, len(z), float(stats.chi2.sf(c, len(z)))


def line(x, y, e):
    """Weighted straight line of measured y against predicted x; errors from the weights."""
    x, y, e = (np.asarray(v, float) for v in (x, y, e))
    w = 1 / e ** 2
    S, Sx, Sy, Sxx, Sxy = w.sum(), (w * x).sum(), (w * y).sum(), (w * x * x).sum(), (w * x * y).sum()
    D = S * Sxx - Sx * Sx
    b = (S * Sxy - Sx * Sy) / D
    a = (Sxx * Sy - Sx * Sxy) / D
    sb, sa = math.sqrt(S / D), math.sqrt(Sxx / D)
    c = float(np.sum(w * (y - a - b * x) ** 2))
    return dict(slope=b, se_slope=sb, intercept=a, se_intercept=sa, chi2=c, dof=len(x) - 2)


POINTS = []          # every counted point, for the points file
SERIES = []          # (source, label, h-of-setting, points) for the comparisons


# ---------------------------------------------------------------------------------------------------------------
print('\nDu et al. 2003, Fig. 3 (Fig1.ps): the phase against r, lunes of 180, 240 and 300 degrees')
pg = page(DU03, 'du03')
thick = [l for l in pg.lines if abs(l['linewidth'] - 0.6715) < 0.01]
fv = [l for l in thick if l['x1'] - l['x0'] < 0.01 and l['bottom'] - l['top'] > 100]
fh = [l for l in thick if l['bottom'] - l['top'] < 0.01 and l['x1'] - l['x0'] > 100]
assert len(fv) == 2 and len(fh) == 2
X0, X1 = min(l['x0'] for l in fv), max(l['x0'] for l in fv)
Y0, Y1 = min(l['top'] for l in fh), max(l['top'] for l in fh)
print(f'  frame {X0:.2f} to {X1:.2f} across, {Y0:.2f} to {Y1:.2f} down (pt)')
tk = sorted((l['x0'], l['bottom'] - l['top']) for l in thick
            if l['x1'] - l['x0'] < 0.01 and 1 < l['bottom'] - l['top'] < 4 and abs(l['top'] - Y0) < 0.01)
tb = sorted(l['x0'] for l in thick
            if l['x1'] - l['x0'] < 0.01 and 1 < l['bottom'] - l['top'] < 4 and abs(l['bottom'] - Y1) < 0.01)
assert len(tk) == 10 and [i for i, (x, h) in enumerate(tk) if h > 2.5] == [0, 3, 6, 9]
assert np.allclose([x for x, h in tk], tb, atol=0.01)
PH03, _ = axis([x for x, h in tk], [-180 + 10 * i for i in range(10)],
               'phase from the top ticks (-180 to -90 degrees, every 10; the labelled every 30 are the long ones)')
rk = sorted((l['top'], l['x1'] - l['x0']) for l in thick
            if l['bottom'] - l['top'] < 0.01 and 1 < l['x1'] - l['x0'] < 4 and abs(l['x0'] - X0) < 0.01)
rr = sorted(l['top'] for l in thick
            if l['bottom'] - l['top'] < 0.01 and 1 < l['x1'] - l['x0'] < 4 and abs(l['x1'] - X1) < 0.01)
assert len(rk) == 11 and [i for i, (y, w) in enumerate(rk) if w > 2.5] == [0, 2, 4, 6, 8, 10]
assert np.allclose([y for y, w in rk], rr, atol=0.01)
R03, _ = axis([y for y, w in rk], [0.1 * i for i in range(11)],
              'r from the left ticks (0 to 1, every 0.1; the labelled every 0.2 are the long ones)')
E03 = 10 / 2
print(f'  no bars: each phase takes half the smallest tick, {E03:g} degrees')
leg = [r for r in pg.rects if r['stroke'] and 20 < r['x1'] - r['x0'] < 60 and 20 < r['bottom'] - r['top'] < 80]
assert len(leg) == 1
LG = leg[0]


def inleg(p):
    return LG['x0'] <= p[0] <= LG['x1'] and LG['top'] <= p[1] <= LG['bottom']


def shapes(objs, lo, hi, lo2=None, hi2=None):
    lo2, hi2 = (lo, hi) if lo2 is None else (lo2, hi2)
    st = [centre(o) for o in objs if o['stroke'] and lo < o['x1'] - o['x0'] < hi and lo2 < o['bottom'] - o['top'] < hi2]
    fi = [centre(o) for o in objs if o['fill'] and lo < o['x1'] - o['x0'] < hi and lo2 < o['bottom'] - o['top'] < hi2]
    paired = sum(any(abs(p[0] - q[0]) < 0.05 and abs(p[1] - q[1]) < 0.05 for q in fi) for p in st)
    return st, paired


MK = {180: ('open circles', *shapes(pg.curves, 3.3, 3.7)),
      240: ('open squares', *shapes(pg.rects, 2.9, 3.2)),
      300: ('open diamonds', *shapes(pg.curves, 4.3, 4.6))}
D03 = {}
for om, (kind, st, paired) in MK.items():
    pts = [p for p in st if not inleg(p)]
    keys = [p for p in st if inleg(p)]
    assert len(pts) == 12 and len(keys) == 1 and paired == len(st)
    print(f'  Omega = {om}: {kind}, {len(pts)} points and {len(keys)} legend key, each outline with its white fill')
    D03[om] = sorted(pts, key=lambda p: p[1])
segs = []
for l in pg.lines:
    if abs(l['linewidth'] - 0.288) < 0.01 and math.hypot(l['x1'] - l['x0'], l['bottom'] - l['top']) > 5:
        a, b = (tuple(map(float, q)) for q in l['pts'])
        if not (inleg(a) or inleg(b)):
            segs.append((a, b))
parent = {}


def find(k):
    while parent.setdefault(k, k) != k:
        k = parent[k]
    return k


def key(p):
    return (round(p[0], 1), round(p[1], 1))


for a, b in segs:
    parent[find(key(a))] = find(key(b))
groups = defaultdict(set)
for a, b in segs:
    groups[find(key(a))].update([a, b])
chains = []
for g in groups.values():
    vs = {}
    for p in g:
        vs[key(p)] = p
    chains.append(sorted(vs.values(), key=lambda p: p[1]))
assert len(chains) == 3 and all(len(c) == 11 for c in chains)
print(f'  theory curves: {len(segs)} straight segments, three polylines of 11 vertices each')
CUR03 = {}
for c in chains:
    rv = R03([p[1] for p in c]); pv = PH03([p[0] for p in c])
    best = None
    for om in MK:
        for s in (1, -1):
            d = [wrap(v - pair(om / 2, r, s)) for r, v in zip(rv, pv)]
            rms = math.sqrt(np.mean(np.square(d)))
            if best is None or rms < best[0]:
                best = (rms, om, s, max(abs(x) for x in d))
    CUR03[best[1]] = dict(s=best[2], rms=best[0], max=best[3], r=list(rv), phase=list(pv))
assert sorted(CUR03) == [180, 240, 300]
SIGN03 = {}
for om in sorted(CUR03):
    c = CUR03[om]
    other = math.sqrt(np.mean(np.square([wrap(v - pair(om / 2, r, -c['s'])) for r, v in zip(c['r'], c['phase'])])))
    pr = [R03(p[1]).item() for p in D03[om]]
    vmatch = max(min(abs(rv - x) for x in pr) for rv in c['r'])
    print(f'  curve read back, Omega = {om}: its {len(c["r"])} vertices from r = {min(c["r"]):.4f} to {max(c["r"]):.4f} fit '
          f'atan2(-s r sin h, cos h) with s = {c["s"]:+d} to {c["rms"]:.3f} degrees r.m.s. (largest {c["max"]:.3f}); '
          f's = {-c["s"]:+d} misses by {other:.1f}. Each vertex stands within {vmatch:.4f} of a point\'s r')
    SIGN03[om] = c['s']
print('  places of the points against cos(n pi/24), n = 0 to 11 (reported):')
for om in sorted(D03):
    pts = []
    for (x, y) in D03[om]:
        r = R03(y).item(); v = PH03(x).item()
        n = round(24 * math.acos(min(r, 1.0)) / math.pi)
        pts.append(dict(x=x, y=y, r=r, val=v, n=n, d=r - math.cos(n * math.pi / 24)))
    ns = sorted(p['n'] for p in pts)
    print(f'    Omega = {om}: n = {ns}; largest |r - cos(n pi/24)| {max(abs(p["d"]) for p in pts):.4f}; '
          f'r from {min(p["r"] for p in pts):.4f} to {max(p["r"] for p in pts):.4f}')
    assert ns == list(range(12))
    pts.sort(key=lambda p: -p['r'])
    for p in pts:
        p.update(source='Du et al. 2003', panel='Fig. 3', series=f'Omega = {om}', h=om / 2, err=E03,
                 sign=SIGN03[om], anchor=(p['n'] == 0), quarter=(om == 180))
    SERIES.append(('du03', f'Omega = {om}', pts))


# ---------------------------------------------------------------------------------------------------------------
def bruker(path, name, what):
    pg = page(path, name)
    fr = [r for r in pg.rects if r['stroke'] and 150 < r['x1'] - r['x0'] < 156 and 135 < r['bottom'] - r['top'] < 150
          and r['x1'] < 215]
    assert len(fr) == 3
    fr.sort(key=lambda r: r['top'])
    words = pg.extract_words(extra_attrs=['size'])
    panels = []
    for k, F in zip('abc', fr):
        x0, x1, t0, t1 = F['x0'], F['x1'], F['top'], F['bottom']
        title = [w for w in words if t0 - 50 < w['top'] < t0 - 20 and w['x1'] < 130 and w['size'] > 16
                 and num(w['text']) is not None]
        assert len(title) == 1
        om = num(title[0]['text'])
        dots = [(l['x0'], l['top']) for l in pg.lines if l['linewidth'] > 5 and abs(l['x1'] - l['x0']) < 1e-6
                and abs(l['bottom'] - l['top']) < 1e-6 and x0 - 1 <= l['x0'] <= x1 + 1 and t0 - 1 <= l['top'] <= t1 + 1]
        thin = [l for l in pg.lines if 1.0 < l['linewidth'] < 1.2]
        yt = sorted(l['top'] for l in thin if l['bottom'] - l['top'] < 0.01 and 1 < l['x1'] - l['x0'] < 2
                    and (abs(l['x0'] - x0) < 0.5 or abs(l['x1'] - x0) < 0.5) and t0 - 1 <= l['top'] <= t1 + 1)
        xt = sorted(l['x0'] for l in thin if l['x1'] - l['x0'] < 0.01 and 1 < l['bottom'] - l['top'] < 2.5
                    and (abs(l['bottom'] - t1) < 0.5 or abs(l['top'] - t1) < 0.5) and x0 - 1 <= l['x0'] <= x1 + 1)
        yl = [(num(w['text']), (w['top'] + w['bottom']) / 2) for w in words if num(w['text']) is not None
              and w['x1'] < x0 and w['x0'] > x0 - 25 and t0 - 8 < (w['top'] + w['bottom']) / 2 < t1 + 8]
        xl = [(num(w['text']), (w['x0'] + w['x1']) / 2) for w in words if num(w['text']) is not None
              and t1 < w['top'] < t1 + 12 and x0 - 8 < (w['x0'] + w['x1']) / 2 < x1 + 8]
        assert len(yt) == len(yl) and len(xt) == len(xl), (len(yt), len(yl), len(xt), len(xl))
        ym = [(min(yt, key=lambda t: abs(t - c)), v) for v, c in yl]
        xm = [(min(xt, key=lambda t: abs(t - c)), v) for v, c in xl]
        assert len(set(t for t, v in ym)) == len(ym) and len(set(t for t, v in xm)) == len(xm)
        print(f'  ({k}) Omega = {om:g} degrees: {len(dots)} points; label centres within '
              f'{max(abs(t - c) for (t, v), (v2, c) in zip(ym, yl)):.2f} and '
              f'{max(abs(t - c) for (t, v), (v2, c) in zip(xm, xl)):.2f} pt of their ticks')
        V, _ = axis([t for t, v in ym], [v for t, v in ym], f'{what} from its labelled ticks')
        Rr, _ = axis([t for t, v in xm], [v for t, v in xm], 'r from its labelled ticks')
        vals = sorted(v for t, v in ym)
        half = min(np.diff(vals)) / 2
        cv = []
        for o in pg.curves:
            if len(o['pts']) >= 12 and all(op[0] in 'ml' for op in o['path']) and o['x0'] >= x0 - 1 \
                    and o['x1'] <= x1 + 1 and o['top'] >= t0 - 1 and o['bottom'] <= t1 + 1:
                cv.extend((float(Rr(p[0])), float(V(p[1]))) for p in o['pts'])
        cv.sort()
        pts = sorted((dict(x=x, y=y, r=float(Rr(x)), val=float(V(y))) for x, y in dots), key=lambda p: -p['r'])
        panels.append(dict(k=k, om=om, half=half, pts=pts, curve=cv))
    return panels


print("\nGhosh and Kumar, Fig. 6 (fig6.eps): the fringe's shift against r, lunes of 60, 90 and 120 degrees")
GK6P = bruker(GK6, 'gk6', 'the shift')
print("\nGhosh and Kumar, Fig. 7 (fig7.eps): the fringe's visibility against r, lunes of 120, 180 and 360 degrees")
GK7P = bruker(GK7, 'gk7', 'the visibility')
assert [p['om'] for p in GK6P] == [60, 90, 120] and [p['om'] for p in GK7P] == [120, 180, 360]
assert [len(p['pts']) for p in GK6P] == [6, 6, 6] and [len(p['pts']) for p in GK7P] == [9, 9, 9]
print('  no bars: half the smallest tick, ' + ', '.join(f'Fig. 6({p["k"]}) {p["half"]:g}' for p in GK6P) + '; '
      + ', '.join(f'Fig. 7({p["k"]}) {p["half"]:g}' for p in GK7P))


def alpha_check(p, allow89=False):
    a = math.degrees(math.acos(max(-1.0, min(p['r'], 1.0))))
    cand = [10 * round(a / 10)] + ([89] if allow89 else [])
    best = min(cand, key=lambda c: abs(p['r'] - math.cos(math.radians(c))))
    return best, p['r'] - math.cos(math.radians(best))


print('  places of the points against cos(alpha), alpha in whole tens of degrees (and 89 for Fig. 7(b)), reported:')
for fig, P in (('6', GK6P), ('7', GK7P)):
    for pn in P:
        al = [alpha_check(p, allow89=(fig == '7' and pn['om'] == 180)) for p in pn['pts']]
        for p, (a, d) in zip(pn['pts'], al):
            p['alpha'], p['d'] = a, d
        print(f'    Fig. {fig}({pn["k"]}): alpha = {[a for a, d in al]}, largest |r - cos(alpha)| '
              f'{max(abs(d) for a, d in al):.4f}; the least r {min(p["r"] for p in pn["pts"]):.4f}'
              + (f' (cos 89 degrees is {math.cos(math.radians(89)):.4f})' if fig == '7' and pn['om'] == 180 else ''))
print('  curves read back at the points\' r (the formula, v0 = 1 for the visibilities):')
SIGN_GK = {}
for pn in GK6P:
    cr = np.array(pn['curve'])
    res = {}
    for s in (1, -1):
        d = [np.interp(p['r'], cr[:, 0], cr[:, 1]) - pair(pn['om'] / 2, p['r'], s) for p in pn['pts']]
        res[s] = (math.sqrt(np.mean(np.square(d))), max(abs(x) for x in d))
    s = min(res, key=lambda q: res[q][0])
    SIGN_GK[pn['om']] = s
    print(f'    Fig. 6({pn["k"]}): s = {s:+d}, {res[s][0]:.3f} degrees r.m.s. (largest {res[s][1]:.3f}); '
          f's = {-s:+d} misses by {res[-s][0]:.1f}; the curve runs from r = {cr[0, 0]:.3f} to {cr[-1, 0]:.3f}')
for pn in GK7P:
    cr = np.array(pn['curve'])
    inr = [p for p in pn['pts'] if cr[0, 0] <= p['r'] <= cr[-1, 0]]
    d = [np.interp(p['r'], cr[:, 0], cr[:, 1]) - vis(pn['om'] / 2, p['r']) for p in inr]
    print(f'    Fig. 7({pn["k"]}): {math.sqrt(np.mean(np.square(d))):.4f} r.m.s. (largest {max(abs(x) for x in d):.4f})'
          f' at the {len(inr)} points within it; the curve runs from r = {cr[0, 0]:.3f} to {cr[-1, 0]:.3f}, v there '
          f'{cr[0, 1]:.4f} to {cr[-1, 1]:.4f}')
for pn in GK6P:
    top = max(pn['pts'], key=lambda p: p['r'])
    for p in pn['pts']:
        p.update(source='Ghosh and Kumar', panel=f'Fig. 6({pn["k"]})', series=f'Omega = {pn["om"]:g}',
                 h=pn['om'] / 2, err=pn['half'], sign=SIGN_GK[pn['om']], anchor=(p is top), quarter=False)
    assert abs(top['r'] - 1) < 0.005
    SERIES.append(('gk', f'Omega = {pn["om"]:g}', pn['pts']))
for pn in GK7P:
    for p in pn['pts']:
        p.update(source='Ghosh and Kumar', panel=f'Fig. 7({pn["k"]})', series=f'Omega = {pn["om"]:g}',
                 h=pn['om'] / 2, err=pn['half'])


# ---------------------------------------------------------------------------------------------------------------
print("\nDu et al. 2007, Fig. 4 (4.eps): Sjoqvist's phase (red circles) on a cone, against theta_s and against r")
pg = page(DU07, 'du07')
bg = {}
for r in pg.rects:
    if r['fill'] and 150 < r['x1'] - r['x0'] < 152 and 123 < r['bottom'] - r['top'] < 124.5:
        bg[(round(r['x0']), round(r['top']))] = r
assert len(bg) == 4
FR = sorted(bg.values(), key=lambda r: (round(r['top']), r['x0']))
words = pg.extract_words()
RED = (1.0, 0.0, 0.0)


def red(o):
    c = o.get('stroking_color')
    return c is not None and len(c) == 3 and all(abs(a - b) < 1e-3 for a, b in zip(c, RED))


circles = [centre(o) for o in pg.curves if red(o) and 5.5 < o['x1'] - o['x0'] < 6.5 and 5.5 < o['bottom'] - o['top'] < 6.5]
polys = [o for o in pg.curves if red(o) and len(o['pts']) == 13]
assert len(circles) == 52 and len(polys) == 4
NAMES = ['r = 1/3', 'r = 2/3', 'theta_s = pi/6', 'theta_s = pi/4']
TITLE = ['r=1/3', 'r=2/3', '/6', '/4']
D07 = []
for i, F in enumerate(FR):
    x0, x1, t0, t1 = F['x0'], F['x1'], F['top'], F['bottom']
    assert any(w['text'] == TITLE[i] and x0 < w['x0'] < x1 and t0 - 40 < w['top'] < t0 for w in words)
    inside = lambda p: x0 - 4 <= p[0] <= x1 + 4 and t0 - 4 <= p[1] <= t1 + 4
    cs = sorted((p for p in circles if inside(p)), key=lambda p: p[0])
    pl = [o for o in polys if inside(centre(o))]
    assert len(cs) == 13 and len(pl) == 1
    thin = [l for l in pg.lines if abs(l['linewidth'] - 0.5) < 0.01]
    yt = sorted(l['top'] for l in thin if l['bottom'] - l['top'] < 0.01 and 1.3 < l['x1'] - l['x0'] < 1.8
                and abs(l['x0'] - x0) < 0.5 and t0 - 1 <= l['top'] <= t1 + 1)
    xt = sorted(l['x0'] for l in thin if l['x1'] - l['x0'] < 0.01 and 1.3 < l['bottom'] - l['top'] < 1.8
                and abs(l['bottom'] - t1) < 0.5 and x0 - 1 <= l['x0'] <= x1 + 1)
    yl = [(num(w['text']), (w['top'] + w['bottom']) / 2) for w in words if num(w['text']) is not None
          and w['x1'] < x0 and w['x0'] > x0 - 40 and t0 - 8 < (w['top'] + w['bottom']) / 2 < t1 + 8]
    xl = [(num(w['text']), (w['x0'] + w['x1']) / 2) for w in words if num(w['text']) is not None
          and t1 < w['top'] < t1 + 12 and x0 - 8 < (w['x0'] + w['x1']) / 2 < x1 + 8]
    assert len(yt) == len(yl) and len(xt) == len(xl), (len(yt), len(yl), len(xt), len(xl))
    ym = [(min(yt, key=lambda t: abs(t - c)), v) for v, c in yl]
    xm = [(min(xt, key=lambda t: abs(t - c)), v) for v, c in xl]
    assert len(set(t for t, v in ym)) == len(ym) and len(set(t for t, v in xm)) == len(xm)
    print(f'  {NAMES[i]}: 13 red circles and one red polyline of 13 vertices; label centres within '
          f'{max(abs(t - c) for (t, v), (v2, c) in zip(ym, yl)):.2f} and '
          f'{max(abs(t - c) for (t, v), (v2, c) in zip(xm, xl)):.2f} pt of their ticks')
    V, _ = axis([t for t, v in ym], [v for t, v in ym], 'the phase from its labelled ticks')
    X, _ = axis([t for t, v in xm], [v for t, v in xm], ('theta_s, degrees,' if i < 2 else 'r') + ' from its labelled ticks')
    pts = []
    for kk, (x, y) in enumerate(cs):
        if i < 2:
            th, r = 7.5 * kk, (1 / 3, 2 / 3)[i]
            d = float(X(x)) - th
        else:
            th, r = (30.0, 45.0)[i - 2], kk / 12
            d = float(X(x)) - r
        pts.append(dict(x=x, y=y, k=kk, theta=th, r=r, val=float(V(y)), d=d, h=180 * (1 - math.cos(math.radians(th)))))
    vx = [(float(X(p[0])), float(V(p[1]))) for p in pl[0]['pts']]
    D07.append(dict(name=NAMES[i], pts=pts, verts=vx, top=(i < 2), edge=(float(V(t0)), float(V(t1)))))
print('  places of the points against the settings as set (theta_s = 7.5 k degrees; r = k/12), reported:')
for P in D07:
    print(f'    {P["name"]}: largest |read - set| {max(abs(p["d"]) for p in P["pts"]):.4f}'
          + (' degrees' if P['top'] else ' in r'))
print('  curves read back at their vertices:')
for P in D07:
    res = {}
    for s in (1, -1):
        d = []
        for (xv, yv), p in zip(sorted(P['verts']), P['pts']):
            th, r = (xv, p['r']) if P['top'] else (p['theta'], xv)
            d.append(wrap(yv - pair(180 * (1 - math.cos(math.radians(th))), r, s)))
        res[s] = (math.sqrt(np.mean(np.square(d))), max(abs(x) for x in d))
    s = min(res, key=lambda q: res[q][0])
    P['s'] = s
    alt = []      # the branch the plan read from the authors' formula: the ancilla's turn alone, a half turn moved
    for (xv, yv), p in zip(sorted(P['verts']), P['pts']):
        th, r = (xv, p['r']) if P['top'] else (p['theta'], xv)
        alt.append(wrap(yv - pair(180 * math.cos(math.radians(th)), r, -s)))
    print(f'    {P["name"]}: s = {s:+d}, {res[s][0]:.3f} degrees r.m.s. (largest {res[s][1]:.3f}); s = {-s:+d} misses '
          f'by {res[-s][0]:.1f}; the half turn moved (the ancilla\'s turn alone) by '
          f'{math.sqrt(np.mean(np.square(alt))):.1f}')
    if P['top']:      # the curve with the other upper panel's r, reported
        ro = 1 - P['pts'][0]['r']
        d = [wrap(yv - pair(180 * (1 - math.cos(math.radians(xv))), ro, s)) for xv, yv in sorted(P['verts'])]
        P['r_other'] = ro
        print(f'      with the other upper panel\'s r ({ro:.4f}) in its place: {math.sqrt(np.mean(np.square(d))):.3f} '
              f'degrees r.m.s. (largest {max(abs(x) for x in d):.3f})')
for P in D07:
    for p in P['pts']:
        p.update(source='Du et al. 2007', panel='Fig. 4', series=P['name'], err=3.0, sign=P['s'],
                 anchor=(not P['top'] and p['k'] == 12), quarter=(P['top'] and p['k'] == 8),
                 ones=(P['top'] and p['k'] in (0, 12)))
    SERIES.append(('du07', P['name'], P['pts']))


# ---------------------------------------------------------------------------------------------------------------
SRC = {'du03': 'Du et al. 2003', 'gk': 'Ghosh and Kumar (shifts)', 'du07': 'Du et al. 2007'}
for src, name, pts in SERIES:
    for p in pts:
        p['pred'] = pair(p['h'], p['r'], p['sign'])
        p['diff'] = wrap(p['val'] - p['pred'])
        p['meas'] = p['pred'] + p['diff']
        p['z'] = p['diff'] / p['err']

print('\n=== Counted')
VERDICT = {}
for src in ('du03', 'gk', 'du07'):
    pts = [p for s, n, ps in SERIES if s == src for p in ps]
    c, n, pv = chi2([p['z'] for p in pts])
    L = line([p['pred'] for p in pts], [p['meas'] for p in pts], [p['err'] for p in pts])
    zs, zi = (L['slope'] - 1) / L['se_slope'], L['intercept'] / L['se_intercept']
    ok = pv > 0.001 and abs(zs) <= 3 and abs(zi) <= 3
    VERDICT[('B6', src)] = ok
    worst = sorted(pts, key=lambda p: -abs(p['z']))[:3]
    print(f'B6, {SRC[src]}: {"not killed" if ok else "KILLED"}. chi2 {c:.1f} on {n}, p = {fp(pv)}; line slope '
          f'{L["slope"]:.4f} +- {L["se_slope"]:.4f} ({zs:+.2f}), intercept {L["intercept"]:+.2f} +- '
          f'{L["se_intercept"]:.2f} degrees ({zi:+.2f}), its own chi2 {L["chi2"]:.1f} on {L["dof"]}.')
    print('    largest: ' + '; '.join(f'{p["series"]} r = {p["r"]:.3f}' + (f' theta_s = {p["theta"]:g}' if 'theta' in p else '')
                                     + f': {p["meas"]:.1f} against {p["pred"]:.1f} ({p["z"]:+.2f})' for p in worst))
    for p in pts:
        p['B6'] = dict(chi2=c, n=n, p=pv)

vpts = [p for pn in GK7P for p in pn['pts']]
for p in vpts:
    p['pred'] = vis(p['h'], p['r'])
    p['diff'] = p['val'] - p['pred']
    p['z'] = p['diff'] / p['err']
c, n, pv = chi2([p['z'] for p in vpts])
hemi = [p for p in vpts if p['h'] == 90]
hz = [(p['val'] - p['r']) / p['err'] for p in hemi]
ok = pv > 0.001 and all(abs(z) <= 3 for z in hz)
VERDICT['B7'] = ok
print(f'B7, Ghosh and Kumar (visibilities): {"not killed" if ok else "KILLED"}. chi2 {c:.1f} on {n}, p = {fp(pv)}; '
      f'at Omega = 180, v/v0 against r: largest {max(hz, key=abs):+.2f} errors ('
      + ', '.join(f'{p["val"]:.3f} at r = {p["r"]:.3f}' for p in hemi) + ')')
print('    by panel: ' + '; '.join(f'{pn["k"]} (Omega = {pn["om"]:g}): chi2 '
                                   f'{chi2([p["z"] for p in pn["pts"]])[0]:.1f} on {len(pn["pts"])}' for pn in GK7P))

for src in ('du03', 'gk', 'du07'):
    zs = []
    for s, name, pts in SERIES:
        if s != src:
            continue
        anc = [p for p in pts if p['anchor']]
        if not anc:
            continue
        a = anc[0]
        for p in pts:
            if p is a:
                continue
            pr = anchored(a['meas'], p['r'])
            pe = abs(anchored_d1(a['meas'], p['r'])) * a['err']
            sc = math.hypot(p['err'], pe)
            d = wrap(p['val'] - pr)
            p['B8'] = dict(phi1=a['meas'], pred=pr, pred_err=pe, err=sc, diff=d, z=d / sc)
            zs.append(p)
    c, n, pv = chi2([p['B8']['z'] for p in zs])
    ok = pv > 0.001
    VERDICT[('B8', src)] = ok
    worst = sorted(zs, key=lambda p: -abs(p['B8']['z']))[:3]
    print(f'B8, {SRC[src]}: {"not killed" if ok else "KILLED"}. chi2 {c:.1f} on {n}, p = {fp(pv)}; anchors '
          + ', '.join(f'{name} {next(p for p in pts if p["anchor"])["meas"]:.1f}' for s, name, pts in SERIES
                      if s == src and any(p['anchor'] for p in pts)))
    print('    largest: ' + '; '.join(f'{p["series"]} r = {p["r"]:.3f}: {p["val"]:.1f} against {p["B8"]["pred"]:.1f} '
                                     f'+- {p["B8"]["pred_err"]:.1f} ({p["B8"]["z"]:+.2f})' for p in worst))

q = [p for s, n, ps in SERIES for p in ps if p.get('quarter')]
for p in q:
    side = math.copysign(90.0, p['pred'])
    p['B9'] = dict(target=side, z=wrap(p['val'] - side) / p['err'])
ok = all(abs(p['B9']['z']) <= 3 for p in q)
VERDICT['B9'] = ok
print(f'B9 (the quarter turn no purity moves): {"not killed" if ok else "KILLED"}. {len(q)} phases; '
      f'largest {max((p["B9"]["z"] for p in q), key=abs):+.2f} errors; chi2 {chi2([p["B9"]["z"] for p in q])[0]:.1f} '
      f'on {len(q)}')
print('    ' + '; '.join(f'{p["source"].split()[0]} {p["series"]} r = {p["r"]:.3f}: {p["val"]:.1f} ({p["B9"]["z"]:+.2f})'
                         for p in q))

print('\n=== Reported, not counted')
print('chi2 by series (B6):')
for s, name, pts in SERIES:
    c, n, pv = chi2([p['z'] for p in pts])
    print(f'  {SRC[s]}, {name}: {c:.1f} on {n} (p = {fp(pv)}); r.m.s. difference {math.sqrt(np.mean([p["diff"] ** 2 for p in pts])):.2f} degrees')
print('each line on its own scatter (B6):')
for src in ('du03', 'gk', 'du07'):
    pts = [p for s, n, ps in SERIES if s == src for p in ps]
    L = line([p['pred'] for p in pts], [p['meas'] for p in pts], [p['err'] for p in pts])
    k = math.sqrt(L['chi2'] / L['dof'])
    print(f'  {SRC[src]}: scale {k:.2f}; slope {L["slope"]:.4f} +- {L["se_slope"] * k:.4f} '
          f'({(L["slope"] - 1) / (L["se_slope"] * k):+.2f}), intercept {L["intercept"]:+.2f} +- '
          f'{L["se_intercept"] * k:.2f} ({L["intercept"] / (L["se_intercept"] * k):+.2f})')
print('the phases where the two phase factors are one (Du et al. 2007, theta_s = 0 and 90 degrees):')
for p in [p for s, n, ps in SERIES for p in ps if p.get('ones')]:
    print(f'  {p["series"]} theta_s = {p["theta"]:g}: {p["val"]:.1f} against {p["pred"]:.1f} ({p["z"]:+.2f})')
print('  the upper panels\' frames run from ' + '; '.join(f'{P["edge"][0]:.2f} to {P["edge"][1]:.2f}' for P in D07[:2])
      + ' degrees (top to bottom)')
print("Du et al. 2007's upper panels with their r exchanged (each panel's points against the pair at the other "
      "title's r, the r its curve follows):")
ex = []
UPPER = {P['name'] for P in D07 if P['top']}
for P in D07:
    for p in P['pts']:
        if P['top']:
            pr = pair(p['h'], P['r_other'], p['sign'])
            ex.append(dict(p=p, pred=pr, diff=wrap(p['val'] - pr)))
        else:
            ex.append(dict(p=p, pred=p['pred'], diff=p['diff']))
for P in D07[:2]:
    zz = [e['diff'] / 3.0 for e in ex if e['p']['series'] == P['name']]
    c, n, pv = chi2(zz)
    w = max((e for e in ex if e['p']['series'] == P['name']), key=lambda e: abs(e['diff']))
    print(f'  {P["name"]} as printed, at r = {P["r_other"]:.4f}: chi2 {c:.1f} on {n} (p = {fp(pv)}); largest at theta_s = '
          f'{w["p"]["theta"]:g}: {w["p"]["val"]:.1f} against {w["pred"]:.1f} ({w["diff"] / 3:+.2f})')
c, n, pv = chi2([e['diff'] / 3.0 for e in ex])
L = line([e['pred'] for e in ex], [e['pred'] + e['diff'] for e in ex], [3.0] * len(ex))
print(f'  B6 over the source so: chi2 {c:.1f} on {n} (p = {fp(pv)}); line slope {L["slope"]:.4f} +- {L["se_slope"]:.4f} '
      f'({(L["slope"] - 1) / L["se_slope"]:+.2f}), intercept {L["intercept"]:+.2f} +- {L["se_intercept"]:.2f} '
      f'({L["intercept"] / L["se_intercept"]:+.2f})')
print('  the tilt at which the pair, at the r the curve follows, passes through each upper point more than 3 errors '
      'from it so (the pair inverted in the writer\'s form; a reading):')
for e in ex:
    p = e['p']
    if p['series'] in UPPER and abs(e['diff']) > 9.0:
        r = next(P['r_other'] for P in D07 if P['name'] == p['series'])
        a = math.radians(-p['val'])
        hh = math.degrees(math.atan2(math.sin(a), r * math.cos(a)))
        th = math.degrees(math.acos(1 - hh / 180))
        print(f'    {p["series"]} as printed (r = {r:.4f}), theta_s = {p["theta"]:g}: {p["val"]:.1f} against {e["pred"]:.1f}; '
              f'the pair passes through it at theta_s = {th:.2f} ({th - p["theta"]:+.2f})')
print('  the settings Fig. 4 measures twice, once in an upper panel and once in a lower (degrees; the difference over '
      'the two points\' combined +-3):')
for th, ku in ((30.0, 4), (45.0, 6)):
    low = D07[2] if th == 30 else D07[3]
    for r, kr in ((1 / 3, 4), (2 / 3, 8)):
        lo = low['pts'][kr]['val']
        tit = D07[0 if r < 0.5 else 1]['pts'][ku]['val']
        oth = D07[1 if r < 0.5 else 0]['pts'][ku]['val']
        cs = 3.0 * math.sqrt(2)
        print(f'    theta_s = {th:g}, r = {r:.4f}: lower {lo:.1f}; upper as titled {tit:.1f} ({(tit - lo) / cs:+.2f}); '
              f'upper exchanged {oth:.1f} ({(oth - lo) / cs:+.2f}); the pair {pair(low["pts"][kr]["h"], r, 1):.1f}')
print("Fig. 7(b)'s visibilities over its own pure point's (v at r = 1 standing for v0, as B8's anchor stands for the "
      "loop; a reading):")
b7 = GK7P[1]['pts']
v1 = max(b7, key=lambda p: p['r'])
print('  v0 read as ' + f'{v1["val"]:.3f} at r = {v1["r"]:.3f}; ' + ', '.join(
    f'{p["val"] / v1["val"]:.3f} at r = {p["r"]:.3f} ({p["val"] / v1["val"] - p["r"]:+.3f})'
    for p in sorted(b7, key=lambda p: -p['r']) if p is not v1))
print('the visibility at Omega = 360 degrees (the shares\' sum alone): '
      + ', '.join(f'{p["val"]:.3f}' for p in GK7P[2]['pts']) + f'; mean {np.mean([p["val"] for p in GK7P[2]["pts"]]):.3f}')

print("B8's form put to run 3's figure (Ericsson et al. 2005; the points file of run 3), the error the point's bar, "
      "the anchor's bar carried in and the legend's +- for r:")
R3 = json.load(open(RUN3))
for panel in ('a', 'e'):
    pts = [p for p in R3['points'] if p['panel'] == panel]
    anc = [p for p in pts if p['series'] == 0]
    zs = []
    for p in pts:
        if p['series'] == 0:
            continue
        a = min(anc, key=lambda q: abs(q['theta'] - p['theta']))
        assert abs(a['theta'] - p['theta']) < 0.5
        pr = anchored(a['meas'], p['r'])
        sc = math.sqrt(p['bar'] ** 2 + (anchored_d1(a['meas'], p['r']) * a['bar']) ** 2
                       + (anchored_dr(a['meas'], p['r']) * (p['dr'] or 0)) ** 2)
        zs.append((wrap(p['meas'] - pr) / sc, p, pr, sc))
    c, n, pv = chi2([z for z, *_ in zs])
    c0, n0, pv0 = chi2([z for z, p, *_ in zs if p['theta'] > 0.5])
    w = max(zs, key=lambda t: abs(t[0]))
    print(f'  ({panel}): chi2 {c:.1f} on {n} (p = {fp(pv)}); without theta1 = 0, {c0:.1f} on {n0} (p = {fp(pv0)}); '
          f'largest r = {w[1]["r"]:.2f} at {w[1]["theta"]:.3f}: {w[1]["meas"]:.2f} against {w[2]:.2f} +- {w[3]:.2f} '
          f'({w[0]:+.2f}). Run 3, the loop as set: chi2 {chi2([p["z"] for p in pts if p["series"] != 0])[0]:.1f} on {n}')
    if panel == 'e':
        last = [t for t in zs if t[1]['theta'] > 44]
        print('    its last column: ' + '; '.join(f'r = {p["r"]:.2f}: {p["meas"]:.2f} against {pr:.2f} ({z:+.2f})'
                                               for z, p, pr, sc in sorted(last, key=lambda t: -t[1]['r'])))
print('Klepp et al. 2005, the eight phases its text gives (rad; set aside, read with the text before the plan):')
KL = [('A, r0 = 0.976', 0.38, 0.08, 0.37), ('B, r0 = 0.981', 0.16, 0.06, 0.17), ('A, 0.8', 0.35, 0.06, 0.31),
      ('A, 0.6', 0.21, 0.06, 0.24), ('A, 0.3', 0.05, 0.07, 0.12), ('B, 0.8', 0.12, 0.06, 0.14),
      ('B, 0.6', 0.10, 0.07, 0.10), ('B, 0.3', 0.02, 0.08, 0.05)]
c, n, pv = chi2([(m - t) / e for nm, m, e, t in KL])
print('  ' + '; '.join(f'{nm}: {m:.2f} +- {e:.2f} against {t:.2f} ({(m - t) / e:+.2f})' for nm, m, e, t in KL)
      + f'; chi2 {c:.2f} on {n} (p = {fp(pv)})')

print('\n=== Verdicts: ' + ', '.join(f'{k if isinstance(k, str) else k[0] + " " + SRC[k[1]]}: '
                                    f'{"not killed" if v else "killed"}' for k, v in VERDICT.items()))

def plain(v):
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, float):
        return round(float(v), 6)
    if isinstance(v, dict):
        return {k: plain(x) for k, x in v.items()}
    return v


dump = []
for s, name, pts in SERIES:
    for p in pts:
        dump.append({k: plain(v) for k, v in p.items() if k not in ('B6',)}
                    | {'B8': plain(p.get('B8')), 'B9': plain(p.get('B9'))})
for p in vpts:
    dump.append({k: plain(v) for k, v in p.items()} | {'kind': 'visibility'})
with open(OUT, 'w') as f:
    json.dump(dict(points=dump, verdicts={(k if isinstance(k, str) else k[0] + ' ' + k[1]): bool(v)
                                          for k, v in VERDICT.items()}), f, indent=1)
print(f'\npoints written to {os.path.relpath(OUT)}')
