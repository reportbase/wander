"""BWL run 3 (plans/bwl-plan.md): a loop set by a rotation stage.

Run from the repository's root, with the arXiv source of quant-ph/0412216 unpacked elsewhere (it is not committed; the
figure's hash is checked here and recorded in the plan), and Ghostscript on the path:

  python3 -I runs/bwl/bwl3.py <quant-ph/0412216 EricssonFig3.ps> > runs/bwl/bwl-run3.txt

Counted (the plan's rules and the set-up written before any number was read): Ericsson, Achilles, Barreiro, Branning,
Peters and Kwiat 2005, Fig. 3. Two half-wave plates, the first at theta1 on a motorized stage, the second at 0, carry a
circular polarization round a lune enclosing the share sigma = theta1/pi of the sphere; a mixture of purity r (measured
apart, from H and V counts) gives a fringe whose phase and visibility are plotted against theta1, with bars from the
fringe fits and theory bands for r's uncertainty. Every series whose r the figure states is counted: the phases of
(a), (c), (e) and the visibilities of (b), (d), (f).

  B6: over every phase point, chi2 of (gamma - predicted)/sigma_c has p > 0.001, and one straight line of measured
      against predicted has slope 1 and intercept 0 within 3 standard errors; killed if either fails. The prediction
      is the share's in the writer's form, gamma = s atan2(r sin 2 theta1, cos 2 theta1) (a fringe slope r times the
      pure loop's, R793), its sign s from the series' own drawn curves; a measured phase is taken on the turn
      nearest it.
  B7: over every visibility point, chi2 of (v - predicted)/sigma_c has p > 0.001, the prediction
      v0 sqrt(cos^2 2 theta1 + r^2 sin^2 2 theta1) with v0 as the caption states; and at theta1 = 45 degrees (the
      hemisphere, sigma = 1/4) v/v0 equals r within 3 combined errors for every series. Killed if either fails.

The figure is a vector drawing (dvips's composition of six gnuplot 4.0 plots, turned into PDF by Ghostscript and read
with pdfplumber). A point is the zero-length stroke gnuplot's marker procedures end with; a bar is the vertical line
centred on it (half its length); a prediction's error is half the width of the series' band at the point's theta1;
sigma_c combines the two in quadrature. Checks and reports, not counted: the authors' curves read back as r and v0, the
chi2 by panel against the authors' reduced chi2, the line with its errors scaled by its own scatter, the quarter turn
at the hemisphere and the sum alone at sigma = 0 and 1/2. The comparisons under other choices (by source, v0 as the
curves draw it, the legend's +- in place of the band, (e)'s r = 0.38 at the r its curves are drawn for, without the
theta1 = 0 points) and the hemisphere's chi2 were added after the counted results were seen.
"""
import sys, os, json, hashlib, math, subprocess, tempfile
from collections import defaultdict, Counter
import numpy as np
from scipy import stats, optimize
import pdfplumber

PS = sys.argv[1]
EXPECT = 'f30ed37e2c1c340cf403e98ce3d8776ff5c7b9fa43f28141ce3cc113529925b2'
HERE = os.path.dirname(os.path.abspath(__file__))
V0 = {'b': 0.95, 'd': 0.98, 'f': 0.93}   # the caption: "95% for (b), 98% for (d), and 93% for (e)", (e) read as (f)
METHOD = {'a': 'quartz', 'b': 'quartz', 'c': 'entangled pairs', 'd': 'entangled pairs', 'e': 'laser', 'f': 'laser'}
LW = 0.2313          # gnuplot's thin line in this figure, in pt
EPS = 0.02           # pt: under one of gnuplot's units (0.023 pt here); a marker's point and its Pnt agree to 0.001


def sha256(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


print('BWL run 3: a loop set by a rotation stage (Ericsson, Achilles, Barreiro, Branning, Peters and Kwiat 2005)')
got = sha256(PS)
print(f'  {os.path.basename(PS)}: sha256 {got} ({"as recorded" if got == EXPECT else "DIFFERS from " + EXPECT})')
assert got == EXPECT
gsv = subprocess.run(['gs', '--version'], capture_output=True, text=True).stdout.strip()
print(f'  Ghostscript {gsv}, pdfplumber {pdfplumber.__version__}, numpy {np.__version__}, '
      f'scipy {__import__("scipy").__version__}')
TMP = tempfile.mkdtemp(prefix='bwl3-')
PDF = os.path.join(TMP, 'fig3.pdf')
subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-dEPSCrop', '-sDEVICE=pdfwrite', '-o', PDF, PS],
               check=True)
pg = pdfplumber.open(PDF).pages[0]


def dash(o):
    d = o.get('dash')
    return tuple(round(x, 2) for x in d[0]) if d and d[0] else ()


def path(o):
    return ''.join(p[0] for p in o['path']) if o.get('path') else ''


