"""BWL run 1 (plans/bwl-plan.md): Born's weight and the loop, on published Berry phases.

Run from the repository's root, with the arXiv sources unpacked elsewhere (they are not committed; their hashes are
checked here and recorded in the plan):

  python3 -I runs/bwl/bwl.py <1410.2791 Fig3.pdf> <1410.2791 Fig4-V3.pdf> <1302.3305 fig2's PNG> > runs/bwl/bwl-run1.txt

Counted (the plan's rules, and the set-up written before any number was read): Zhang, Nusran, Slezak and Dutt 2014,
Fig. 3(a), the N = 2 and N = 3 scans of the Rabi frequency Omega at the detuning Delta = 10 MHz. The figure is a vector
drawing: each marker a glyph, each error bar and tick a line segment. A point is its error bar's midpoint, its error the
bar's half-length; Omega comes from the x axis's own major ticks and their labels; the zero from the drawn axis line.
The phase is had from the pair (<S_x>, <S_y>) as the slope with its count of quarter turns, unwrapped by continuity in
Omega; the angle inside a quarter is the arctangent of a slope between -1 and 1, the writer's form (R793). The
prediction: phi = 2 pi N * 2 v^2, v^2 = (1 - h)/2, h = 1/sqrt(1 + t^2), t = Omega/Delta, the nominal tilt.

Checks, not counted: the dashed lines (the authors' prediction from the stated parameters) read back against that
prediction; each bar against its marker glyph. Reported, not counted: the red Omega_eff fits, Fig. 3(c), Berger et
al. 2013's four radial-noise means (read from the raster), and Leek et al.'s points (HOL run 2) re-read in v^2.
"""
import sys, os, json, hashlib, math
import numpy as np
from scipy import stats, optimize
import pdfplumber
from PIL import Image

Z3, Z4, BPNG = sys.argv[1:4]
EXPECT = {Z3: 'e091820b62dc9c33e00959f1191d4cdf0e8caaedcb4ef601f65f96b966a1d125',
          Z4: '7e1670b020ec1d02aeb2fea93127a982972ab2544672aada8de571faf2f008d1',
          BPNG: '98a32a8620195f41e6c858bca64d3af0e62e03871d8b8d4af1f13c0ccf477f99'}
HERE = os.path.dirname(os.path.abspath(__file__))
TAU = 2 * math.pi
DELTA = 10.0  # MHz, Zhang's stated detuning for Fig. 3(a)

