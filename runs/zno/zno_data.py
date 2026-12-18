#!/usr/bin/env python3
"""ZNO, the data part (plans/zno-plan.md, D1 to D3).

The points are recovered from the figures the two papers' authors put on arXiv, which are vector drawings: every
symbol, error bar and axis tick is a number in the file. Nothing is read off a picture by eye and nothing is fitted.

  python3 -I runs/zno/zno_data.py <dir with Fischer's Figure3.eps, Figure4.eps, Figure5.eps> <Wang's Fig3.pdf>

  Fischer, Gutierrez-Medina and Raizen 2001, arXiv quant-ph/0104035, the e-print's source (Figure3 to Figure5.eps)
  Wang et al. 2021, arXiv 2008.00251, the e-print's source (Fig3.pdf; turned to svg here by pdftocairo)

The files are not kept in the repository; their sha256 are printed, and the points recovered are printed whole, so
the arithmetic can be done again from this output alone.
"""
import sys, re, math, hashlib, subprocess, tempfile, os

KILLED = []


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def linfit(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    res = max(abs(a + b * x - y) for x, y in zip(xs, ys))
    return a, b, res


# ---------------------------------------------------------------------------------------------------------------
# D1  Wang et al. 2021, Fig. 3: the Ramsey contrast against the storage time
# ---------------------------------------------------------------------------------------------------------------
def d1(pdf):
    print('D1. A pair kept by nothing for a long time (Wang et al. 2021, Fig. 3)')
    print('  Fig3.pdf sha256', sha(pdf))
    tmp = tempfile.mkdtemp()
    svg = os.path.join(tmp, 'fig3.svg')
    subprocess.run(['pdftocairo', '-svg', pdf, svg], check=True)
    body = open(svg).read().split('</defs>')[-1]
    FLIP = 164.0                       # the drawing's own transform, matrix(1, 0, 0, -1, 0, 164): y -> 164 - y
    marks = {'blue': [], 'red': []}
    bars = {'blue': [], 'red': []}
    xt, yt = [], []
    for p in re.findall(r'<path ([^>]*)/>', body):
        d = re.search(r' d="([^"]*)"', p).group(1)
        nums = [float(v) for v in re.findall(r'-?\d+\.?\d*', d)]
        xs, ys = nums[0::2], nums[1::2]
        flip = 'matrix(1, 0, 0, -1, 0, 164)' in p
        col = 'blue' if 'rgb(0%, 0%, 50%)' in p else 'red' if 'rgb(79.998779%, 0%, 0%)' in p else None
        if 'fill-rule="evenodd"' in p and col and not flip:
            # a filled disc, in page coordinates (y down): its centre is the middle of its extent
            marks[col].append(((min(xs) + max(xs)) / 2, FLIP - (min(ys) + max(ys)) / 2))
        elif col and flip and len(nums) == 4 and xs[0] == xs[1]:
            bars[col].append((xs[0], min(ys), max(ys)))
        elif 'stroke-width="0.144"' in p and 'butt' in p and len(nums) == 4:
            if xs[0] == xs[1] and abs(ys[0] - 26.707031) < 1e-3: xt.append(xs[0])
            if ys[0] == ys[1] and abs(xs[0] - 33.773438) < 1e-3: yt.append(ys[0])
    xt.sort(); yt.sort(reverse=True)
    # the labels on the main axes: 0, 200, ..., 1000 s across; e^0, e^-0.2, e^-0.4, e^-0.6 down
    ax, bx, rx = linfit(xt, [200.0 * i for i in range(len(xt))])
    ay, by, ry = linfit(yt, [-0.2 * i for i in range(len(yt))])
    print(f'  axes: {len(xt)} ticks across (0 to 1000 s), worst misfit {rx:.3f} s;  {len(yt)} ticks down '
          f'(ln C = 0 to -0.6), worst misfit {ry:.5f}')
    out = {}
    for col, what in (('blue', 'started at |0> or |1>'), ('red', 'started in a superposition (the four phases)')):
        print(f'  {col} points, {what}:')
        rows = []
        for (x, y) in sorted(marks[col]):
            t = ax + bx * x; lnC = ay + by * y
            b = min(bars[col], key=lambda q: abs(q[0] - x))
            lo, hi = ay + by * b[1], ay + by * b[2]
            rows.append((t, math.exp(lnC), math.exp(lo), math.exp(hi)))
            print(f'    t = {t:7.1f} s   C = {math.exp(lnC):.4f}   error bar {math.exp(lo):.4f} to {math.exp(hi):.4f}')
        out[col] = rows
    t, C, lo, hi = out['red'][-1]
    print(f'  The longest directly measured point of the superposition states: t = {t:.0f} s, C = {C:.4f} '
          f'({lo:.4f} to {hi:.4f}).')
    res = []
    for name, c in (('the plotted value', C), ('the low end of its error bar', lo)):
        steady = t / math.log(1 / c); fixed = t / (1 - c)
        res.append(min(steady, fixed))
        print(f'   from {name}: steady chance, mean interval h >= t / ln(1/C) = {steady:.0f} s;  '
              f'fixed interval, h >= t / (1 - C) = {fixed:.0f} s')
    ok = res[0] >= 500
    print(f'   the smaller bound {res[0]:.0f} s is {res[0] / 0.05:.3g} times the double pulsar\'s 0.05 s ceiling '
          f'on the adding tick (from the bar\'s low end: {res[1]:.0f} s, {res[1] / 0.05:.3g} times)')
    print(f'  => D1: {"held" if ok else "KILLED"}  (the smaller bound at least 500 s)')
    if not ok: KILLED.append('D1')
    return res


# ---------------------------------------------------------------------------------------------------------------
# D2  Fischer, Gutierrez-Medina and Raizen 2001, Figs. 3 to 5
# ---------------------------------------------------------------------------------------------------------------
def eps_points(path):
    """Every symbol of the plot area with its error bar, in the file's own units (y down)."""
    txt = open(path, encoding='latin-1').read()
    txt = txt[:txt.index('rc 0 0 0 sco %%IncludeFont: Times-Roman')] if 'Times-Roman' in txt else txt
    series = {}

    def add(kind, x, y, order):
        series.setdefault(kind, []).append((order, x, y))
    for m in re.finditer(r'(\d+) (\d+) N M 30 30 rr : ([\d. ]+) sco O', txt):
        fill = 'hollow' if m.group(3).startswith('1.000') else 'solid'
        add(fill + ' square', int(m.group(1)) + 15, int(m.group(2)) + 15, m.start())
    for m in re.finditer(r'N (\d+) (\d+) 15\.500 360 0 An C : ([\d. ]+) sco O', txt):
        fill = 'hollow' if m.group(3).startswith('1.000') else 'solid'
        add(fill + ' circle', int(m.group(1)), int(m.group(2)), m.start())
    for m in re.finditer(r'(\d+) (\d+) N M 19 -32 - 19 32 - -38 0 - C : ([\d. ]+) sco O', txt):
        fill = 'hollow' if m.group(3).startswith('1.000') else 'solid'
        # an upright triangle, base at y, apex 32 above: its centre a third of the way up
        add(fill + ' triangle', int(m.group(1)) + 19, int(m.group(2)) - 32 / 3, m.start())
    caps = {}
    for m in re.finditer(r'(\d+) (\d+) N M 62 0 - ', txt):
        caps.setdefault(int(m.group(1)) + 31, []).append((m.start(), int(m.group(2))))
    return txt, series, caps


def calibrate(txt, xvals, yvals):
    xt = [int(m.group(1)) for m in re.finditer(r'(\d+) 4510 N M 0 -41 - ', txt)]
    yt = [int(m.group(2)) for m in re.finditer(r'(9[35]6) (\d+) N M [24]1 0 - ', txt)]
    yt.sort()
    ax, bx, rx = linfit(xt, xvals)
    ay, by, ry = linfit(yt, [math.log(v) for v in yvals])
    return (ax, bx, rx), (ay, by, ry), len(xt), len(yt)


def series_table(path, xvals, yvals, legend_drop):
    txt, series, caps = eps_points(path)
    (ax, bx, rx), (ay, by, ry), nx, ny = calibrate(txt, xvals, yvals)
    print(f'  {os.path.basename(path)} sha256 {sha(path)}')
    print(f'   axes: {nx} labelled ticks across, worst misfit {rx:.3f} us;  {ny} ticks down on a logarithmic scale, '
          f'worst misfit {ry:.5f} in ln P')
    out = {}
    for kind, pts in series.items():
        pts = [p for p in pts if not legend_drop(p[1], p[2])]
        pts.sort(key=lambda p: p[1])
        rows = []
        for (order, x, y) in pts:
            # the error bar's two caps: the pair at this x nearest above and below the symbol's centre
            cs = [c for xx in (x - 2, x - 1, x, x + 1, x + 2) for c in caps.get(xx, [])]
            best = None
            for i in range(len(cs)):
                for j in range(len(cs)):
                    a, b = cs[i][1], cs[j][1]
                    if a < b and a <= y + 2 and b >= y - 2 and abs((a + b) / 2 - y) <= 3 and abs(cs[i][0] - cs[j][0]) < 400:
                        if best is None or abs((a + b) / 2 - y) < abs((best[0] + best[1]) / 2 - y):
                            best = (a, b)
            P = math.exp(ay + by * y)
            if best:
                hiP, loP = math.exp(ay + by * best[0]), math.exp(ay + by * best[1])
                err = (hiP - loP) / 2
            else:
                err = None
            rows.append((ax + bx * x, P, err))
        out[kind] = rows
    return out


def show(name, rows):
    print(f'   {name}:')
    line = '    '
    for (t, P, e) in rows:
        s = f'({t:.2f}, {P:.4f}' + (f' +-{e:.4f})' if e is not None else ', no bar)')
        if len(line) + len(s) > 118:
            print(line); line = '    '
        line += s + ' '
    print(line)


def late_rate(rows, frac):
    k = int(len(rows) * (1 - frac))
    a, b, _ = linfit([r[0] for r in rows[k:]], [math.log(r[1]) for r in rows[k:]])
    return -b, a


def interp(rows, t):
    for (a, b) in zip(rows, rows[1:]):
        if a[0] - 1e-9 <= t <= b[0] + 1e-9:
            w = (t - a[0]) / (b[0] - a[0])
            return math.exp((1 - w) * math.log(a[1]) + w * math.log(b[1]))
    return None


def compare(label, free, ser, h, per_seg):
    """P_int(n h + r) / P_int(0) against (P_free(h)/P_free(0))^n P_free(r)/P_free(0); nothing fitted."""
    f0 = free[0][1]; s0 = ser[0][1]
    fh = interp(free, h) / f0
    worst = 0.0; outside = []; above = below = 0
    print(f'   {label}: tick h = {h:.3f} us, P_free(h)/P_free(0) = {fh:.4f}, the rate at this tick '
          f'-ln P_free(h) / h = {-math.log(fh) / h:.4f} per us')
    print('     t (us)   measured   predicted   measured/predicted   2 x bar    free curve at t   in the band')
    for i, (t, P, e) in enumerate(ser):
        if i == 0: continue
        if per_seg:                       # every point is a whole number of ticks
            n, r = i, 0.0
        else:
            n = int((t + 1e-6) // h); r = t - n * h
            if r < 0.02: r = 0.0
        fr = 1.0 if r == 0.0 else interp(free, r) / f0
        pred = fh ** n * fr
        meas = P / s0
        bar2 = 2 * (e or 0.0) / s0
        band = max(bar2, 0.15 * pred)
        inside = abs(meas - pred) <= band
        ft = interp(free, t)
        ftn = ft / f0 if ft else None
        if ftn is not None and n >= 1 and not (n == 1 and r == 0.0):
            if meas > ftn: above += 1
            else: below += 1
        worst = max(worst, abs(meas / pred - 1))
        if not inside: outside.append(t)
        print(f'     {t:6.2f}   {meas:.4f}     {pred:.4f}      {meas / pred:.4f}             {bar2:.4f}     '
              f'{(f"{ftn:.4f}" if ftn is not None else "  -   ")}            {"yes" if inside else "NO"}')
    print(f'     worst departure {100 * worst:.1f}%;  points outside the band: {len(outside)} of {len(ser) - 1}'
          f'{(" (at t = " + ", ".join(f"{t:.1f}" for t in outside) + ")") if outside else ""};  '
          f'past the first tick, {above} points above the free curve and {below} below')
    return fh, outside, above, below


def d2(d):
    print('D2. The tick turned by hand (Fischer, Gutierrez-Medina and Raizen 2001, Figs. 3 to 5)')
    ok_band = True; ok_sign = True; ok_side = True
    notes = []

    # Figure 3: interrupted every 1 us (the Zeno series), V0/h = 91 kHz
    f3 = series_table(os.path.join(d, 'Figure3.eps'), [2.0 * i for i in range(11)],
                      [1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4], lambda x, y: False)
    show('Fig. 3, hollow squares, not interrupted (t in us, P)', f3['hollow square'])
    show('Fig. 3, solid circles, interrupted every 1 us', f3['solid circle'])
    free, ser = f3['hollow square'], f3['solid circle']
    h3 = free[1][0]
    print(f'   The paper corrects its times for the apparatus\'s response: the 1 us point of the free curve is plotted at '
          f'{free[1][0]:.3f} us and the interrupted points are {ser[1][0]:.3f} us apart. The tick is taken as plotted.')
    fh, out, above, below = compare('Fig. 3, every 1 us', free, ser, h3, True)
    for frac in (0.5, 1 / 3):
        lr, a = late_rate(free, frac)
        print(f'   the free curve\'s late rate (least squares on ln P over its last {frac:.2f} of points): {lr:.4f} per us, '
              f'its line met at t = 0 by ln P = {a - math.log(free[0][1]):+.4f}')
    lr3, a3 = late_rate(free, 0.5)
    r3 = -math.log(fh) / h3
    side3 = above > 0 and below == 0
    crit3 = r3 < lr3            # the plan's criterion: slows when the rate at the tick is below the late rate
    print(f'   The series lies {"above" if side3 else "not wholly above"} the free curve at equal tunnelling time. The plan\'s '
          f'criterion (the rate at the tick, {r3:.4f}, against the late rate, {lr3:.4f}) says the cycle '
          f'{"slows" if crit3 else "hastens"} the decay: {"right" if crit3 == side3 else "WRONG"}.')
    t_cross = (a3 - math.log(free[0][1])) / (lr3 - r3) if lr3 != r3 else float('nan')
    print(f'   The formula itself, P_free(h)^n against P_free(n h), puts the series above the free curve as measured; '
          f'carried on at this rate it would cross below the free curve\'s late line at t = {t_cross:.1f} us, past the last '
          f'interrupted point ({ser[-1][0]:.1f} us).')
    if out: ok_band = False; notes.append(f'Fig. 3: {len(out)} points outside the band')
    if not side3: ok_side = False
    if crit3 != side3: ok_sign = False; notes.append('Fig. 3: the late-rate criterion gives the wrong sign')

    # Figure 4: interrupted every 5 us for 40 us (the anti-Zeno series), V0/h = 116 kHz
    f4 = series_table(os.path.join(d, 'Figure4.eps'), [0, 10, 20, 30, 40],
                      [1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3], lambda x, y: False)
    show('Fig. 4, hollow squares, not interrupted', f4['hollow square'])
    show('Fig. 4, solid circles, interrupted every 5 us', f4['solid circle'])
    free, ser = f4['hollow square'], f4['solid circle']
    print(f'   Neither series is drawn from 1 at t = 0 here (free {free[0][1]:.4f}, interrupted {ser[0][1]:.4f}): each is divided by '
          f'its own point at t = 0, a ratio of two plotted values.')
    fh, out, above, below = compare('Fig. 4, every 5 us', free, ser, 5.0, False)
    for frac in (0.5, 1 / 3):
        lr, a = late_rate(free, frac)
        print(f'   the free curve\'s late rate (last {frac:.2f} of points): {lr:.4f} per us, its line met at t = 0 by '
              f'ln P = {a - math.log(free[0][1]):+.4f}')
    lr4, _ = late_rate(free, 0.5)
    r4 = -math.log(fh) / 5.0
    side4 = below > 0 and above == 0
    crit4 = r4 > lr4
    print(f'   The series lies {"below" if side4 else "not wholly below"} the free curve at equal tunnelling time ({below} below, '
          f'{above} above). The criterion ({r4:.4f} against {lr4:.4f}) says the cycle {"hastens" if crit4 else "slows"} '
          f'the decay: {"right" if crit4 else "WRONG"}.')
    if out: ok_band = False; notes.append(f'Fig. 4: {len(out)} points outside the band')
    if not below > above: ok_side = False
    if not crit4: ok_sign = False

    # Figure 5: interrupted every 5 us, the interruption 10 to 60 us long, V0/h = 91 kHz
    f5 = series_table(os.path.join(d, 'Figure5.eps'), [0, 5, 10, 15, 20, 25, 30],
                      [1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2],
                      lambda x, y: 2700 < x < 3000 and 2000 < y < 3000)       # the legend's own symbols
    names = [('solid square', 'interruption 10 us'), ('hollow circle', 'interruption 20 us'),
             ('solid circle', 'interruption 30 us'), ('hollow triangle', 'interruption 50 us'),
             ('solid triangle', 'interruption 60 us')]
    free = f5['hollow square']
    show('Fig. 5, hollow squares, not interrupted', free)
    print('   The paper: an interruption shorter than the Bloch period, 30 us, does not resolve the atoms that left from those '
          'still held, "an incomplete measurement" with "little or no effect"; past it "the effect saturates".')
    lr5, _ = late_rate(free, 0.5)
    res5 = {}
    for kind, nm in names:
        ser = f5[kind]
        show(f'Fig. 5, {kind}s, {nm}', ser)
        fh, out, above, below = compare(f'Fig. 5, every 5 us, {nm}', free, ser, 5.0, False)
        res5[nm] = (len(out), len(ser) - 1, above, below)
    r5 = -math.log(interp(free, 5.0) / free[0][1]) / 5.0
    print(f'   the free curve\'s late rate (last half of points): {lr5:.4f} per us; the rate at the 5 us tick: {r5:.4f} per us '
          f'(the criterion says the cycle hastens)')
    for nm, (o, n, above, below) in res5.items():
        print(f'   {nm}: {o} of {n} points outside the band; past the first tick {below} below the free curve, {above} above')
        complete = nm.split()[1] in ('50', '60')
        if o:
            ok_band = False; notes.append(f'Fig. 5, {nm}: {o} of {n} points outside the band'
                                          + ('' if complete else ' (an incomplete measurement by the paper\'s account)'))
        if complete and not below > above: ok_side = False
    print(f'  => D2 band: {"held" if ok_band else "KILLED"}  (every interrupted point within the larger of twice its bar and 15% '
          f'of the predicted)')
    print(f'  => D2 side: {"held" if ok_side else "KILLED"}  (the 1 us series above the free curve, the 5 us series with a '
          f'complete interruption below it)')
    print(f'  => D2 sign by the late rate: {"held" if ok_sign else "KILLED"}')
    for nn in notes: print('     ', nn)
    if not (ok_band and ok_side and ok_sign): KILLED.append('D2')


# ---------------------------------------------------------------------------------------------------------------
# D3  reported, no prediction
# ---------------------------------------------------------------------------------------------------------------
def d3(floor):
    print('D3. The tick\'s bounds side by side (reported, no prediction)')
    hbar = 1.054571817e-34; hP = 6.62607015e-34; c = 299792458.0
    print('  The adding tick (TCK run 1), a ceiling: under 2.4 s by Mercury\'s perihelion, under 0.05 s by the double pulsar.')
    print(f'  The keeping tick on one pair of an ion\'s states (D1), a floor: at least {floor[0]:.0f} s '
          f'({floor[1]:.0f} s from the bar\'s low end).')
    print('  One tick for both kinds of write, for everything, is excluded by those two numbers; the hypothesis does not ask for one.')
    nu = c / 589.0e-9
    print(f'  Z5\'s floor, the least time to reach an end, (pi/2) hbar / E with E the mean energy above the lowest:')
    print(f'   a pair in equal parts a sodium D line apart (589 nm, {nu:.3e} Hz): half a period, {1 / (2 * nu):.3e} s')
    print(f'   the ion\'s two hyperfine states (12.6 GHz): half a period, {1 / (2 * 12.6e9):.3e} s')
    G_Msun = 1.32712440018e20; Msun = 1.98841e30
    m1, m2, P = 1.338, 1.249, 8834.5
    a = (G_Msun * (m1 + m2) * P * P / (4 * math.pi ** 2)) ** (1 / 3)
    E = G_Msun * m1 * m2 * Msun / (2 * a)
    print(f'   the double pulsar\'s orbit (1.338 and 1.249 solar masses, 8,834.5 s; separation {a:.3e} m, binding energy '
          f'{E:.3e} J): {math.pi / 2 * hbar / E:.2e} s, {math.log10(0.05 / (math.pi / 2 * hbar / E)):.0f} powers of ten under its ceiling')
    print('  The window of Z4 in published tests (as a search of 18 Dec 2026 summarized them; the papers were not read):')
    print('   Norman et al. 1988: 60Co exponential from 1e-4 of a half-life, 56Mn to 45 half-lives; no departure seen.')
    print('   Rothe, Hintschich and Monkman 2006: a power law seen late in the luminescence of dissolved organic molecules.')
    print('   Fischer et al. 2001 (D2): the early departure seen and turned to both signs by the tick.')


if __name__ == '__main__':
    fdir, wpdf = sys.argv[1], sys.argv[2]
    print('ZNO, the data part: run 1\n')
    floor = d1(wpdf); print()
    d2(fdir); print()
    d3(floor); print()
    print('Killed:', ', '.join(KILLED) if KILLED else 'none')