print('\n== Reading Fig. 3')
# The six frames, each drawn twice: (a) to (f), columns left to right, phases above and visibilities below.
fr = sorted({(round(o['x0'], 2), round(o['top'], 2), round(o['x1'], 2), round(o['bottom'], 2))
             for o in pg.rects if o['x1'] - o['x0'] > 50 and o['bottom'] - o['top'] > 100}, key=lambda b: (b[0], b[1]))
assert len(fr) == 6, fr
FR = dict(zip('abcdef', fr))
for k, b in FR.items():
    print(f'  ({k}) frame x {b[0]:.2f}..{b[2]:.2f}, y {b[1]:.2f}..{b[3]:.2f} pt ({METHOD[k]}, '
          f'{"phases" if k in "ace" else "visibilities"})')


def panel_of(x, y):
    for k, (x0, t, x1, b) in FR.items():
        if x0 - 0.01 <= x <= x1 + 0.01 and t - 0.01 <= y <= b + 0.01:
            return k
    return None


# The insets of (a) and (c), set aside: their frames are hairlines (under 0.1 pt) and their lettering is smaller than
# the panels' (under 5 pt); the region is the bounding box of both.
WORDS = pg.extract_words(keep_blank_chars=True, x_tolerance=1.5, y_tolerance=1, extra_attrs=['fontname', 'size'])
INSETS = []
for k in 'ac':
    x0, t, x1, b = FR[k]
    hl = [o for o in pg.lines if o['linewidth'] < 0.1 and max(o['x1'] - o['x0'], o['bottom'] - o['top']) > 30
          and x0 < o['x0'] < x1 and t < o['top'] < b]
    sw = [w for w in WORDS if w['size'] < 5 and x0 < w['x0'] < x1 and t < w['top'] < b]
    assert len(hl) >= 4 and sw, (k, len(hl), len(sw))
    INSETS.append((min([o['x0'] for o in hl] + [w['x0'] for w in sw]) - 0.5,
                   min([o['top'] for o in hl] + [w['top'] for w in sw]) - 0.5,
                   max([o['x1'] for o in hl] + [w['x1'] for w in sw]) + 0.5,
                   max([o['bottom'] for o in hl] + [w['bottom'] for w in sw]) + 0.5))
    print(f'  ({k}) inset set aside: x {INSETS[-1][0]:.2f}..{INSETS[-1][2]:.2f}, y {INSETS[-1][1]:.2f}..'
          f'{INSETS[-1][3]:.2f} pt')


def in_inset(x, y):
    return any(a <= x <= c and b <= y <= d for a, b, c, d in INSETS)


# Markers, by gnuplot 4.0's procedures: Box, Circle, TriU, TriD, Dia, Pent (each ending in Pnt, a zero-length stroke at
# the point), and C3, a half-filled circle with a bold outline (no Pnt of its own; the errorbar plot's Pnt is there).
SIN72 = math.sin(math.radians(72))
NAME = {'trid': 'TriD', 'circle': 'Circle', 'triu': 'TriU', 'box': 'Box', 'dia': 'Dia', 'pent': 'Pent'}


def marker(o):
    w, h = o['x1'] - o['x0'], o['bottom'] - o['top']
    if not (2 < w < 5 and 2 < h < 5) or abs(o['linewidth'] - LW) > 0.001 and abs(o['linewidth'] - 2 * LW) > 0.002:
        return None
    p, pts = path(o), o['pts']
    cx, cy = (o['x0'] + o['x1']) / 2, (o['top'] + o['bottom']) / 2
    if o['object_type'] == 'rect':
        kind, x, y = 'box', cx, cy
    elif p in ('mcccc', 'mcccch'):
        kind, x, y = 'circle', cx, cy
    elif p == 'mlllh':                                  # apex 1.12 vpt from the point, height 1.62 vpt
        vpt = h / 1.62
        apex = pts[0][1]
        if apex > (pts[1][1] + pts[2][1]) / 2:
            kind, x, y = 'trid', pts[0][0], apex - 1.12 * vpt
        else:
            kind, x, y = 'triu', pts[0][0], apex + 1.12 * vpt
    elif p == 'mllllh':
        if abs(pts[4][0] - pts[0][0]) < 1e-3 and abs(pts[4][1] - pts[0][1]) < 1e-3:
            kind, x, y = 'dia', cx, cy
        else:                                           # five vertices at radius hpt, one straight above the point
            kind, x, y = 'pent', cx, o['top'] + w / (2 * SIN72)
    else:
        return None
    return dict(kind=kind, bold=o['linewidth'] > 1.5 * LW, x=x, y=y)


PNTS = [(o['x0'], o['top']) for o in pg.lines if o['x1'] - o['x0'] < 1e-6 and o['bottom'] - o['top'] < 1e-6]
MK = []
for o in pg.curves + pg.rects:
    m = marker(o)
    if not m:
        continue
    k = panel_of(m['x'], m['y'])
    if not k or in_inset(m['x'], m['y']):
        continue
    d, (px, py) = min(((m['x'] - px) ** 2 + (m['y'] - py) ** 2, (px, py)) for px, py in PNTS)
    m.update(panel=k, off=math.sqrt(d), pnt=math.sqrt(d) < EPS)
    if m['pnt']:
        m.update(x=px, y=py)
    MK.append(m)
