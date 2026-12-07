"""BWL run 2 (plans/bwl-plan.md): a loop measured apart from the phase it leaves.

Run from the repository's root, with the arXiv source of 1704.00894 unpacked elsewhere (it is not committed; the two
figures' hashes are checked here and recorded in the plan), and Ghostscript on the path:

  python3 -I runs/bwl/bwl2.py <1704.00894 fig1.eps> <1704.00894 fig2.eps> > runs/bwl/bwl-run2.txt

Counted (the plan's rules and the set-up written before any number was read): Zhang, Wang, Xiang, Yao, Wu and Yin
2017. The phase comes from Fig. 1(c), the pairs (<X>, <Y>) after the C+- echo at T_rot = 30 ns against the designed
solid angle S, had as a slope with its count of quarter turns and unwrapped by continuity in S from S = 0 (the angle
inside a quarter is the arctangent of a slope between -1 and 1, the writer's form, R793). The loop comes from Fig. 2(c),
the measured polar angle of the state carried through one C+ turn at the two designed tilts; only its cosine, the height
h, enters, and the share of the cap is v^2_m, the mean over the turn's 61 points of (1 - h)/2.

  B5: |gamma|/8 pi at the designed S of each tilt equals v^2_m within 3 combined standard errors (killed if either fails).
  B4: v^2_m equals the designed v^2 = (1 - h0)/2 within 3 errors.
  B1, B2: the phase from every pair against 2 S = a full turn times 4 v^2(S); slope 1 and intercept 0 within 3 errors,
          and the chi2 of (measured - predicted)/error with nothing fitted, p > 0.001.

Both figures are vector drawings (Illustrator EPS, turned into PDF by Ghostscript and read with pdfplumber). No error
bars are drawn, so a phase's error comes from half the smallest tick spacing of (c)'s axis in each of <X> and <Y>, and
v^2_m's error is the standard error of the mean. Checks and reports, not counted: Fig. 1(e), the authors' phase (C+- and
C-+), and the paper's own lines in (c) and (e); Fig. 2(b), the radius, and (d), the azimuth. The reported comparisons on
the points' own scatter, and the loop's share by thirds of the turn, were added after the counted results were seen.
"""
import sys, os, json, hashlib, math, subprocess, tempfile
import numpy as np
from scipy import stats
import pdfplumber

F1, F2 = sys.argv[1:3]
EXPECT = {F1: '790e8487bc22dae0b962d00b1fc5555f31660ad006ed38074fe3c06872f79990',
          F2: 'cb05b1e9dbaad33ba2f0e6b5782caf78a3a1ab0ffdaba55427b6609beabd4686'}
HERE = os.path.dirname(os.path.abspath(__file__))
TAU = 2 * math.pi
PI = math.pi


def sha256(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


print('BWL run 2: a loop measured apart from the phase it leaves (Zhang, Wang et al. 2017)')
for p, h in EXPECT.items():
    got = sha256(p)
    print(f'  {os.path.basename(p)}: sha256 {got} ({"as recorded" if got == h else "DIFFERS from " + h})')
    assert got == h
gsv = subprocess.run(['gs', '--version'], capture_output=True, text=True).stdout.strip()
print(f'  Ghostscript {gsv}, pdfplumber {pdfplumber.__version__}, numpy {np.__version__}, '
      f'scipy {__import__("scipy").__version__}')
TMP = tempfile.mkdtemp(prefix='bwl2-')


def to_pdf(eps, name):
    out = os.path.join(TMP, name)
    subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-dEPSCrop', '-sDEVICE=pdfwrite', '-o', out, eps],
                   check=True)
    return out


def col(c):
    return tuple(round(float(x), 3) for x in c) if isinstance(c, (list, tuple)) else c


def box_centre(o):
    return (o['x0'] + o['x1']) / 2, (o['top'] + o['bottom']) / 2


def clusters(objs, key_lo, key_hi, gap):
    """Group glyph outlines into labels: sorted by key_lo, a new label where the next starts past gap."""
    objs = sorted(objs, key=lambda o: o[key_lo])
    out = []
    for o in objs:
        if out and o[key_lo] <= max(q[key_hi] for q in out[-1]) + gap:
            out[-1].append(o)
        else:
            out.append([o])
    return [(min(q['x0'] for q in c), min(q['top'] for q in c), max(q['x1'] for q in c), max(q['bottom'] for q in c))
            for c in out]