def sha256(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

print('BWL run 1: Born\'s weight and the loop, on published Berry phases')
for p, h in EXPECT.items():
    got = sha256(p)
    print(f'  {os.path.basename(p)}: sha256 {got} ({"as recorded" if got == h else "DIFFERS from " + h})')
    assert got == h
print(f'  pdfplumber {pdfplumber.__version__}, numpy {np.__version__}, scipy {__import__("scipy").__version__}')

def rc(c):
    return tuple(round(x, 3) for x in c) if isinstance(c, (list, tuple)) else c

BLUE, GREEN = (0.918, 0.742, 0.0, 0.0), (0.609, 0.0, 1.0, 0.0)   # <S_x>, <S_y> (CMYK)
RED = (0.0, 0.957, 0.941, 0.0)                                    # the Omega_eff fits
vert = lambda l: abs(l['x0'] - l['x1']) < 1e-6
horz = lambda l: abs(l['top'] - l['bottom']) < 1e-6
thin = lambda l: abs(l['linewidth'] - 0.19) < 0.02


def pred_phase(omega, N):
    """phi = 2 pi N * 2 v^2 with v^2 = (1 - h)/2, h = 1/sqrt(1 + t^2), t = Omega/Delta (nominal)."""
    t = np.asarray(omega) / DELTA
    h = 1.0 / np.sqrt(1.0 + t * t)
    v2 = (1.0 - h) / 2.0
    return TAU * N * 2.0 * v2


def phase_by_quarters(c, s, prev=None):
    """The angle of (c, s) as a count of quarter turns plus the arctangent of a slope in [-1, 1] (QSL's way),
    with whole turns chosen by continuity with prev."""
    if abs(s) <= abs(c):
        q, m = (0, s / c) if c > 0 else (2, s / c)
    else:
        q, m = (1, -c / s) if s > 0 else (3, -c / s)
    ang = q * (math.pi / 2) + math.atan(m)
    if ang > math.pi:
        ang -= TAU
    if prev is not None:
        ang += TAU * round((prev - ang) / TAU)
    return ang


def read_panel(page, sel, N):
    L = [l for l in page.lines if sel(l)]
    fv = sorted([l for l in L if thin(l) and vert(l) and l['bottom'] - l['top'] > 100], key=lambda l: l['x0'])
    left, right, top, bottom = fv[0]['x0'], fv[-1]['x0'], fv[0]['top'], fv[0]['bottom']
    zl = [l for l in L if thin(l) and horz(l) and l['x1'] - l['x0'] > 200 and top + 1 < l['top'] < bottom - 1]
    assert len(zl) == 1
    y0 = zl[0]['top']
    majors = sorted(l['x0'] for l in L if thin(l) and vert(l) and 2.8 < l['bottom'] - l['top'] < 3.0
                    and l['top'] > bottom - 4)
    words = [w for w in page.extract_words(x_tolerance=1.5, y_tolerance=1.5)
             if bottom < w['top'] < bottom + 20 and left - 15 < w['x0'] < right + 15]
    pairs = []
    for w in words:
        try:
            val = float(w['text'])
        except ValueError:
            continue
        cx = (w['x0'] + w['x1']) / 2
        tx = min(majors, key=lambda x: abs(x - cx))
        assert abs(tx - cx) < 6
        pairs.append((tx, val))
    pairs.sort()
    k, c = np.polyfit([p[0] for p in pairs], [p[1] for p in pairs], 1)
    resid = max(abs(k * x + c - v) for x, v in pairs)
    om = lambda x: k * x + c
    # error bars, caps, marker glyphs
    W = [l for l in L if abs(l['linewidth'] - 1.0) < 0.02]
    bars = {BLUE: [], GREEN: []}
    for l in W:
        col = rc(l['stroking_color'])
        if vert(l) and col in bars:
            bars[col].append(l)
    caps = [l for l in W if horz(l)]
    glyphs = [ch for ch in page.chars if sel(ch) and ch['text'] == '(cid:127)']
    out, offs, ncap_missing = {}, [], 0
    for col, name in ((BLUE, 'Sx'), (GREEN, 'Sy')):
        for b in bars[col]:
            x = b['x0']
            cp = [h for h in caps if rc(h['stroking_color']) == col and abs((h['x0'] + h['x1']) / 2 - x) < 0.05]
            ends = sorted(h['top'] for h in cp)
            ncap_missing += 2 - len(cp)
            g = [ch for ch in glyphs if rc(ch['non_stroking_color']) == col and abs((ch['x0'] + ch['x1']) / 2 - x) < 0.5]
            assert len(g) == 1, (name, x, len(g))
            mid, half = (b['top'] + b['bottom']) / 2, (b['bottom'] - b['top']) / 2
            gy = (g[0]['top'] + g[0]['bottom']) / 2
            offs.append(gy - mid)
            out.setdefault(round(x, 2), {})[name] = (y0 - mid, half, gy)
    offs = np.array(offs)
    pts = []
    for xr in sorted(out):
        d = out[xr]
        assert set(d) == {'Sx', 'Sy'}, (xr, d)
        pts.append({'N': N, 'x_pt': xr, 'Omega_MHz': om(xr),
                    'Sx': d['Sx'][0], 'sSx': d['Sx'][1], 'Sy': d['Sy'][0], 'sSy': d['Sy'][1]})
    # dashed prediction lines (width 0.5) and red fits (width 2) as curves
    curves = [cv for cv in page.curves if sel(cv)]
    def curve_pts(pred):
        P = []
        for cv in curves:
            if pred(cv):
                P += [(om(x), y0 - y) for x, y in cv['pts']]
        return np.array(sorted(P))
    # stroked paths only: a filled path (fill True, stroke False) carries a stale stroking colour in pdfplumber
    dash = {nm: curve_pts(lambda cv, col=col: cv.get('stroke') and abs(cv['linewidth'] - 0.5) < 0.05
                          and rc(cv['stroking_color']) == col)
            for col, nm in ((BLUE, 'Sx'), (GREEN, 'Sy'))}
    reds = sorted([cv for cv in curves if cv.get('stroke') and abs(cv['linewidth'] - 2.0) < 0.05
                   and rc(cv['stroking_color']) == RED],
                  key=lambda cv: -len(cv['pts']))
    info = dict(left=left, right=right, top=top, bottom=bottom, y0=y0, ticks=pairs, k=k, c=c, resid=resid,
                glyph_off_median=float(np.median(offs)), glyph_off_spread=float(np.max(np.abs(offs - np.median(offs)))),
                caps_missing=ncap_missing, dash=dash, reds=reds, om=om)
    return pts, info


pdf = pdfplumber.open(Z3)
page = pdf.pages[0]
panels = {2: lambda o: o['top'] < 180 and o['x0'] < 320, 3: lambda o: o['top'] < 180 and o['x0'] > 320}
ALL, INFO = [], {}
print('\n== Zhang et al. 2014, Fig. 3(a): reading the vector figure')
for N, sel in panels.items():
    pts, info = read_panel(page, sel, N)
    INFO[N] = info
    ALL += pts
    print(f'  N = {N}: frame x {info["left"]:.2f}..{info["right"]:.2f}, zero line at {info["y0"]:.3f}; '
          f'{len(pts)} values of Omega, each with <S_x> and <S_y> and their bars')
    print(f'    x axis from {len(info["ticks"])} labelled major ticks '
          f'({", ".join(f"{v:g}" for _, v in info["ticks"])} MHz): {1 / info["k"]:.4f} pt per MHz, '
          f'largest residual {info["resid"]:.2e} MHz')
    print(f'    bars against their glyphs: centre offset {info["glyph_off_median"]:+.3f} pt, every bar within '
          f'{info["glyph_off_spread"]:.3f} pt of it; caps missing {info["caps_missing"]}')

# the authors' dashed prediction, read back against phi = 2 pi N * 2 v^2 at Delta = 10 MHz
print('\n  Check (not counted): the dashed lines, the authors\' prediction from their stated parameters, read back')
for N in (2, 3):
    d = INFO[N]['dash']
    A = float(d['Sx'][0, 1])   # the prediction's <S_x> at the smallest Omega drawn, cos 0 = 1
    devx = np.max(np.abs(d['Sx'][:, 1] / A - np.cos(pred_phase(d['Sx'][:, 0], N))))
    devy = np.max(np.abs(d['Sy'][:, 1] / A + np.sin(pred_phase(d['Sy'][:, 0], N))))
    # Delta that best fits the dashed lines, as a check that the axes and the stated detuning agree
    def res(D):
        t1, t2 = d['Sx'][:, 0] / D, d['Sy'][:, 0] / D
        p1 = TAU * N * (1 - 1 / np.sqrt(1 + t1 * t1)); p2 = TAU * N * (1 - 1 / np.sqrt(1 + t2 * t2))
        return np.concatenate([d['Sx'][:, 1] / A - np.cos(p1), d['Sy'][:, 1] / A + np.sin(p2)])
    fitD = optimize.least_squares(res, [10.0], bounds=([1.0], [100.0]))
    Dfit, devfit = fitD.x[0], float(np.max(np.abs(fitD.fun)))
    print(f'    N = {N}: {len(d["Sx"])} + {len(d["Sy"])} points on the dashes (from Omega = {d["Sx"][0, 0]:.3f} MHz), '
          f'amplitude {A:.3f} pt; largest departure '
          f'from cos and -sin of the prediction {devx:.4f} and {devy:.4f} of the amplitude; the detuning that fits '
          f'them best {Dfit:.4f} MHz, departing then by at most {devfit:.4f}')

# phases
print('\n== The phase from the pair, as a slope with its quarter turns, unwrapped in Omega')
for N in (2, 3):
    prev = 0.0
    for p in [q for q in ALL if q['N'] == N]:
        c, s = p['Sx'], -p['Sy']          # <S_x> = A cos(phi), <S_y> = -A sin(phi)
        phi = phase_by_quarters(c, s, prev)
        assert abs(((phi - math.atan2(s, c)) / TAU) - round((phi - math.atan2(s, c)) / TAU)) < 1e-12
        prev = phi
        r2 = c * c + s * s
        p['phi'] = phi
        p['sphi'] = math.sqrt((s * p['sSx']) ** 2 + (c * p['sSy']) ** 2) / r2
        p['pred'] = float(pred_phase(p['Omega_MHz'], N))
        p['v2'] = float((1 - 1 / math.sqrt(1 + (p['Omega_MHz'] / DELTA) ** 2)) / 2)
        p['coherence_pt'] = math.sqrt(r2)

with open(os.path.join(HERE, 'zhang2014-fig3a-points.json'), 'w') as f:
    json.dump([{k: (round(v, 6) if isinstance(v, float) else v) for k, v in p.items()} for p in ALL], f, indent=0)

print('  N    Omega(MHz)  v^2       predicted  measured   error    (meas-pred)/err')
for p in ALL:
    if p['N'] == 2 and ALL.index(p) % 5 == 0 or p['N'] == 3 and ALL.index(p) % 5 == 0:
        print(f'  {p["N"]}    {p["Omega_MHz"]:8.3f}   {p["v2"]:.5f}   {p["pred"]:8.4f}   {p["phi"]:8.4f}   '
              f'{p["sphi"]:.4f}   {(p["phi"] - p["pred"]) / p["sphi"]:+8.2f}')
print('  (every fifth point shown; all 100 in zhang2014-fig3a-points.json)')


def wfit(x, y, s):
    x, y, s = map(np.asarray, (x, y, s))
    w = 1 / s ** 2
    X = np.vstack([np.ones_like(x), x]).T
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    a, b = cov @ (X.T @ (w * y))
    chi2 = float(np.sum(w * (y - a - b * x) ** 2))
    return a, b, math.sqrt(cov[0, 0]), math.sqrt(cov[1, 1]), chi2


print('\n== B1 (the counted experiment): a straight line of measured phase against predicted, weighted by the bars')
x = np.array([p['pred'] for p in ALL]); y = np.array([p['phi'] for p in ALL]); s = np.array([p['sphi'] for p in ALL])
a, b, sa, sb, chi2f = wfit(x, y, s)
n = len(x)
za, zb = a / sa, (b - 1) / sb
scale = math.sqrt(chi2f / (n - 2))
print(f'  all {n} points: slope {b:.4f} +- {sb:.4f} ({zb:+.1f} errors from 1), intercept {a:+.4f} +- {sa:.4f} rad '
      f'({za:+.1f} errors from 0); the line\'s chi2 {chi2f:.1f} on {n - 2}')
print(f'  (errors scaled by the line\'s own scatter, sqrt(chi2/dof) = {scale:.2f}: slope +- {sb * scale:.4f}, '
      f'{(b - 1) / (sb * scale):+.1f}; intercept +- {sa * scale:.4f}, {a / (sa * scale):+.1f}; reported, not counted)')
B1 = 'killed' if abs(za) > 3 or abs(zb) > 3 else 'not killed'
print(f'  B1: {B1}')
for N in (2, 3):
    sub = [p for p in ALL if p['N'] == N]
    a2, b2, sa2, sb2, c2 = wfit([p['pred'] for p in sub], [p['phi'] for p in sub], [p['sphi'] for p in sub])
    print(f'    N = {N} alone (reported): slope {b2:.4f} +- {sb2:.4f}, intercept {a2:+.4f} +- {sa2:.4f}, '
          f'chi2 {c2:.1f} on {len(sub) - 2}')

print('\n== B2 (all counted points together): chi2 of (measured - predicted)/error, nothing fitted')
chi2 = float(np.sum(((y - x) / s) ** 2))
pB2 = float(stats.chi2.sf(chi2, n))
print(f'  chi2 {chi2:.1f} on {n}, p = {pB2:.3g}')
B2 = 'killed' if pB2 <= 0.001 else 'not killed'
print(f'  B2: {B2}')
print('\n== B3: untested (Fig. 4(b) holds one N scan at one detuning; set-up, written before the run)')
print('== B4: untested (no counted paper reports the carried state\'s population along the cone\'s axis)')

print('\n== Reported, not counted')
# the ratio of measured to predicted where the phase is not small
ratio = [(p['phi'] / p['pred']) for p in ALL if p['pred'] > 1.0]
print(f'  measured over predicted where the prediction passes 1 rad: median {np.median(ratio):.3f}, '
      f'range {min(ratio):.3f} to {max(ratio):.3f} ({len(ratio)} points)')
# one effective scale of Omega fitted to the measured phases (the paper's device, Omega_eff, here mine)
for N in (2, 3):
    sub = [p for p in ALL if p['N'] == N]
    om = np.array([p['Omega_MHz'] for p in sub]); ph = np.array([p['phi'] for p in sub]); e = np.array([p['sphi'] for p in sub])
    r = optimize.least_squares(lambda kk: (pred_phase(kk[0] * om, N) - ph) / e, [1.0])
    kk = r.x[0]; c2 = float(np.sum(r.fun ** 2))
    print(f'  N = {N}: one scale on Omega fitted to the measured phases, Omega_eff/Omega = {kk:.4f}; chi2 then {c2:.1f} '
          f'on {len(sub) - 1}')
# the authors' red fits, read back the same way
for N in (2, 3):
    info = INFO[N]
    reds = info['reds'][:2]
    curves = []
    for cv in reds:
        P = np.array(sorted((info['om'](xx), info['y0'] - yy) for xx, yy in cv['pts']))
        curves.append(P)
    cx = min(curves, key=lambda P: -abs(P[0, 1]))  # the one starting far from zero is <S_x>
    cy = [P for P in curves if P is not cx][0]
    grid = np.linspace(max(cx[0, 0], cy[0, 0]) + 0.01, min(cx[-1, 0], cy[-1, 0]) - 0.01, 400)
    X = np.interp(grid, cx[:, 0], cx[:, 1]); Y = np.interp(grid, cy[:, 0], cy[:, 1])
    ph = np.unwrap(np.arctan2(-Y, X))
    r = optimize.least_squares(lambda kk: pred_phase(kk[0] * grid, N) + kk[1] - ph, [1.2, 0.0])
    print(f'  N = {N}: the authors\' red fit read back: its phase is the prediction with Omega scaled by '
          f'{r.x[0]:.4f} and a constant {r.x[1]:+.4f} rad (largest residual {np.max(np.abs(r.fun)):.4f} rad)')

# Fig. 3(c): the measured phase against the corrected solid angle (units of pi), five series
print('\n  Fig. 3(c), against the solid angle corrected by Omega_eff (the paper\'s own comparison)')
bot = [ch for ch in page.chars if ch['text'] == '(cid:127)' and ch['top'] > 430]
Lb = [l for l in page.lines if l['top'] > 430]
words = page.extract_words(x_tolerance=1.5, y_tolerance=1.5)
xt = sorted((w for w in words if 730 < w['top'] < 746), key=lambda w: w['x0'])
xmaj = sorted(set(round(l['x0'], 2) for l in Lb if thin(l) and vert(l) and 2.5 < l['bottom'] - l['top'] < 6
                  and l['top'] > 700))
# the panel's x ticks: map each label to the nearest tick mark at the bottom frame
xpairs = []
for w in xt:
    try:
        float(w['text'])
    except ValueError:
        continue
    cxw = (w['x0'] + w['x1']) / 2
    tx = min(xmaj, key=lambda t: abs(t - cxw))
    xpairs.append((tx, float(w['text'])))
kx, cx0 = np.polyfit(*zip(*xpairs), 1)
# the y labels: 2, 1, 0, -1, -2, the minus a Mathematica1 glyph beside the digit; read by position
digits = [ch for ch in page.chars if ch['text'] in ('0', '1', '2') and 66 < ch['x0'] < 72 and 450 < ch['top'] < 700]
ypairs = []
for ch in digits:
    yc = (ch['top'] + ch['bottom']) / 2
    neg = any(m['fontname'].endswith('Mathematica1') and m['x0'] < ch['x0'] and abs((m['top'] + m['bottom']) / 2 - yc) < 3
              for m in page.chars)
    ypairs.append((yc, -float(ch['text']) if neg else float(ch['text'])))
ymaj = sorted(set(round(l['top'], 2) for l in Lb if thin(l) and horz(l) and 2.5 < l['x1'] - l['x0'] < 6))
ypairs = [(min(ymaj, key=lambda t: abs(t - yc)), v) for yc, v in ypairs]
ky, cy0 = np.polyfit(*zip(*ypairs), 1)
P3 = np.array([(kx * ((ch['x0'] + ch['x1']) / 2) + cx0, ky * ((ch['top'] + ch['bottom']) / 2) + cy0) for ch in bot])
print(f'    {len(P3)} markers; x from {len(xpairs)} labelled ticks, y from {len(ypairs)} '
      f'(both in units of pi; glyph centres, not bars)')
assign = {}
for xx, yy in P3:
    Nn = min((3, 2, 0, -2, -3), key=lambda m: abs(yy - m * xx))
    assign.setdefault(Nn, []).append((xx, yy))
for Nn in (3, 2, 0, -2, -3):
    A_ = np.array(assign.get(Nn, []))
    if len(A_) == 0:
        continue
    if Nn == 0:
        print(f'    N =  0: {len(A_)} points, mean {A_[:, 1].mean():+.4f} pi')
    else:
        sl = float(np.sum(A_[:, 0] * A_[:, 1]) / np.sum(A_[:, 0] ** 2))
        print(f'    N = {Nn:+d}: {len(A_)} points, slope through the origin {sl:+.3f} (the drawn line {Nn:+d})')

# Berger et al. 2013, Fig. 2(a): the four radial-noise histograms' means, from the raster (reported, not counted)
print('\n  Berger et al. 2013, Fig. 2(a), radial noise, means of the four histograms (raster; reported, not counted)')
im = np.asarray(Image.open(BPNG).convert('RGB')).astype(int)
dark = im.sum(axis=2) < 250
ticks = [x_ for x_ in range(95, 574) if dark[57, x_] and dark[58, x_] and not dark[57, x_ - 1]]
assert len(ticks) == 3, ticks          # 0, pi, 2 pi on the top frame
kb, cb = np.polyfit(ticks, [0.0, math.pi, TAU], 1)
base = 345
BM = []
fills = {'pi/16': (255, 166, 146), '3pi/16': (254, 201, 128), '8pi/16': (176, 148, 167), '15pi/16': (128, 128, 128)}
Avals = {'pi/16': math.pi / 16, '3pi/16': 3 * math.pi / 16, '8pi/16': 8 * math.pi / 16, '15pi/16': 15 * math.pi / 16}
print(f'    ticks 0, pi, 2 pi at columns {ticks}; a column is {kb:.5f} rad')
for nm, col in fills.items():
    m = np.all(im == np.array(col), axis=2)
    hs, gs = [], []
    for x_ in range(96, 573):
        rows = np.nonzero(m[57:base, x_])[0]
        if len(rows):
            hs.append(base - (57 + rows.min())); gs.append(kb * x_ + cb)
    hs, gs = np.array(hs, float), np.array(gs)
    mean = float(np.sum(hs * gs) / np.sum(hs))
    A = Avals[nm]
    print(f'    A = {nm:7s} ({A:.4f} sr; two-level echo phase 2A = {2 * A:.4f}): mean {mean:.3f} rad, '
          f'mean/A = {mean / A:.3f}')
    BM.append((A, mean))

bA, bm = np.array(BM).T
sl_b, ic_b = np.polyfit(bA, bm, 1)
print(f'    a line through the four: mean = {ic_b:+.3f} rad + {sl_b:.3f} A (the two-level echo: 0 + 2 A); '
      f'the bars were read where the fits and each other leave them visible')

# Leek et al. 2007 (HOL run 2's points), re-read in v^2: an identity check
print('\n  Leek et al. 2007 (HOL run 2\'s 192 points), re-read in v^2 (an identity check, reported, not counted again)')
P = json.load(open(os.path.join(HERE, '..', 'hol', 'leek2007-fig3a-points.json')))
labels = [(195, 225, 145, 185), (625, 725, 150, 190), (450, 485, 295, 325), (800, 835, 345, 375),
          (535, 605, 480, 505), (800, 835, 650, 680), (425, 460, 715, 750), (625, 725, 830, 865)]
inlab = lambda x_, y_: any(a_ <= x_ <= b_ and c_ <= y_ <= d_ for a_, b_, c_, d_ in labels)
_k, _c = np.polyfit([364, 513, 810], [math.pi, 0, -TAU], 1)
X_, Y_ = [], []
for kind in ('open', 'fill'):
    for x_, y_, _ in P[kind]:
        if inlab(x_, y_):
            continue
        th = (x_ - 170) / ((846 - 170) / 3) * math.pi / 4
        f_ = _k * y_ + _c
        if th < 0.3:
            continue
        nn = 1.0 if kind == 'fill' else 1.5
        sg = (1 if f_ > 0 else -1) if kind == 'fill' else (1 if f_ > 0.45 else -1 if f_ < -0.45 else 0)
        v2 = th / (2 * TAU)               # Theta = 4 pi v^2
        X_.append(sg * 2 * nn * TAU * 2 * v2); Y_.append(f_)
X_, Y_ = np.array(X_), np.array(Y_)
a_, b_, sa_, sb_, _ = wfit(X_, Y_, np.full(len(X_), 0.14))
print(f'    {len(X_)} points against 2n * 2 pi * 2 v^2 per state pair: slope {b_:.4f} +- {sb_:.4f}, '
      f'intercept {a_:+.3f} +- {sa_:.3f} (HOL run 2: 1.013 +- 0.003, +0.04 +- 0.01)')

print(f'\nB1 {B1}; B2 {B2}; B3 untested; B4 untested.')