print(f'  {len(MK)} markers outside the insets; {sum(m["pnt"] for m in MK)} meet a Pnt, the farthest '
      f'{max(m["off"] for m in MK if m["pnt"]):.4f} pt from the point its outline gives')

# Legends: rows "r = 0.81 ± 0.01" (the ± in Symbol, set higher), each with its key marker and its key line.
rows = defaultdict(list)
for w in WORDS:
    if abs(w['size'] - 6.25) < 0.1:
        k = panel_of(w['x0'], (w['top'] + w['bottom']) / 2)
        if k:
            rows[(k, round(w['top'], 1))].append(w)
SERIES = {}
for (k, top), ws in sorted(rows.items()):
    ws.sort(key=lambda w: w['x0'])
    if not ws[0]['text'].startswith('r = '):
        continue
    r, dr = float(ws[0]['text'][4:]), None
    if len(ws) == 2:
        pm = [w for w in WORDS if w['fontname'] == 'Symbol' and abs(w['top'] - top) < 3
              and ws[0]['x0'] < w['x0'] < ws[1]['x0']]
        assert len(pm) == 1, (k, r, pm)
        dr = float(ws[1]['text'])
    else:
        assert len(ws) == 1, (k, r, [w['text'] for w in ws])
    yc = (ws[0]['top'] + ws[0]['bottom']) / 2
    key = [m for m in MK if m['panel'] == k and abs(m['y'] - yc) < 4 and ws[0]['x0'] - 30 < m['x'] < ws[0]['x0']]
    assert len(key) == 1, (k, r, key)
    key[0]['legend'] = True
    kl = [o for o in pg.lines if abs(o['top'] - key[0]['y']) < 0.05 and o['bottom'] - o['top'] < 1e-6
          and 10 < o['x1'] - o['x0'] < 30 and o['x0'] < key[0]['x'] < o['x1']]
    assert len(kl) == 1, (k, r, len(kl))
    SERIES.setdefault(k, []).append(dict(r=r, dr=dr, kind=key[0]['kind'], bold=key[0]['bold'], dash=dash(kl[0])))
SERIES['b'], SERIES['d'] = SERIES['a'], SERIES['c']        # (b) and (d) carry no legend; they share (a)'s and (c)'s


def label(sr):
    return (f'r = {sr["r"]:.2f}' + (f' +- {sr["dr"]:.2f}' if sr['dr'] is not None else '') +
            f' ({"bold " if sr["bold"] else ""}{NAME[sr["kind"]]}, dash {list(sr["dash"]) or "solid"})')


for k in 'acef':
    print(f'  ({k}) legend: ' + '; '.join(label(s) for s in SERIES[k]))

# The data: every marker that is not a legend's key, given to the series of its kind (and weight) in its panel.
DATA = defaultdict(list)
for m in MK:
    if m.get('legend'):
        continue
    s = [i for i, q in enumerate(SERIES[m['panel']]) if q['kind'] == m['kind'] and q['bold'] == m['bold']]
    assert len(s) == 1 and m['pnt'], m
    DATA[(m['panel'], s[0])].append(m)
for ms in DATA.values():
    ms.sort(key=lambda m: m['x'])
for k in 'abcdef':
    print(f'  ({k}) points: ' + ', '.join(f'{len(DATA[(k, i)])}' for i in range(len(SERIES[k]))) +
          f' (series in the legend\'s order); {sum(len(DATA[(k, i)]) for i in range(len(SERIES[k])))} in all')

# Error bars: a vertical line centred on the point, drawn once solid (the errorbar plot) and once in the series' line
# type, with a cap at each end. A solid series' own two copies are both solid, and so is the errorbar plot's copy of
# any other series' bar through a point within EPS; each such series takes back its own copy.
VL = [o for o in pg.lines if o['x1'] - o['x0'] < 1e-6 and o['bottom'] - o['top'] > 1e-6
      and abs(o['linewidth'] - LW) < 0.001]
HL = [o for o in pg.lines if o['bottom'] - o['top'] < 1e-6 and 2.5 < o['x1'] - o['x0'] < 3.3]


def bars_at(x, y):
    return [o for o in VL if abs(o['x0'] - x) < 0.01 and abs((o['top'] + o['bottom']) / 2 - y) < EPS]