def axis(ticks, labels, values, along):
    """Match each label to its nearest tick (along = 'x' or 'y'), give it its value by order, and fit a line."""
    assert len(labels) == len(values), (len(labels), len(values))
    pairs = []
    for lab, val in zip(labels, values):
        c = (lab[0] + lab[2]) / 2 if along == 'x' else (lab[1] + lab[3]) / 2
        t = min(ticks, key=lambda u: abs(u - c))
        assert abs(t - c) < 6, (t, c)
        pairs.append((t, val))
    k, c0 = np.polyfit([p[0] for p in pairs], [p[1] for p in pairs], 1)
    resid = max(abs(k * t + c0 - v) for t, v in pairs)
    return (lambda u: k * u + c0), k, pairs, resid


def phase_by_quarters(c, s, prev=None):
    """The angle of (c, s) as a count of quarter turns plus the arctangent of a slope in [-1, 1] (QSL's way, run 1's),
    with whole turns chosen by continuity with prev."""
    if abs(s) <= abs(c):
        q, m = (0, s / c) if c > 0 else (2, s / c)
    else:
        q, m = (1, -c / s) if s > 0 else (3, -c / s)
    ang = q * (PI / 2) + math.atan(m)
    if ang > PI:
        ang -= TAU
    if prev is not None:
        ang += TAU * round((prev - ang) / TAU)
    return ang


# ------------------------------------------------------------------------------------------------------------- Fig. 1
p1 = pdfplumber.open(to_pdf(F1, 'fig1.pdf')).pages[0]
RED, BLUE, BLACK, WHITE = (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, 0.0), (1.0, 1.0, 1.0)


def fig1_panel(top_lo, top_hi):
    L = [l for l in p1.lines if l['x0'] > 290 and top_lo < l['top'] < top_hi]
    fr = [l for l in L if abs(l['linewidth'] - 1.0) < 0.05 and max(l['x1'] - l['x0'], l['bottom'] - l['top']) > 150]
    left, right = min(l['x0'] for l in fr), max(l['x1'] for l in fr)
    top, bottom = min(l['top'] for l in fr), max(l['bottom'] for l in fr)
    short = [l for l in L if 4.4 < max(l['x1'] - l['x0'], l['bottom'] - l['top']) < 5.0]
    xt = sorted(set(round(l['x0'], 3) for l in short if l['x1'] - l['x0'] < 0.01
                    and (abs(l['bottom'] - bottom) < 0.6 or abs(l['top'] - bottom) < 0.6)))
    yt = sorted(set(round(l['top'], 3) for l in short if l['bottom'] - l['top'] < 0.01
                    and (abs(l['x1'] - right) < 0.6 or abs(l['x0'] - right) < 0.6)))
    glyphs = [c for c in p1.curves if c.get('fill') and col(c['non_stroking_color']) == BLACK
              and c['x1'] - c['x0'] < 20 and c['bottom'] - c['top'] < 20]
    xl = clusters([g for g in glyphs if bottom + 1 < g['top'] < bottom + 25 and left - 15 < g['x0'] < right + 15],
                  'x0', 'x1', 3.0)
    yl = clusters([g for g in glyphs if right + 1 < g['x0'] < right + 45 and top - 10 < g['top'] < bottom + 10],
                  'top', 'bottom', 2.0)
    marks = {}
    for nm, cc in (('red', RED), ('blue', BLUE), ('black', BLACK)):
        marks[nm] = sorted([box_centre(c) for c in p1.curves
                            if not c.get('fill') and col(c['stroking_color']) == cc
                            and col(c['non_stroking_color']) == WHITE and 6.8 < c['x1'] - c['x0'] < 7.4
                            and left - 5 < (c['x0'] + c['x1']) / 2 < right + 5
                            and top - 5 < (c['top'] + c['bottom']) / 2 < bottom + 5])
    lines = {nm: [c for c in p1.curves if c.get('stroke') and not c.get('fill') and col(c['stroking_color']) == cc
                  and c['x1'] - c['x0'] > 100 and left - 5 < c['x0'] and c['x1'] < right + 5
                  and top - 5 < c['top'] and c['bottom'] < bottom + 5]
             for nm, cc in (('red', RED), ('blue', BLUE))}
    return dict(left=left, right=right, top=top, bottom=bottom, xt=xt, yt=yt, xl=xl, yl=yl, marks=marks, lines=lines)


print('\n== Fig. 1(c): the pairs (<X>, <Y>) after the C+- echo at T_rot = 30 ns, against the designed solid angle S')
C = fig1_panel(300, 530)
print(f'  frame x {C["left"]:.2f}..{C["right"]:.2f}, y {C["top"]:.2f}..{C["bottom"]:.2f}; '
      f'{len(C["xt"])} tick marks on the S axis, {len(C["yt"])} on the right; {len(C["xl"])} labels under, '
      f'{len(C["yl"])} on the right (outlines)')