for (k, i), ms in DATA.items():
    sd = SERIES[k][i]['dash']
    for m in ms:
        bars = bars_at(m['x'], m['y'])
        own = [o for o in bars if dash(o) == sd]
        if sd == ():
            for (k2, i2), ms2 in DATA.items():
                if k2 != k or i2 == i:
                    continue
                for m2 in ms2:
                    if abs(m2['x'] - m['x']) < 0.01 and abs(m2['y'] - m['y']) < 0.05:
                        b2 = [o for o in bars_at(m2['x'], m2['y']) if dash(o) == SERIES[k2][i2]['dash']]
                        assert len(b2) == 1 and SERIES[k2][i2]['dash'] != (), (k, i, k2, i2)
                        L2, M2 = b2[0]['bottom'] - b2[0]['top'], (b2[0]['top'] + b2[0]['bottom']) / 2
                        j = [n for n, o in enumerate(own) if abs((o['bottom'] - o['top']) - L2) < 0.002
                             and abs((o['top'] + o['bottom']) / 2 - M2) < 0.002]
                        if j:
                            own.pop(j[0])
        L = [o['bottom'] - o['top'] for o in own]
        assert len(L) == (2 if sd == () else 1) and max(L) - min(L) < 0.005, (k, i, m['x'], m['y'], L)
        m['bar_pt'] = L[0] / 2
        m['solid_copy'] = any(dash(o) == () and abs((o['bottom'] - o['top']) - L[0]) < 0.005 for o in bars)
        m['caps'] = sum(1 for o in HL if abs((o['x0'] + o['x1']) / 2 - m['x']) < 0.01
                        and min(abs(o['top'] - (m['y'] - m['bar_pt'])), abs(o['top'] - (m['y'] + m['bar_pt']))) < EPS)
ALL = [m for ms in DATA.values() for m in ms]
print(f'  bars: every one of the {len(ALL)} points has one in its own line type, '
      f'{sum(m["solid_copy"] for m in ALL)} with the errorbar plot\'s solid copy of the same length, '
      f'{sum(m["caps"] >= 4 for m in ALL)} with both copies of both caps')
assert all(m['solid_copy'] and m['caps'] >= 4 for m in ALL)

# Bands: two curves of 100 points (fewer where Ghostscript merged repeated points) in the series' line type, at 1.5
# times the thin line. In (f) two series are solid; each solid curve goes to the series whose points lie nearest it.
LC = [o for o in pg.curves if len(o['pts']) >= 20 and abs(o['linewidth'] - 1.5 * LW) < 0.002]


def curve_xy(o):
    pts = sorted(o['pts'])
    return np.array([p[0] for p in pts]), np.array([p[1] for p in pts])


EDGES = {}
for k in 'abcdef':
    x0, t, x1, b = FR[k]
    cs = [o for o in LC if x0 - 0.01 <= o['x0'] and o['x1'] <= x1 + 0.01 and t - 0.01 <= o['top']
          and o['bottom'] <= b + 0.01]
    assert len(cs) == 2 * len(SERIES[k]), (k, len(cs))
    for i, sr in enumerate(SERIES[k]):
        mine = [o for o in cs if dash(o) == sr['dash']]
        if len(mine) > 2:
            same = [j for j, q in enumerate(SERIES[k]) if q['dash'] == sr['dash']]

            def gap(o, j):
                X, Y = curve_xy(o)
                return np.mean([abs(np.interp(m['x'], X, Y) - m['y']) for m in DATA[(k, j)]])
            mine = [o for o in mine if min(same, key=lambda j: gap(o, j)) == i]
        assert len(mine) == 2, (k, i, len(mine))
        EDGES[(k, i)] = [curve_xy(o) for o in mine]
        for m in DATA[(k, i)]:
            ys = []
            for X, Y in EDGES[(k, i)]:
                assert X[0] - 0.01 <= m['x'] <= X[-1] + 0.01, (k, i, m['x'])
                ys.append(float(np.interp(m['x'], X, Y)))
            m['band_pt'], m['band_mid_pt'] = abs(ys[0] - ys[1]) / 2, (ys[0] + ys[1]) / 2
print(f'  bands: two curves for every series ({len(EDGES)} series), each spanning every point of its series')


# Axes from their own ticks: each label's centre to its nearest tick on the frame's left (y) or bottom (x) edge, then
# a straight line through the labelled ticks. The theta1 labels stand under (b), (d) and (f), which (a), (c), (e) share.
def number(t):
    return float(t.replace('−', '-').strip())


def is_number(t):
    try:
        number(t)
        return True
    except ValueError:
        return False


AX = {}
for k in 'abcdef':
    x0, t, x1, b = FR[k]
    yt = sorted({round(o['top'], 3) for o in pg.lines if o['bottom'] - o['top'] < 1e-6
                 and 1.2 < o['x1'] - o['x0'] < 1.8 and abs(o['x0'] - x0) < 0.05 and abs(o['linewidth'] - LW) < 0.001
                 and dash(o) == () and t <= o['top'] <= b})
    yl = [w for w in WORDS if abs(w['size'] - 6.25) < 0.1 and w['x1'] <= x0 and x0 - 25 < w['x0']
          and t - 1 <= (w['top'] + w['bottom']) / 2 <= b + 1 and is_number(w['text'])]
    bx0, bt, bx1, bb = FR[{'a': 'b', 'c': 'd', 'e': 'f'}.get(k, k)]
    xt = sorted({round(o['x0'], 3) for o in pg.lines if o['x1'] - o['x0'] < 1e-6
                 and 1.2 < o['bottom'] - o['top'] < 1.8 and abs(o['bottom'] - b) < 0.05 and x0 <= o['x0'] <= x1
                 and abs(o['linewidth'] - LW) < 0.001 and dash(o) == ()})
    xl = [w for w in WORDS if abs(w['size'] - 6.25) < 0.1 and bb < w['top'] < bb + 8 and bx0 - 5 < w['x0'] < bx1
          and is_number(w['text'])]

    def fit(ticks, labels, along):
        pairs = []
        for w in labels:
            c = (w['x0'] + w['x1']) / 2 if along == 'x' else (w['top'] + w['bottom']) / 2
            tk = min(ticks, key=lambda u: abs(u - c))
            assert abs(tk - c) < 3, (k, along, w['text'], tk, c)
            pairs.append((tk, number(w['text'])))
        pairs.sort()
        assert len({p[0] for p in pairs}) == len(pairs) == len(ticks), (k, along, pairs, ticks)
        A = np.polyfit([p[0] for p in pairs], [p[1] for p in pairs], 1)
        return A, pairs, max(abs(np.polyval(A, p[0]) - p[1]) for p in pairs)
    AX[k] = dict(x=fit(xt, xl, 'x'), y=fit(yt, yl, 'y'))
    for along, nm in (('x', 'theta1 (deg)'), ('y', 'phase (deg)' if k in 'ace' else 'visibility')):
        A, pairs, resid = AX[k][along]
        print(f'  ({k}) {nm}: {len(pairs)} ticks labelled {", ".join(f"{p[1]:g}" for p in pairs)}; '
              f'{abs(1 / A[0]):.4f} pt per unit, largest residual {resid:.1e}')

for (k, i), ms in DATA.items():
    ax, ay = AX[k]['x'][0], AX[k]['y'][0]
    for m in ms:
        m['theta'] = float(np.polyval(ax, m['x']))
        m['val'] = float(np.polyval(ay, m['y']))
        m['bar'] = m['bar_pt'] * abs(ay[0])
        m['band'] = m['band_pt'] * abs(ay[0])
        m['band_mid'] = float(np.polyval(ay, m['band_mid_pt']))
print(f'  theta1 read at: ' + ', '.join(f'{u:g}' for u in sorted({round(m["theta"], 3) for m in ALL})) + ' deg')
BP = [m['bar'] for m in ALL if m['panel'] in 'ace']
BV = [m['bar'] for m in ALL if m['panel'] in 'bdf']
print(f'  bars: phases {min(BP):.2f} to {max(BP):.2f} deg; visibilities {min(BV):.4f} to {max(BV):.4f}')


# The formula, the writer's form of the share's (R793): the fringe's slope r T, T = tan 2 theta1 the pure loop's.
def phase(r, th, s):
    t2 = math.radians(2 * min(th, 90.0))
    return s * math.degrees(math.atan2(r * math.sin(t2), math.cos(t2)))


def vis(r, th, v0):
    t2 = math.radians(2 * th)
    return v0 * math.sqrt(math.cos(t2) ** 2 + r * r * math.sin(t2) ** 2)


print('\n== The sign of each phase series, from its own drawn curves (read before any point is compared)')
for k in 'ace':
    ax, ay = AX[k]['x'][0], AX[k]['y'][0]
    for i, sr in enumerate(SERIES[k]):
        vals = [float(np.mean(np.polyval(ay, Y))) for X, Y in EDGES[(k, i)]]
        assert vals[0] * vals[1] > 0
        sr.setdefault('sign', {})[k] = 1 if vals[0] > 0 else -1
    print(f'  ({k}) ' + '; '.join(f'r = {sr["r"]:.2f}: {"+" if sr["sign"][k] > 0 else "-"}' for sr in SERIES[k]))

print('\n== Check, not counted: the authors\' curves read back (each edge fitted for r; the visibility edges with v0 '
      'their value at theta1 = 0)')
CHECK = []
for k in 'abcdef':
    ax, ay = AX[k]['x'][0], AX[k]['y'][0]
    for i, sr in enumerate(SERIES[k]):
        got_ = []
        for X, Y in EDGES[(k, i)]:
            th, val = np.polyval(ax, X), np.polyval(ay, Y)
            if k in 'ace':
                s = sr['sign'][k]
                f = lambda r: float(np.sum([(phase(r, a, s) - b) ** 2 for a, b in zip(th, val)]))
                v0 = None
            else:
                v0 = float(val[np.argmin(th)])
                f = lambda r: float(np.sum([(vis(r, a, v0) - b) ** 2 for a, b in zip(th, val)]))
            res = optimize.minimize_scalar(f, bounds=(0, 1.5), method='bounded', options={'xatol': 1e-7})
            got_.append((res.x, math.sqrt(res.fun / len(th)), v0))
        got_.sort()
        CHECK.append(dict(panel=k, r=sr['r'], dr=sr['dr'], edges=[g[0] for g in got_], rms=[g[1] for g in got_],
                          v0=[g[2] for g in got_]))
        print(f'  ({k}) r = {sr["r"]:.2f}' + (f' +- {sr["dr"]:.2f}' if sr['dr'] is not None else '        ') +
              f': edges at r = {got_[0][0]:.4f} and {got_[1][0]:.4f} (middle {(got_[0][0] + got_[1][0]) / 2:.4f}, '
              f'half-width {(got_[1][0] - got_[0][0]) / 2:.4f}); rms off the formula '
              f'{max(g[1] for g in got_):.2g} {"deg" if k in "ace" else ""}' +
              (f'; v0 drawn {got_[0][2]:.4f}, {got_[1][2]:.4f} (caption {V0[k]:.2f})' if k in 'bdf' else ''))