Sx, kS, pS, rS = axis(C['xt'], sorted(C['xl']), [0.0, PI / 2, PI], 'x')
Yy, kY, pY, rY = axis(C['yt'], sorted(C['yl'], key=lambda b: b[1]), [1.0, 0.5, 0.0, -0.5, -1.0], 'y')
print(f'  S from the ticks labelled 0, pi/2, pi: {1 / kS:.4f} pt per sr, largest residual {rS:.1e}; '
      f'every S tick: {", ".join(f"{Sx(t):.4f}" for t in C["xt"])}')
print(f'  <X>, <Y> from the ticks labelled 1.0 .. -1.0: {-1 / kY:.4f} pt per unit, largest residual {rY:.1e}; '
      f'every tick on the right: {", ".join(f"{Yy(t):+.3f}" for t in C["yt"])}')
tick_vals = sorted(Yy(t) for t in C['yt'])
step = min(b - a for a, b in zip(tick_vals, tick_vals[1:]))
SIG = step / 2
print(f'  smallest tick spacing {step:.3f}, so each of <X> and <Y> carries a reading error of {SIG:.3f} (half of it)')
reds, blues = C['marks']['red'], C['marks']['blue']
print(f'  markers: {len(reds)} red <X>, {len(blues)} blue <Y>')
PAIRS = []
for (xr, yr) in reds:
    b = min(blues, key=lambda q: abs(q[0] - xr))
    assert abs(b[0] - xr) < 0.3, (xr, b)
    PAIRS.append({'x_pt': xr, 'S': Sx(xr), 'X': Yy(yr), 'Y': Yy(b[1]), 'dx_pt': b[0] - xr})
assert len(set(round(p['x_pt'], 2) for p in PAIRS)) == len(PAIRS) == len(blues)
PAIRS.sort(key=lambda p: p['S'])
print(f'  every red marker has a blue one at its S (largest offset {max(abs(p["dx_pt"]) for p in PAIRS):.3f} pt); '
      f'{len(PAIRS)} pairs, S from {PAIRS[0]["S"]:+.4f} to {PAIRS[-1]["S"]:.4f}')

prev = 0.0
for p in PAIRS:
    c, s = p['X'], p['Y']                     # <X> = r cos(gamma), <Y> = r sin(gamma)
    phi = phase_by_quarters(c, s, prev)
    assert abs(((phi - math.atan2(s, c)) / TAU) - round((phi - math.atan2(s, c)) / TAU)) < 1e-12
    prev = phi
    r2 = c * c + s * s
    p['phi'] = phi
    p['sphi'] = math.sqrt((s * SIG) ** 2 + (c * SIG) ** 2) / r2
    p['r'] = math.sqrt(r2)
    p['gamma'] = -phi                         # C+-: gamma = -2S by the paper, so -phi is the size of the phase
    p['pred'] = 2 * p['S']                    # a full turn times 4 v^2(S), v^2 = S / 4 pi
print('  S        <X>      <Y>      r      |gamma| (rad)  error   predicted 2S  (meas-pred)/err')
for i, p in enumerate(PAIRS):
    print(f'  {p["S"]:.4f}  {p["X"]:+.4f}  {p["Y"]:+.4f}  {p["r"]:.4f}  {p["gamma"]:8.4f}     {p["sphi"]:.4f}  '
          f'{p["pred"]:8.4f}      {(p["gamma"] - p["pred"]) / p["sphi"]:+6.2f}')

# the paper's own lines in (c): read back, and the points' scatter about them (reported, not counted)
def line_pts(cv_list, fx, fy):
    P = []
    for cv in cv_list:
        P += [(fx(x), fy(y)) for x, y in cv['pts']]
    P = np.array(sorted(P))
    return P


LX = line_pts(C['lines']['red'], Sx, Yy)
LY = line_pts(C['lines']['blue'], Sx, Yy)
lo, hi = max(LX[0, 0], LY[0, 0]), min(LX[-1, 0], LY[-1, 0])
g = np.linspace(lo, hi, 600)
gx, gy = np.interp(g, LX[:, 0], LX[:, 1]), np.interp(g, LY[:, 0], LY[:, 1])
gph = -np.unwrap(np.arctan2(gy, gx))
kline = np.polyfit(g, gph, 1)
print(f'\n  Check: the paper\'s lines in (c), read back ({len(LX)} + {len(LY)} points from S = {lo:.3f} to {hi:.3f}): '
      f'their amplitude {np.median(np.hypot(gx, gy)):.4f} (the paper\'s r = 0.72), their phase {kline[0]:.4f} S '
      f'{kline[1]:+.4f} (largest departure from that line {np.max(np.abs(np.polyval(kline, g) - gph)):.4f} rad)')
inside = [p for p in PAIRS if lo <= p['S'] <= hi]
dX = np.array([p['X'] - np.interp(p['S'], LX[:, 0], LX[:, 1]) for p in inside])
dY = np.array([p['Y'] - np.interp(p['S'], LY[:, 0], LY[:, 1]) for p in inside])
dP = np.array([p['gamma'] - np.interp(p['S'], g, gph) for p in inside])
print(f'  the points about the paper\'s lines ({len(inside)} pairs inside them): r.m.s. {np.sqrt(np.mean(dX ** 2)):.4f} '
      f'in <X>, {np.sqrt(np.mean(dY ** 2)):.4f} in <Y>, {np.sqrt(np.mean(dP ** 2)):.4f} rad in the phase '
      f'(against the reading error {SIG:.3f} and the phase errors, median {np.median([p["sphi"] for p in PAIRS]):.4f} rad)')

# ------------------------------------------------------------------------------------------------------ Fig. 1(e)
print('\n== Fig. 1(e): the authors\' phase (check, not counted)')
E = fig1_panel(570, 790)
SxE, kSE, pSE, rSE = axis(E['xt'], sorted(E['xl']), [0.0, PI / 2, PI], 'x')
val = {'2π': TAU, '0': 0.0, '-2π': -TAU}
words = sorted([w for w in p1.extract_words(x_tolerance=1.5, y_tolerance=1.5)
                if w['x0'] > E['right'] and E['top'] - 12 < w['top'] < E['bottom'] + 5 and w['text'] in val],
               key=lambda w: w['top'])
wl = [(w['x0'], w['top'], w['x1'], w['bottom']) for w in words]
PhE, kPE, pPE, rPE = axis(E['yt'], wl, [val[w['text']] for w in words], 'y')
print(f'  S from the ticks labelled 0, pi/2, pi (largest residual {rSE:.1e}); the phase from the ticks labelled '
      f'2 pi, 0, -2 pi (text; largest residual {rPE:.1e})')
EP = [(SxE(x), PhE(y)) for x, y in E['marks']['black']]
Cmp = sorted([q for q in EP if q[1] > 0]); Cpm = sorted([q for q in EP if q[1] <= 0])
print(f'  {len(EP)} markers: {len(Cmp)} for C-+ (above zero), {len(Cpm)} for C+- (below)')
diffs = []
for p in PAIRS:
    q = min(Cpm, key=lambda q: abs(q[0] - p['S']))
    if abs(q[0] - p['S']) < 0.01:
        diffs.append((p['S'], p['gamma'] - (-q[1])))
dd = np.array([d for _, d in diffs])
print(f'  the phase from (c)\'s pairs against (e)\'s C+- at the same S ({len(diffs)} matched within 0.01 sr): mean '
      f'{dd.mean():+.4f} rad, r.m.s. {np.sqrt(np.mean(dd ** 2)):.4f}, largest {np.max(np.abs(dd)):.4f}')
for nm, ser, sg in (('C+-', Cpm, -1), ('C-+', Cmp, 1)):
    A = np.array(ser)
    k1 = float(np.sum(A[:, 0] * sg * A[:, 1]) / np.sum(A[:, 0] ** 2))
    a2, b2 = np.polyfit(A[:, 0], sg * A[:, 1], 1)[::-1]
    print(f'  {nm} (reported): {len(A)} points, slope through the origin {k1:.4f} (the paper: k = '
          f'{"2.04" if nm == "C+-" else "2.06"} +- 0.02), a free line {b2:.4f} S {a2:+.4f}')
LE = [cv for cv in E['lines']['red']]
for cv in LE:
    P = np.array([(SxE(x), PhE(y)) for x, y in cv['pts']])
    kk = np.polyfit(P[:, 0], P[:, 1], 1)
    print(f'  a red line in (e), read back: phase {kk[0]:+.4f} S {kk[1]:+.4f} (largest departure '
          f'{np.max(np.abs(np.polyval(kk, P[:, 0]) - P[:, 1])):.4f}; the design: -+2 S)')

# ------------------------------------------------------------------------------------------------------------- Fig. 2
print('\n== Fig. 2: the state carried through one C+ turn of 30 ns, tomographed every 0.5 ns')
p2 = pdfplumber.open(to_pdf(F2, 'fig2.pdf')).pages[0]
DARK = (0.2, 0.177, 0.169)
FILLED = [c for c in p2.curves if c.get('fill')]
rects = [r for r in p2.rects if col(r['non_stroking_color']) == DARK]
hbars = sorted([r for r in rects if r['x1'] - r['x0'] > 200], key=lambda r: r['top'])
vbars = [r for r in rects if r['bottom'] - r['top'] > 100 and r['x1'] - r['x0'] < 1.5]