# The comparisons.
PH, VI = [], []
for (k, i), ms in sorted(DATA.items()):
    sr = SERIES[k][i]
    for m in ms:
        m['share'] = m['theta'] / 180
        if k in 'ace':
            m['pred'] = phase(sr['r'], m['theta'], sr['sign'][k])
            d = m['val'] - m['pred']
            m['diff'] = d - 360 * round(d / 360)            # the turn nearest the prediction
            m['meas'] = m['pred'] + m['diff']
        else:
            m['pred'] = vis(sr['r'], m['theta'], V0[k])
            m['diff'] = m['val'] - m['pred']
            m['meas'] = m['val']
        m['sc'] = math.sqrt(m['bar'] ** 2 + m['band'] ** 2)
        m['z'] = m['diff'] / m['sc']
        m['r'], m['dr'], m['series'] = sr['r'], sr['dr'], i
        (PH if k in 'ace' else VI).append(m)

print('\n== Every point: theta1 (deg), the share sigma = theta1/180, the reading +- its bar, the prediction +- half '
      'the band, and (reading - prediction)/sigma_c')
for k in 'abcdef':
    unit = 'deg' if k in 'ace' else ''
    for i, sr in enumerate(SERIES[k]):
        print(f'  ({k}) {label(sr)}' + (f', sign {"+" if sr["sign"][k] > 0 else "-"}' if k in 'ace' else
                                        f', v0 = {V0[k]:.2f}'))
        for m in DATA[(k, i)]:
            if k in 'ace':
                print(f'    {m["theta"]:6.2f}  {m["share"]:.4f}  {m["val"]:+8.2f} +- {m["bar"]:5.2f}  '
                      f'{m["pred"]:+8.2f} +- {m["band"]:4.2f}  {m["z"]:+6.2f}' +
                      (f'   (read {m["val"]:+.2f}, taken as {m["meas"]:+.2f})'
                       if abs(m['meas'] - m['val']) > 1e-9 else ''))
            else:
                print(f'    {m["theta"]:6.2f}  {m["share"]:.4f}  {m["val"]:.4f} +- {m["bar"]:.4f}  '
                      f'{m["pred"]:.4f} +- {m["band"]:.4f}  {m["z"]:+6.2f}')


def wfit(x, y, s):
    x, y, s = map(np.asarray, (x, y, s))
    w = 1 / s ** 2
    X = np.vstack([np.ones_like(x), x]).T
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    a, b = cov @ (X.T @ (w * y))
    chi2 = float(np.sum(w * (y - a - b * x) ** 2))
    return a, b, math.sqrt(cov[0, 0]), math.sqrt(cov[1, 1]), chi2


print('\n== B6: the share on a loop set by a stage, at every purity (every phase point of (a), (c), (e))')
z = np.array([m['z'] for m in PH])
chi2 = float(np.sum(z ** 2))
n = len(z)
pB6 = float(stats.chi2.sf(chi2, n))
print(f'  chi2 of (gamma - predicted)/sigma_c over {n} points: {chi2:.1f}, p = {pB6:.3g}')
x = np.radians([m['pred'] for m in PH]); y = np.radians([m['meas'] for m in PH]); s = np.radians([m['sc'] for m in PH])
a, b, sa, sb, chi2f = wfit(x, y, s)
za, zb = a / sa, (b - 1) / sb
scale = math.sqrt(chi2f / (n - 2))
print(f'  the line of measured against predicted, weighted: slope {b:.4f} +- {sb:.4f} ({zb:+.1f} errors from 1), '
      f'intercept {a:+.4f} +- {sa:.4f} rad ({math.degrees(a):+.2f} +- {math.degrees(sa):.2f} deg, {za:+.1f} errors '
      f'from 0); the line\'s chi2 {chi2f:.1f} on {n - 2}')
B6 = 'killed' if pB6 <= 0.001 or abs(za) > 3 or abs(zb) > 3 else 'not killed'
print(f'  B6: {B6}')