def fig2_panel(name, top_lo, top_hi):
    hb = [r for r in hbars if top_lo < r['top'] < top_hi]
    top = min((r['top'] + r['bottom']) / 2 for r in hb)
    bottom = max((r['top'] + r['bottom']) / 2 for r in hb)
    vb = [r for r in vbars if top - 2 < r['top'] and r['bottom'] < bottom + 2]
    left = min((r['x0'] + r['x1']) / 2 for r in vb)
    right = max((r['x0'] + r['x1']) / 2 for r in vb)
    yt = sorted(set(round((r['top'] + r['bottom']) / 2, 3) for r in rects
                    if 3.5 < r['x1'] - r['x0'] < 4.5 and r['bottom'] - r['top'] < 0.7
                    and (abs(r['x1'] - right) < 1.0 or abs(r['x0'] - right) < 1.0) and top - 1 < r['top'] < bottom + 1))
    xt = sorted(set(round((r['x0'] + r['x1']) / 2, 3) for r in rects
                    if 3.5 < r['bottom'] - r['top'] < 4.5 and r['x1'] - r['x0'] < 0.7
                    and (abs(r['bottom'] - bottom) < 1.0 or abs(r['top'] - bottom) < 1.0) and left - 1 < r['x0'] < right + 1))
    inner = [c for c in FILLED if left - 5 < (c['x0'] + c['x1']) / 2 < right + 5
             and top - 5 < (c['top'] + c['bottom']) / 2 < bottom + 5 and 6.5 < c['x1'] - c['x0'] < 8.5
             and 6.5 < c['bottom'] - c['top'] < 8.5 and col(c['non_stroking_color']) in (DARK, BLUE)]
    size = max(set((round(c['x1'] - c['x0'], 1), round(c['bottom'] - c['top'], 1)) for c in inner),
               key=lambda s: sum(1 for c in inner if (round(c['x1'] - c['x0'], 1), round(c['bottom'] - c['top'], 1)) == s))
    ring = lambda c: abs(c['x1'] - c['x0'] - size[0]) < 0.12 and abs(c['bottom'] - c['top'] - size[1]) < 0.12
    rings = {nm: sorted([box_centre(c) for c in inner if ring(c) and col(c['non_stroking_color']) == cc])
             for nm, cc in (('pi/6', DARK), ('pi/4', BLUE))}
    glyphs = [c for c in FILLED if col(c['non_stroking_color']) == DARK and not ring(c)
              and c['x1'] - c['x0'] < 15 and c['bottom'] - c['top'] < 15]
    yl = [b for b in clusters([g for g in glyphs if right + 1 < g['x0'] < right + 50
                               and top - 20 < g['top'] < bottom + 20], 'top', 'bottom', 2.0)
          if top - 6 < (b[1] + b[3]) / 2 < bottom + 6]
    xl = clusters([g for g in glyphs if bottom + 1 < g['top'] < bottom + 25 and left - 15 < g['x0'] < right + 15],
                  'x0', 'x1', 6.0)
    return dict(name=name, left=left, right=right, top=top, bottom=bottom, yt=yt, xt=xt, yl=yl, xl=xl, rings=rings,
                size=size)


B = fig2_panel('(b)', 5, 130)
Cc = fig2_panel('(c)', 130, 258)
D = fig2_panel('(d)', 258, 385)
# (b)'s legend: one ring of each colour, set just above the legend's short red line
legend_red = [c for c in FILLED if col(c['non_stroking_color']) == RED and c['x1'] - c['x0'] < 40
              and B['top'] < c['top'] < B['bottom'] and B['left'] < c['x0'] and c['x1'] < B['right']]
assert len(legend_red) == 1, len(legend_red)
lx, ly = box_centre(legend_red[0])
for nm in ('pi/6', 'pi/4'):
    cand = [q for q in B['rings'][nm] if abs(q[0] - lx) < 3 and q[1] < ly]
    leg = min(cand, key=lambda q: ly - q[1])
    B['rings'][nm].remove(leg)
    print(f'  (b)\'s legend ring for {nm} set aside, {ly - leg[1]:.2f} pt above the legend\'s red line')
for P in (B, Cc, D):
    print(f'  {P["name"]}: frame x {P["left"]:.2f}..{P["right"]:.2f}, y {P["top"]:.2f}..{P["bottom"]:.2f}; rings '
          f'{P["size"][0]} x {P["size"][1]} pt: {len(P["rings"]["pi/6"])} for pi/6, {len(P["rings"]["pi/4"])} for '
          f'pi/4; {len(P["yt"])} ticks on the right, {len(P["yl"])} labels there; {len(P["xt"])} ticks under')
    assert len(P['rings']['pi/6']) == len(P['rings']['pi/4']) == 61

# time: from the ticks labelled 0, 10, 20, 30 under (d)
Tt, kT, pT, rT = axis(D['xt'], sorted(D['xl']), [0.0, 10.0, 20.0, 30.0], 'x')
print(f'  time from the ticks labelled 0, 10, 20, 30 under (d): {1 / kT:.4f} pt per ns, largest residual {rT:.1e}')
for P in (B, Cc):
    off = [min(D['xt'], key=lambda u: abs(u - t)) - t for t in P['xt']]
    print(f'    {P["name"]}\'s tick marks under it against (d)\'s: largest offset {max(abs(o) for o in off):.3f} pt')
for P in (B, Cc, D):
    for nm in ('pi/6', 'pi/4'):
        tt = np.array([Tt(q[0]) for q in P['rings'][nm]])
        P.setdefault('tdev', []).append(float(np.max(np.abs(tt - 0.5 * np.arange(61)))))
    print(f'    {P["name"]}: the 61 rings of each series against 0, 0.5, ..., 30 ns on (d)\'s time: largest departure '
          f'{max(P["tdev"]):.3f} ns')

Pol, kPo, pPo, rPo = axis(Cc['yt'], sorted(Cc['yl'], key=lambda b: -b[1]), [0.0, PI / 6, PI / 3], 'y')
Rad, kR, pR, rR = axis(B['yt'], sorted(B['yl'], key=lambda b: -b[1]), [0.80, 0.90, 1.00], 'y')
Azi, kA, pA, rA = axis(D['yt'], sorted(D['yl'], key=lambda b: -b[1]), [0.0, PI, TAU], 'y')
print(f'  polar angle from the ticks labelled 0, pi/6, pi/3 on (c)\'s right: largest residual {rPo:.1e} rad; '
      f'every tick there: {", ".join(f"{Pol(t) / PI:.4f} pi" for t in Cc["yt"])}')
print(f'  radius from the ticks labelled 0.80, 0.90, 1.00 on (b)\'s right: largest residual {rR:.1e}')
print(f'  azimuth from the ticks labelled 0, pi, 2 pi on (d)\'s right: largest residual {rA:.1e} rad')

LOOP = {}
for nm, th0 in (('pi/6', PI / 6), ('pi/4', PI / 4)):
    th = np.array([Pol(q[1]) for q in Cc['rings'][nm]])
    r = np.array([Rad(q[1]) for q in B['rings'][nm]])
    ph = np.array([Azi(q[1]) for q in D['rings'][nm]])
    h = np.cos(th)                                     # the writer's form: only the height enters
    v2 = (1 - h) / 2
    n = len(v2)
    m, sem = float(v2.mean()), float(v2.std(ddof=1) / math.sqrt(n))
    v2raw = (1 - r * h) / 2
    phu = np.unwrap(ph)
    dph = np.diff(phu)
    v2mid = (v2[1:] + v2[:-1]) / 2
    wmean = float(np.sum(v2mid * dph) / np.sum(dph))
    Sm = float(np.sum((1 - (h[1:] + h[:-1]) / 2) * dph))
    v2d = (1 - math.cos(th0)) / 2
    LOOP[nm] = dict(th0=th0, v2m=m, sem=sem, v2d=v2d, n=n, v2raw=float(v2raw.mean()), wmean=wmean, Sm=Sm,
                    turn=float(phu[-1] - phu[0]), rmin=float(r.min()), rmean=float(r.mean()),
                    hmin=float(h.min()), hmax=float(h.max()),
                    series=[{'t_ns': 0.5 * i, 'polar_rad': float(th[i]), 'h': float(h[i]), 'radius': float(r[i]),
                             'azimuth_rad': float(ph[i])} for i in range(n)])
    print(f'\n  theta0 = {nm}: {n} points; h from {h.min():.4f} to {h.max():.4f}; v^2_m = mean (1 - h)/2 = {m:.5f} +- '
          f'{sem:.5f} (standard error of the mean; the points\' spread {v2.std(ddof=1):.5f})')
    print(f'    reported: the designed v^2 = (1 - h0)/2 = {v2d:.5f}; with the radius kept, mean (1 - r h)/2 = '
          f'{v2raw.mean():.5f} (r from {r.min():.4f}, mean {r.mean():.4f}); weighted by the measured azimuth\'s steps, '
          f'{wmean:.5f}; the azimuth runs {phu[-1] - phu[0]:.4f} rad (a full turn {TAU:.4f}); the solid angle '
          f'integrated over it, S_m = {Sm:.4f} sr (the paper: {"0.788" if nm == "pi/6" else "1.72"}; the design '
          f'{TAU * (1 - math.cos(th0)):.4f})')