print('\n== B7: both outcomes in one fringe (every visibility point of (b), (d), (f), and the hemisphere)')
zv = np.array([m['z'] for m in VI])
chi2v = float(np.sum(zv ** 2))
nv = len(zv)
pB7 = float(stats.chi2.sf(chi2v, nv))
print(f'  chi2 of (v - predicted)/sigma_c over {nv} points: {chi2v:.1f}, p = {pB7:.3g}')
HEM = [m for m in VI if abs(m['theta'] - 45) <= 0.5]
print(f'  at the hemisphere (theta1 within 0.5 deg of 45, sigma = 1/4): {len(HEM)} points, v/v0 against the measured r')
worst = 0
for m in HEM:
    v0 = V0[m['panel']]
    se = math.sqrt((m['bar'] / v0) ** 2 + (m['band'] / v0) ** 2)
    m['hem'] = dict(ratio=m['val'] / v0, err=se, z=(m['val'] / v0 - m['r']) / se)
    worst = max(worst, abs(m['hem']['z']))
    leg = (f'; with the legend\'s +- {m["dr"]:.2f} in place of the band: '
           f'{(m["val"] / v0 - m["r"]) / math.sqrt((m["bar"] / v0) ** 2 + m["dr"] ** 2):+.2f}'
           if m['dr'] is not None else '; no +- in the legend')
    print(f'    ({m["panel"]}) r = {m["r"]:.2f}: v/v0 = {m["val"]:.4f}/{v0:.2f} = {m["hem"]["ratio"]:.4f} '
          f'+- {m["hem"]["err"]:.4f} (bar {m["bar"] / v0:.4f}, band {m["band"] / v0:.4f}): {m["hem"]["z"]:+.2f}{leg}')
B7 = 'killed' if pB7 <= 0.001 or worst > 3 else 'not killed'
print(f'  largest |z| at the hemisphere {worst:.2f} (their chi2, reported: '
      f'{sum(m["hem"]["z"] ** 2 for m in HEM):.1f} on {len(HEM)})')
print(f'  B7: {B7}')

print('\n== Reported, not counted')
AUTH = {('quartz', 'phase'): 0.98, ('entangled pairs', 'phase'): 1.14, ('quartz', 'visibility'): 1.36,
        ('entangled pairs', 'visibility'): 0.94}
print('  chi2 by panel (each point\'s sigma_c as counted; and with the bars alone, the authors\' own comparison '
      'being against curves at the measured r)')
BYP = {}
for k in 'abcdef':
    ms = [m for m in PH + VI if m['panel'] == k]
    c1 = sum(m['z'] ** 2 for m in ms)
    c2 = sum((m['diff'] / m['bar']) ** 2 for m in ms)
    what = 'phase' if k in 'ace' else 'visibility'
    au = AUTH.get((METHOD[k], what))
    BYP[k] = dict(n=len(ms), chi2=c1, chi2_bars=c2, p=float(stats.chi2.sf(c1, len(ms))))
    print(f'    ({k}) {METHOD[k]}, {"phases" if k in "ace" else "visibilities"}: {len(ms)} points, '
          f'chi2 {c1:.1f} ({c1 / len(ms):.2f} per point, '
          f'p = {BYP[k]["p"]:.3g}); bars alone {c2:.1f} ({c2 / len(ms):.2f})' +
          (f'; the authors\' weighted reduced chi2 {au:.2f}' if au else '; the text gives none'))
print('  chi2 by series:')
for k in 'abcdef':
    print(f'    ({k}) ' + '; '.join(f'r = {sr["r"]:.2f}: {sum(m["z"] ** 2 for m in DATA[(k, i)]):.1f}'
                                   for i, sr in enumerate(SERIES[k])) + f' ({10 if k == "e" else 7} points each)')
big = sorted(PH + VI, key=lambda m: -abs(m['z']))[:8]
print('  the eight largest |z|: ' + '; '.join(
    f'({m["panel"]}) r = {m["r"]:.2f} at {m["theta"]:.1f} deg: {m["z"]:+.2f}' for m in big))
print(f'  B6\'s line with its errors scaled by its own scatter (sqrt(chi2/dof) = {scale:.2f}): '
      f'slope +- {sb * scale:.4f} '
      f'({(b - 1) / (sb * scale):+.1f}), intercept +- {math.degrees(sa * scale):.2f} deg ({a / (sa * scale):+.1f})')
QT = [m for m in PH if abs(m['theta'] - 45) <= 0.5]
print(f'  the quarter turn at the hemisphere (sigma = 1/4), every r: {len(QT)} phases at 45 deg, ' +
      ', '.join(f'{m["meas"]:+.1f} +- {m["sc"]:.1f}' for m in QT) +
      f'; chi2 {sum(m["z"] ** 2 for m in QT):.1f} on {len(QT)}')
for th in (0, 90):
    E = [m for m in VI if abs(m['theta'] - th) <= 0.5]
    if E:
        rat = np.array([m['val'] / V0[m['panel']] for m in E])
        print(f'  the sum alone at sigma = {th / 180:g} (theta1 = {th}): v/v0 over {len(E)} series, '
              f'mean {rat.mean():.4f}, '
              f'from {rat.min():.4f} to {rat.max():.4f}' +
              (' (v0 is the caption\'s average of these same points: not a test)' if th == 0 else
               ' (the photons\' panels only; the laser\'s axis ends near 48 deg)'))