# --------------------------------------------------------------------------------------------- the predictions
print('\n== B5: |gamma|/8 pi at each tilt\'s designed S against v^2_m from the measured loop')
B5 = 'not killed'
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    St = TAU * (1 - math.cos(L_['th0']))
    near = min(PAIRS, key=lambda p: abs(p['S'] - St))
    i = PAIRS.index(near)
    lo_ = max([p for p in PAIRS if p['S'] <= St], key=lambda p: p['S'])
    hi_ = min([p for p in PAIRS if p['S'] > St], key=lambda p: p['S'])
    share, sshare = near['gamma'] / (4 * TAU), near['sphi'] / (4 * TAU)
    z = (share - L_['v2m']) / math.sqrt(sshare ** 2 + L_['sem'] ** 2)
    if abs(z) > 3:
        B5 = 'killed'
    w = (St - lo_['S']) / (hi_['S'] - lo_['S'])
    gi = lo_['gamma'] + w * (hi_['gamma'] - lo_['gamma'])
    si = max(lo_['sphi'], hi_['sphi'])
    zi = (gi / (4 * TAU) - L_['v2m']) / math.sqrt((si / (4 * TAU)) ** 2 + L_['sem'] ** 2)
    eq = min(Cpm, key=lambda q: abs(q[0] - St))
    L_.update(St=St, S_near=near['S'], gamma=near['gamma'], sgamma=near['sphi'], share=share, sshare=sshare, z=z,
              S_lo=lo_['S'], S_hi=hi_['S'], gamma_interp=gi, share_interp=gi / (4 * TAU), z_interp=zi,
              e_S=eq[0], e_gamma=-eq[1])
    print(f'  theta0 = {nm}: designed S = {St:.4f}; the nearer point drawn is at S = {near["S"]:.4f} (its neighbours '
          f'{lo_["S"]:.4f} and {hi_["S"]:.4f}); |gamma| = {near["gamma"]:.4f} +- {near["sphi"]:.4f} rad, so '
          f'|gamma|/8 pi = {share:.5f} +- {sshare:.5f}; v^2_m = {L_["v2m"]:.5f} +- {L_["sem"]:.5f}: '
          f'{z:+.2f} combined errors')
    print(f'    reported beside: the line between the neighbours at the designed S, |gamma| = {gi:.4f}, '
          f'{gi / (4 * TAU):.5f} ({zi:+.2f}); (e)\'s C+- point nearest it, at S = {eq[0]:.4f}, |gamma| = {-eq[1]:.4f}, '
          f'{-eq[1] / (4 * TAU):.5f}; the designed v^2 {L_["v2d"]:.5f}')
print(f'  B5: {B5}')

print('\n== B4: v^2_m against the designed v^2(theta0)')
B4 = 'not killed'
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    z = (L_['v2m'] - L_['v2d']) / L_['sem']
    L_['z_B4'] = z
    if abs(z) > 3:
        B4 = 'killed'
    print(f'  theta0 = {nm}: v^2_m {L_["v2m"]:.5f} +- {L_["sem"]:.5f} against {L_["v2d"]:.5f}: {z:+.1f} errors '
          f'(ratio {L_["v2m"] / L_["v2d"]:.4f})')
print(f'  B4: {B4}')


def wfit(x, y, s):
    x, y, s = map(np.asarray, (x, y, s))
    w = 1 / s ** 2
    X = np.vstack([np.ones_like(x), x]).T
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    a, b = cov @ (X.T @ (w * y))
    chi2 = float(np.sum(w * (y - a - b * x) ** 2))
    wfit.cov = cov
    return a, b, math.sqrt(cov[0, 0]), math.sqrt(cov[1, 1]), chi2


print('\n== B1 (this experiment, the designed S): a straight line of measured |gamma| against 2 S, weighted')
x = np.array([p['pred'] for p in PAIRS]); y = np.array([p['gamma'] for p in PAIRS]); s = np.array([p['sphi'] for p in PAIRS])
a, b, sa, sb, chi2f = wfit(x, y, s)
COV = wfit.cov
n = len(x)
za, zb = a / sa, (b - 1) / sb
scale = math.sqrt(chi2f / (n - 2))
print(f'  all {n} pairs: slope {b:.4f} +- {sb:.4f} ({zb:+.1f} errors from 1), intercept {a:+.4f} +- {sa:.4f} rad '
      f'({za:+.1f} errors from 0); the line\'s chi2 {chi2f:.1f} on {n - 2}')
print(f'  (errors scaled by the line\'s own scatter, sqrt(chi2/dof) = {scale:.2f}: slope +- {sb * scale:.4f}, '
      f'{(b - 1) / (sb * scale):+.1f}; intercept +- {sa * scale:.4f}, {a / (sa * scale):+.1f}; reported, not counted)')
B1 = 'killed' if abs(za) > 3 or abs(zb) > 3 else 'not killed'
print(f'  B1: {B1}')
print('\n== B2: chi2 of (measured - predicted)/error over every pair, nothing fitted')
chi2 = float(np.sum(((y - x) / s) ** 2))
pB2 = float(stats.chi2.sf(chi2, n))
print(f'  chi2 {chi2:.1f} on {n}, p = {pB2:.3g}')
B2 = 'killed' if pB2 <= 0.001 else 'not killed'
print(f'  B2: {B2}')

print('\n== Reported, not counted')
k0 = float(np.sum(np.array([p['S'] for p in PAIRS]) * y) / np.sum(np.array([p['S'] for p in PAIRS]) ** 2))
print(f'  the phase from the pairs as k S through the origin: k = {k0:.4f} (the paper: 2.04 +- 0.02 for C+-)')
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    print(f'  theta0 = {nm}: |gamma|/8 pi over v^2_m {L_["share"] / L_["v2m"]:.4f}; over the designed v^2 '
          f'{L_["share"] / L_["v2d"]:.4f}; |gamma| over the measured S_m {L_["gamma"] / L_["Sm"]:.4f} '
          f'(the echo: 2)')
SC = float(np.sqrt(np.mean(dP ** 2)))
print(f'  B5 with the phase\'s error set by the points\' own scatter about the paper\'s line ({SC:.4f} rad, '
      f'{SC / (4 * TAU):.5f} in the share) instead of half a tick:')
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    zs = (L_['share'] - L_['v2m']) / math.sqrt((SC / (4 * TAU)) ** 2 + L_['sem'] ** 2)
    zd = (L_['share'] - L_['v2d']) / (SC / (4 * TAU))
    L_.update(z_scatter=zs, z_scatter_design=zd)
    print(f'    theta0 = {nm}: {L_["share"]:.5f} +- {SC / (4 * TAU):.5f} against v^2_m {L_["v2m"]:.5f}: {zs:+.2f}; '
          f'against the designed v^2 {L_["v2d"]:.5f}: {zd:+.2f}')
print('  B5 from B1\'s line through all 36 pairs, its errors scaled by its own scatter, at each designed S:')
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    xx = 2 * L_['St']
    gl = a + b * xx
    sgl = math.sqrt(COV[0, 0] + xx * xx * COV[1, 1] + 2 * xx * COV[0, 1]) * scale
    zl = (gl / (4 * TAU) - L_['v2m']) / math.sqrt((sgl / (4 * TAU)) ** 2 + L_['sem'] ** 2)
    zld = (gl / (4 * TAU) - L_['v2d']) / (sgl / (4 * TAU))
    L_.update(share_line=gl / (4 * TAU), sshare_line=sgl / (4 * TAU), z_line=zl, z_line_design=zld)
    print(f'    theta0 = {nm}: |gamma| = {gl:.4f} +- {sgl:.4f}, the share {gl / (4 * TAU):.5f} +- {sgl / (4 * TAU):.5f}; '
          f'against v^2_m {zl:+.1f}, against the designed v^2 {zld:+.1f}')
print('  The loop over the turn: the share in each third of it (0 to 10, 10.5 to 20, 20.5 to 30 ns)')
for nm in ('pi/6', 'pi/4'):
    L_ = LOOP[nm]
    v_ = np.array([(1 - q['h']) / 2 for q in L_['series']])
    th3 = [v_[:21], v_[21:41], v_[41:]]
    L_.update(v2_thirds=[float(u.mean()) for u in th3], sv2_thirds=[float(u.std(ddof=1) / math.sqrt(len(u))) for u in th3],
              v2_t0=float(v_[0]))
    print(f'    theta0 = {nm}: at 0 ns {v_[0]:.5f}; by thirds ' +
          ', '.join(f'{u.mean():.5f} +- {u.std(ddof=1) / math.sqrt(len(u)):.5f}' for u in th3) +
          f' (the designed {L_["v2d"]:.5f})')

with open(os.path.join(HERE, 'zhang2017-fig1-fig2-points.json'), 'w') as f:
    json.dump({'fig1c_pairs': [{k: (round(v, 6) if isinstance(v, float) else v) for k, v in p.items()} for p in PAIRS],
               'fig1e_Cpm': [[round(u, 6), round(v, 6)] for u, v in Cpm],
               'fig1e_Cmp': [[round(u, 6), round(v, 6)] for u, v in Cmp],
               'fig2_loops': {nm: {k: (round(v, 6) if isinstance(v, float) else
                                       [{kk: round(vv, 6) for kk, vv in q.items()} for q in v] if k == 'series' else v)
                                   for k, v in L_.items()}
                              for nm, L_ in LOOP.items()}}, f, indent=0)

print(f'\nB5 {B5}; B4 {B4}; B1 {B1}; B2 {B2}.')