print('\n== Reported, not counted, added after the counted results were seen: the same comparisons under other choices')


def chi2_of(ms, pred=None, err=None):
    c = 0.0
    for m in ms:
        pr = pred(m) if pred else m['pred']
        d = m['val'] - pr
        if m['panel'] in 'ace':
            d -= 360 * round(d / 360)
        c += (d / (err(m) if err else m['sc'])) ** 2
    return c


def say(name, ms, **kw):
    c = chi2_of(ms, **kw)
    print(f'  {name}: chi2 {c:.1f} on {len(ms)} ({c / len(ms):.2f} per point), p = {stats.chi2.sf(c, len(ms)):.3g}')


PHO = [m for m in PH if m['panel'] in 'ac']; LAS = [m for m in PH if m['panel'] == 'e']
say('B6\'s chi2, the photons alone ((a), (c))', PHO)
say('B6\'s chi2, the laser alone ((e))', LAS)
say('B7\'s chi2, the photons alone ((b), (d))', [m for m in VI if m['panel'] in 'bd'])
say('B7\'s chi2, the laser alone ((f))', [m for m in VI if m['panel'] == 'f'])
V0D = {c['panel']: c['v0'][0] for c in CHECK if c['panel'] in 'bdf'}
say('B7\'s chi2 with v0 as the curves draw it (' + ', '.join(f'({k}) {v:.4f}' for k, v in V0D.items()) + ')', VI,
    pred=lambda m: vis(m['r'], m['theta'], V0D[m['panel']]))
say('B7\'s chi2 with v0 as drawn, the photons alone', [m for m in VI if m['panel'] in 'bd'],
    pred=lambda m: vis(m['r'], m['theta'], V0D[m['panel']]))


def legerr(m):
    if m['dr'] is None:
        return m['sc']
    k, sg = m['panel'], SERIES[m['panel']][m['series']].get('sign', {}).get(m['panel'])
    if k in 'ace':
        e = abs(phase(m['r'] + m['dr'], m['theta'], sg) - phase(m['r'] - m['dr'], m['theta'], sg)) / 2
    else:
        e = abs(vis(m['r'] + m['dr'], m['theta'], V0[k]) - vis(m['r'] - m['dr'], m['theta'], V0[k])) / 2
    return math.sqrt(m['bar'] ** 2 + e ** 2)


say('B6\'s chi2 with the legend\'s +- for the prediction\'s error in place of the band', PH, err=legerr)
say('B7\'s chi2 with the legend\'s +- in place of the band ((f) states none: its band kept)', VI, err=legerr)
E38 = [m for m in PH if m['panel'] == 'e' and m['r'] == 0.38]
say('(e) r = 0.38 against its stated r', E38)
say('(e) r = 0.38 against r = 0.34, the r its curves are drawn for', E38,
    pred=lambda m: phase(0.34, m['theta'], SERIES['e'][m['series']]['sign']['e']))
say('B6\'s chi2 with (e) r = 0.38 taken at 0.34', PH,
    pred=lambda m: phase(0.34 if (m['panel'], m['r']) == ('e', 0.38) else m['r'], m['theta'],
                         SERIES[m['panel']][m['series']]['sign'][m['panel']]))
NOT0 = [m for m in PH if abs(m['theta']) > 0.5]
say('B6\'s chi2 without the theta1 = 0 points (each a reference against itself)', NOT0)
print('  the largest |z| by panel: ' + '; '.join(
    f'({k}) ' + ', '.join(f'r = {m["r"]:.2f} at {m["theta"]:.0f}: {m["z"]:+.1f}' for m in
                          sorted([m for m in PH + VI if m['panel'] == k], key=lambda m: -abs(m['z']))[:3])
    for k in 'abcdef'))

with open(os.path.join(HERE, 'ericsson2005-fig3-points.json'), 'w') as f:
    json.dump({'series': {k: [{kk: vv for kk, vv in sr.items() if kk in ('r', 'dr', 'kind', 'bold')} |
                              ({'sign': sr['sign'][k]} if k in 'ace' else {'v0': V0[k]}) for sr in SERIES[k]]
                          for k in 'abcdef'},
               'points': [{kk: (round(vv, 6) if isinstance(vv, float) else vv) for kk, vv in m.items()
                           if kk in ('panel', 'series', 'r', 'dr', 'theta', 'share', 'val', 'bar', 'band', 'band_mid',
                                     'pred', 'meas', 'diff', 'sc', 'z', 'x', 'y')} for m in PH + VI],
               'curves_read_back': [{kk: ([round(u, 6) if u is not None else None for u in vv]
                                          if isinstance(vv, list) else vv) for kk, vv in c.items()} for c in CHECK],
               'by_panel': {k: {kk: round(vv, 4) if isinstance(vv, float) else vv for kk, vv in d.items()}
                            for k, d in BYP.items()}}, f, indent=0)

print(f'\nB6 {B6}; B7 {B7}. B4 and B5 untested (a lune, not a cone).')
