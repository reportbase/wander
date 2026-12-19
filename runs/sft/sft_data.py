# SFT run 1, the measured part (plans/sft-plan.md, S1, M1 to M5 and the reported rows).
#   python3 -I runs/sft/sft_data.py <Results03.pdf of arXiv 1111.4147> <Paper_ShorResults_fixed.pdf of 1507.08852>
# Written after the plan was merged. The figures are read as the files write them, through pdfplumber: a bar's
# height is its drawn path's top, a point is its marker's middle (the plan's rule; the middle of its error bar is
# given beside it), an axis is fixed by its tick marks and their labels. The pivots' pairs are composed from one
# pair got by roots; the fits are least squares on a level and the two parts of the pivot's pair. No arctangent
# and no trigonometric call. The bands are runs/sft/bands.txt's, simulated before the figure was opened.
import hashlib
import math
import os
import re
import sys

import numpy as np
import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
OK = True
ADD = 0.005                                   # added to each band for the reading (the plan)


def say(*a):
    print(*a)


def verdict(name, ok, note=""):
    global OK
    OK = OK and ok
    say("  %s: %s%s" % (name, "held" if ok else "KILLED", (" (" + note + ")") if note else ""))


def col(c):
    if c is None:
        return None
    try:
        return tuple(round(float(x), 2) for x in c)
    except TypeError:
        return round(float(c), 2)


def bands(path):
    """runs/sft/bands.txt as three tables keyed by n."""
    t = open(path).read().split('\n')
    out = {'a': {}, 'b': {}, 'cd': {}}
    cur = None
    for line in t:
        if line.startswith('Panel a'):
            cur = 'a'
        elif line.startswith('Panel b'):
            cur = 'b'
        elif line.startswith('Panels c'):
            cur = 'cd'
        f = line.split()
        if cur and f and re.match(r'^\d+$', f[0]):
            out[cur][int(f[0])] = [float(x) for x in f[1:]]
    return out


def row(table, n):
    ks = [k for k in sorted(table) if k <= n]
    return ks[-1] if ks else min(table)


def hticks(pg, x0, lo, hi):
    """The short horizontal tick marks that start at x0, between two heights, top first."""
    ys = sorted(set(round(o['top'], 2) for o in pg.lines if abs(o['top'] - o['bottom']) < 0.01
                    and abs(o['x0'] - x0) < 0.05 and o['x1'] - o['x0'] < 4 and lo < o['top'] < hi))
    return ys


def scale(ys, vals):
    """Value against height by least squares; the worst residual."""
    A = np.stack([np.ones(len(ys)), np.array(ys)], axis=1)
    co, *_ = np.linalg.lstsq(A, np.array(vals), rcond=None)
    return (lambda y: co[0] + co[1] * y), float(np.abs(A @ co - np.array(vals)).max()), abs(co[1])


def bars_of(pg, lo, hi, xlo, xhi):
    """The coloured bars of a panel and their error bars."""
    out = []
    for o in pg.rects:
        c = col(o['non_stroking_color'])
        if not (o['stroke'] and lo < o['top'] < hi and xlo < o['x0'] < xhi and isinstance(c, tuple)
                and c != (1.0, 1.0, 1.0)):
            continue
        xm = (o['x0'] + o['x1']) / 2
        st = [l for l in pg.lines if abs(l['x0'] - l['x1']) < 0.01 and abs((l['x0'] + l['x1']) / 2 - xm) < 3
              and l['top'] - 0.5 < o['top'] < l['bottom'] + 0.5 and col(l['stroking_color']) not in (0.0, 1.0)]
        out.append((xm, o['top'], (st[0]['bottom'] - st[0]['top']) / 2 if st else None))
    return sorted(out)


def words_near(pg, x0, x1, y0, y1):
    return [w['text'] for w in sorted(pg.extract_words(), key=lambda w: (w['top'], w['x0']))
            if x0 <= w['x0'] <= x1 and y0 <= w['top'] <= y1]


def fit3(vals, X):
    co, *_ = np.linalg.lstsq(X, vals, rcond=None)
    res = vals - X @ co
    return co, math.sqrt(float((res ** 2).sum()) / (len(vals) - 3))


def main(fig, fig2):
    B = bands(os.path.join(HERE, 'bands.txt'))
    say("SFT run 1, the measured part.")
    say("  %s  sha256 %s" % (os.path.basename(fig), hashlib.sha256(open(fig, 'rb').read()).hexdigest()))
    pg = pdfplumber.open(fig).pages[0]

    # ------------------------------------------------------------------------------------------------ panel a
    say("\nPanel a, the two-bit output (00, 01, 10, 11; the first digit kept written last)")
    ya = hticks(pg, 32.58, 20, 150)
    lab = words_near(pg, 20, 30, 15, 150)
    f, worst, per = scale(ya, [3 / 8, 1 / 4, 1 / 8, 0])
    say("  axis: ticks at %s; labels read %s;" % (ya, ' '.join(lab)))
    say("  taken as 3/8, 1/4, 1/8, 0; worst residual %.5f" % worst)
    ba = bars_of(pg, 20, 150, 30, 245)
    pa = [f(b[1]) for b in ba]
    sa = [b[2] * per for b in ba]
    na = float(np.median([p * (1 - p) / s ** 2 for p, s in zip(pa, sa)]))
    ra = row(B['a'], na)
    d01, d11, s_, glo, ghi = B['a'][ra]
    say("  shares %s  sum %.4f" % (', '.join('%.4f' % p for p in pa), sum(pa)))
    say("  bars   %s  n from the bars %.0f (median of p(1 - p)/sigma^2); band row n = %d" % (
        ', '.join('%.4f' % s for s in sa), na, ra))
    say("  one less half the summed differences from 3/8, 1/4, 1/8, 1/4: %.4f (stated 0.99 +- 0.04)" % (
        1 - 0.5 * sum(abs(p - q) for p, q in zip(pa, (3 / 8, 1 / 4, 1 / 8, 1 / 4)))))
    g = pa[0] - pa[2]
    say("  |01 - 1/4| = %.4f, |11 - 1/4| = %.4f (bands %.4f, %.4f); |00 + 10 - 1/2| = %.4f (band %.4f)" % (
        abs(pa[1] - 0.25), abs(pa[3] - 0.25), d01 + ADD, d11 + ADD, abs(pa[0] + pa[2] - 0.5), s_ + ADD))
    say("  00 - 10 = %.4f (band %.4f to %.4f)" % (g, glo - ADD, ghi + ADD))
    m1 = (len(ba) == 4 and abs(pa[1] - 0.25) <= d01 + ADD and abs(pa[3] - 0.25) <= d11 + ADD
          and abs(pa[0] + pa[2] - 0.5) <= s_ + ADD and glo - ADD <= g <= ghi + ADD)

    # ------------------------------------------------------------------------------------------------ panel b
    say("\nPanel b, the first read (0, 1)")
    yb = hticks(pg, 32.98, 195, 310)
    f, worst, per = scale(yb, [1 / 2, 0])
    bb = bars_of(pg, 195, 310, 30, 90)
    pb = [f(b[1]) for b in bb]
    sb = [b[2] * per for b in bb]
    nb = float(np.median([p * (1 - p) / s ** 2 for p, s in zip(pb, sb)]))
    rb = row(B['b'], nb)
    say("  axis: ticks at %s; labels read %s; taken as 1/2, 0" % (yb, ' '.join(words_near(pg, 20, 30, 195, 310))))
    say("  shares %s  sum %.4f; bars %s; n from the bars %.0f; band row n = %d" % (
        ', '.join('%.4f' % p for p in pb), sum(pb), ', '.join('%.4f' % s for s in sb), nb, rb))
    say("  |0 - 1/2| = %.4f (band %.4f)" % (abs(pb[0] - 0.5), B['b'][rb][0] + ADD))
    m2 = len(bb) == 2 and abs(pb[0] - 0.5) <= B['b'][rb][0] + ADD

    # ------------------------------------------------------------------------------------------ panels c and d
    say("\nPanels c and d, sixteen pivots, the first digit 0 (c: the second digit 0; d: the second digit 1)")
    xt = sorted(set(round(o['x0'], 2) for o in pg.lines if abs(o['x0'] - o['x1']) < 0.01
                    and 300 < o['top'] < 300.5 and o['bottom'] - o['top'] < 2.5 and o['x0'] > 100))
    say("  the pivot's axis: ticks at %s;" % xt)
    say("  labels read '%s' (p is the symbol font's pi: -p/2, 0, p/2, p, 3p/2)," % (
        ' '.join(words_near(pg, 105, 230, 296, 322))))
    say("  taken as -1/4, 0, 1/4, 1/2, 3/4 of a turn; a quarter turn is %.2f points" % (xt[2] - xt[1]))
    quarter = (xt[-1] - xt[0]) / 4
    x0 = xt[1]
    lo, hi = 0.9, 0.91                               # cos(pi/7), the root of 8x^3 - 4x^2 - 4x + 1 there
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if 8 * mid ** 3 - 4 * mid ** 2 - 4 * mid + 1 > 0 else (mid, hi)
    c7 = (lo + hi) / 2
    s7 = math.sqrt(1 - c7 * c7)
    c8, s8 = math.sqrt(2 + math.sqrt(2)) / 2, math.sqrt(2 - math.sqrt(2)) / 2

    def pair(j, c, s):
        x, y = 1.0, 0.0
        for _ in range(abs(j)):
            x, y = (x * c - y * s, x * s + y * c) if j > 0 else (x * c + y * s, y * c - x * s)
        return x, y

    series = {}
    for pname, (ylo, yhi, tx) in (('c', (170, 236, 113.67)), ('d', (240, 306, 113.41))):
        yt = hticks(pg, tx, ylo, yhi)
        f, worst, per = scale(yt, [0.5, 0.25, 0])
        for cname, cc in (('whole', (1.0, 0.0, 0.3)), ('corner', (1.0, 0.3, 0.0))):
            ms = sorted([o for o in pg.curves if o['fill'] and col(o['non_stroking_color']) == cc
                         and ylo < (o['top'] + o['bottom']) / 2 < yhi], key=lambda o: o['x0'])
            pts = []
            for o in ms:
                x, y = (o['x0'] + o['x1']) / 2, (o['top'] + o['bottom']) / 2
                st = [l for l in pg.lines if col(l['stroking_color']) == cc and abs(l['x0'] - l['x1']) < 0.01
                      and abs(l['x0'] - x) < 0.8 and l['top'] - 0.5 <= y <= l['bottom'] + 0.5]
                turn = (x - x0) / (4 * quarter)                       # in whole turns
                pts.append((turn, f(y), f((st[0]['top'] + st[0]['bottom']) / 2),
                            (st[0]['bottom'] - st[0]['top']) / 2 * per))
            series[(pname, cname)] = np.array(pts)
        say("  panel %s: ticks at %s taken as 0.5, 0.25, 0 (worst residual %.5f); %d and %d points" % (
            pname, yt, worst, len(series[(pname, 'whole')]), len(series[(pname, 'corner')])))
    turns = series[('c', 'whole')][:, 0]
    step = float(np.diff(turns).mean())
    say("  the settings: %d, %.4f of a turn apart on the axis (1/14 = %.4f, 1/16 = %.4f), from %.3f to %.3f" % (
        len(turns), step, 1 / 14, 1 / 16, turns[0], turns[-1]))
    j14 = np.round(turns * 14).astype(int)
    off = float(np.abs(turns * 14 - j14).max())
    say("  taken as whole fourteenths %d to %d (worst %.2f of a step off: the markers stand on whole points)" % (
        j14[0], j14[-1], off))
    say("  FAULT of the plan: it assumed sixteenths. The fits below use the figure's fourteenths; the plan's bands")
    say("  (simulated at sixteenths) judge, and bands simulated again at fourteenths are given beside them.")
    ok_read = all(len(v) == 16 for v in series.values()) and off < 0.2
    X = np.array([[1.0, *pair(int(j), c7, s7)] for j in j14])

    allp = np.concatenate([v[:, 2] for v in series.values()])
    alls = np.concatenate([v[:, 3] for v in series.values()])
    ncd = float(np.median(np.clip(allp, 1e-9, 1) * (1 - np.clip(allp, 0, 1)) / alls ** 2))
    rcd = row(B['cd'], ncd)
    names = ['rms_f', 'rms_l', 't', 'k', 'amp_l', 'lev_f', 'lev_l', 'e9', 'e8']
    bd = dict(zip(names, B['cd'][rcd]))
    say("  n from the 64 bars %.0f (median of p(1 - p)/sigma^2, p the bar's middle); band row n = %d" % (ncd, rcd))
    tot = sum(series[k][:, 2] for k in series)
    say("  the four series' sum at a setting: %.3f to %.3f" % (tot.min(), tot.max()))
    comp = max(float(np.abs(series[('c', k)][:, 2] + series[('d', k)][:, 2] - 0.5).max())
               for k in ('whole', 'corner'))
    say("  panel d's series are panel c's taken from 1/2, setting by setting (worst difference %.4f, by the" % comp)
    say("  bars' middles): the figure gives each herald's two outcomes a half between them. So M3 (c), the")
    say("  complement, is true by the figure's construction and tests nothing, and c and d are one series each.")

    # the bands again, at the figure's settings (reads nothing measured but the spacing and the row's n)
    rng = np.random.default_rng([20261219, 14])
    Cj = X[:, 1]
    PINV = np.linalg.pinv(X)
    sim = {k: [] for k in ('rms_f', 'rms_l', 'k', 'amp_l')}
    for q in (0.5, 0.75, 1.0):
        acc = {k: [] for k in sim}
        for _ in range(4000):
            sh = np.empty((16, 4))
            for i in range(16):
                sh[i] = rng.multinomial(rcd, [(1 + q * Cj[i]) / 4, 0.25, (1 - q * Cj[i]) / 4, 0.25]) / rcd
            co = PINV @ sh
            rms = np.sqrt(((sh - X @ co) ** 2).sum(axis=0) / 13)
            amp = np.hypot(co[1], co[2])
            acc['rms_f'].append(max(rms[0], rms[2]))
            acc['rms_l'].append(max(rms[1], rms[3]))
            acc['k'].append(abs(amp[0] - amp[2]) / (amp[0] + amp[2]))
            acc['amp_l'].append(max(amp[1], amp[3]))
        for k in sim:
            sim[k].append(np.percentile(acc[k], 99))
    b14 = {k: max(v) for k, v in sim.items()}

    res = {}
    for which, colm in (("the markers' middles (the plan's rule)", 1), ("the error bars' middles", 2)):
        say("\n  By %s:" % which)
        out = {}
        for key in (('c', 'whole'), ('d', 'whole'), ('c', 'corner'), ('d', 'corner')):
            co, rms = fit3(series[key][:, colm], X)
            out[key] = (co, rms, math.hypot(co[1], co[2]))
            say("    %s %-6s level %.4f, along %+.4f, across %+.4f, size %.4f, rms %.4f%s" % (
                key[0], key[1], co[0], co[1], co[2], out[key][2], rms,
                (", leftover slope %+.4f" % (co[2] / co[1])) if key[1] == 'whole' else ""))
        A0, A1 = out[('c', 'whole')][2], out[('d', 'whole')][2]
        kk = abs(A0 - A1) / (A0 + A1)
        rmsf = max(out[('c', 'whole')][1], out[('d', 'whole')][1])
        rmsl = max(out[('c', 'corner')][1], out[('d', 'corner')][1])
        tt = max(abs(out[('c', 'whole')][0][2] / out[('c', 'whole')][0][1]),
                 abs(out[('d', 'whole')][0][2] / out[('d', 'whole')][0][1]))
        ampl = max(out[('c', 'corner')][2], out[('d', 'corner')][2])
        say("    M3 (a) rms %.4f (band %.4f; at fourteenths %.4f)  (b) leftover slope %.4f (under 0.1989)" % (
            rmsf, bd['rms_f'] + ADD, b14['rms_f'] + ADD, tt))
        say("       (c) sizes apart %.4f (band %.4f; at fourteenths %.4f); the contrast q = %.3f and %.3f" % (
            kk, bd['k'] + ADD, b14['k'] + ADD, 4 * A0, 4 * A1))
        say("    M4 size %.4f (band %.4f; at fourteenths %.4f), rms %.4f (band %.4f; at fourteenths %.4f)" % (
            ampl, bd['amp_l'] + ADD, b14['amp_l'] + ADD, rmsl, bd['rms_l'] + ADD, b14['rms_l'] + ADD))
        say("    levels off 1/4 (reported): whole %+.4f, %+.4f (band %.4f); corner %+.4f, %+.4f (band %.4f)" % (
            out[('c', 'whole')][0][0] - 0.25, out[('d', 'whole')][0][0] - 0.25, bd['lev_f'] + ADD,
            out[('c', 'corner')][0][0] - 0.25, out[('d', 'corner')][0][0] - 0.25, bd['lev_l'] + ADD))
        res[colm] = dict(m3a=rmsf <= bd['rms_f'] + ADD, m3b=tt < 0.1989, m3c=kk <= bd['k'] + ADD,
                         m4=ampl <= bd['amp_l'] + ADD and rmsl <= bd['rms_l'] + ADD,
                         m3a14=rmsf <= b14['rms_f'] + ADD, m3c14=kk <= b14['k'] + ADD,
                         m414=ampl <= b14['amp_l'] + ADD and rmsl <= b14['rms_l'] + ADD, A=(A0 + A1) / 2,
                         out=out)
        # the same fit by the plan's assumed sixteenths, for the record
        X16 = np.array([[1.0, *pair(int(j), c8, s8)] for j in j14])
        r16 = max(fit3(series[('c', 'whole')][:, colm], X16)[1], fit3(series[('d', 'whole')][:, colm], X16)[1])
        say("    (the whole-pair series fitted as if the settings were sixteenths: rms %.4f)" % r16)

    # the residuals, where the shape is off
    co = res[1]['out'][('c', 'whole')][0]
    r = series[('c', 'whole')][:, 1] - X @ co
    say("\n  panel c's whole-pair series less its fit, setting by setting (markers):")
    say("    " + ' '.join('%+.3f' % x for x in r))
    # reported: the same series fitted with the settings 1/12, 1/14, 1/15 and 1/16 of a turn apart, counted from
    # the setting called correct. Each step's pair is got by roots: a third of a turn (-1/2, r3/2) halved twice;
    # the fourteenth above; a fifth of a turn ((r5 - 1)/4, ...) doubled, less a third; the sixteenth above.
    say("\n  reported: the whole-pair series fitted with the settings 1/m of a turn apart (markers; bars' middles):")

    def halve(p_):
        return math.sqrt((1 + p_[0]) / 2), math.sqrt((1 - p_[0]) / 2)

    third = (-0.5, math.sqrt(3) / 2)
    c5 = (math.sqrt(5) - 1) / 4
    fifth = (c5, math.sqrt(1 - c5 * c5))
    two5 = (fifth[0] ** 2 - fifth[1] ** 2, 2 * fifth[0] * fifth[1])
    fifteenth = (two5[0] * third[0] + two5[1] * third[1], two5[1] * third[0] - two5[0] * third[1])
    units = {12: halve(halve(third)), 14: (c7, s7), 15: fifteenth, 16: (c8, s8)}
    line = []
    for m in (12, 14, 15, 16):
        cm, sm = units[m]
        Xm = np.array([[1.0, *pair(int(j), cm, sm)] for j in j14])
        com, r_m = fit3(series[('c', 'whole')][:, 1], Xm)
        _, r_b = fit3(series[('c', 'whole')][:, 2], Xm)
        line.append("1/%d: %.4f; %.4f (slope %+.3f)" % (m, r_m, r_b, com[2] / com[1]))
    say("    rms, and the zero's leftover slope: " + ", ".join(line[:2]))
    say("    " + ", ".join(line[2:]))
    say("  the first and the sixteenth settings' points: %.4f and %.4f (markers), %.4f and %.4f (bars' middles)" % (
        series[('c', 'whole')][0, 1], series[('c', 'whole')][15, 1], series[('c', 'whole')][0, 2],
        series[('c', 'whole')][15, 2]))
    idx = [i for i, j in enumerate(j14) if 0 <= j <= 7]
    fid = []
    for i in idx:
        p = np.array([series[k][i, 1] for k in (('c', 'whole'), ('c', 'corner'), ('d', 'whole'), ('d', 'corner'))])
        ideal = np.array([(1 + X[i, 1]) / 4, 0.25, (1 - X[i, 1]) / 4, 0.25])
        fid.append(1 - 0.5 * np.abs(p / p.sum() - ideal).sum())
    say("  the eight settings from home to the horizon: one less half the summed differences from the ideal,")
    say("  mean %.4f. The paper states 0.916 +- 0.006 for these: NOT reproduced from the figure as drawn" % (
        float(np.mean(fid))))
    alt = []
    for i in idx:
        a_, b_ = series[('c', 'whole')][i, 1], series[('d', 'whole')][i, 1]
        alt.append(1 - 0.5 * (abs(2 * a_ - (1 + X[i, 1]) / 2) + abs(2 * b_ - (1 - X[i, 1]) / 2)))
    say("  (the whole-pair herald alone, its two outcomes to 1: %.4f; no way tried gives 0.916)." % (
        float(np.mean(alt))))

    r1 = res[1]
    cross = abs(g - r1['A'])
    say("\nM1's second part: 00 - 10 of panel a, %.4f, against the whole-pair curves' size, %.4f: apart %.4f" % (
        g, r1['A'], cross))
    say("  (band, root 2 times the |s| band at n = %d and the reading: %.4f)" % (ra, math.sqrt(2) * s_ + ADD))
    say("\nVerdicts (by the plan's rule, the markers' middles; in brackets, by the error bars' middles)")
    say("  S1, the sizes: %.0f, %.0f, %.0f against 112, 50, 600: %s" % (
        na, nb, ncd, "within a factor 3" if all(1 / 3 < a / b < 3 for a, b in ((na, 112), (nb, 50), (ncd, 600)))
        else "NOT within a factor 3"))
    verdict("M1", m1 and cross <= math.sqrt(2) * s_ + ADD)
    verdict("M2", m2)
    r2 = res[2]
    if not ok_read:
        say("  M3, M4: not testable (the points could not be matched)")
    else:
        for nm, key, k14 in (("M3 (a) the heat's shape", 'm3a', 'm3a14'), ("M3 (b) the zero", 'm3b', None),
                             ("M3 (c) the complement (no test, see above)", 'm3c', 'm3c14'),
                             ("M4 the corner", 'm4', 'm414')):
            verdict(nm, r1[key], "[%s]%s" % ("held" if r2[key] else "KILLED", "" if k14 is None else
                                             "; by the bands at fourteenths %s [%s]" % (
                                                 "held" if r1[k14] else "KILLED",
                                                 "held" if r2[k14] else "KILLED")))

    # ------------------------------------------------------------------------------------------------ panel e
    say("\nPanel e, the pivot averaged (00, 01, 10, 11)")
    ye = hticks(pg, 32.58, 330, 430)
    f, worst, per = scale(ye, [1 / 4, 1 / 8, 0])
    be = bars_of(pg, 330, 430, 30, 245)
    pe = [f(b[1]) for b in be]
    se = [b[2] * per for b in be]
    ne = float(np.median([p * (1 - p) / s ** 2 for p, s in zip(pe, se)]))
    re_ = row(B['a'], ne)
    lim = 1 / 32 + math.sqrt(2) * B['a'][re_][2] + ADD
    say("  axis: ticks at %s; labels read %s; taken as 1/4, 1/8, 0" % (
        ye, ' '.join(words_near(pg, 20, 30, 335, 430))))
    say("  shares %s  sum %.4f; bars %s" % (
        ', '.join('%.4f' % p for p in pe), sum(pe), ', '.join('%.4f' % s for s in se)))
    say("  n from the bars %.0f; band row n = %d" % (ne, re_))
    say("  |00 - 10| = %.4f (limit %.4f); reported: |01 - 1/4| = %.4f, |11 - 1/4| = %.4f" % (
        abs(pe[0] - pe[2]), lim, abs(pe[1] - 0.25), abs(pe[3] - 0.25)))
    c0 = np.mean([series[('c', 'whole')][i, 1] + series[('c', 'corner')][i, 1] for i in idx])
    c1 = np.mean([series[('d', 'whole')][i, 1] + series[('d', 'corner')][i, 1] for i in idx])
    say("  reported: panels c and d over the eight settings from home to the horizon, the first digit 0's half:")
    say("  00 = %.4f, 10 = %.4f (halves of the means %.4f and %.4f)" % (c0 / 2, c1 / 2, c0, c1))
    verdict("M5", len(be) == 4 and abs(pe[0] - pe[2]) <= lim)

    # --------------------------------------------------------------------------------------------- Monz et al.
    say("\nReported, Monz et al.: %s" % os.path.basename(fig2))
    say("  sha256 %s" % hashlib.sha256(open(fig2, 'rb').read()).hexdigest())
    p2 = pdfplumber.open(fig2).pages[0]
    blue = [o for o in p2.rects if col(o['non_stroking_color']) == (0.0, 0.0, 1.0)]
    red = [o for o in p2.rects if col(o['non_stroking_color']) == (1.0, 0.0, 0.0)]
    frames = sorted([o for o in p2.rects if col(o['non_stroking_color']) == (1.0, 1.0, 1.0)
                     and o['x1'] - o['x0'] < 200], key=lambda o: o['x0'])
    base = max(o['bottom'] for o in blue)
    unit = base - min(o['top'] for o in red)                      # the ideal's height, labelled 1.0
    say("  %d panels; the ideal's bars all %.2f points high (the axis's 1.0, 'rel. probability')" % (
        len(frames), unit))
    stated = [0.968, 0.964, 0.966, 0.901, 0.972]
    s2 = True
    for i, (fr, a) in enumerate(zip(frames, (2, 7, 8, 11, 13))):
        w = (fr['x1'] - fr['x0']) / 7.8
        h = [0.0] * 8
        ideal = [0] * 8
        for o in blue:
            if fr['x0'] - 1 < o['x0'] < fr['x1']:
                h[int(round((o['x0'] - fr['x0'] - 3.7) / w))] = base - o['top']
        for o in red:
            if fr['x0'] - 1 < o['x0'] < fr['x1']:
                ideal[int(round((o['x0'] - fr['x0']) / w))] = 1
        p = np.array(h) / sum(h)
        on = float(sum(p[k] for k in range(8) if ideal[k]))
        r_ = sum(ideal)
        sso = float(sum(math.sqrt(p[k] / r_) for k in range(8) if ideal[k]) ** 2)
        s2 = s2 and on >= stated[i] - 0.005
        say("  base %2d: orbit's slots %s; shares %s" % (a, [k for k in range(8) if ideal[k]],
                                                       ' '.join('%.3f' % x for x in p)))
        say("           on the orbit %.4f, off it %.4f; overlap from the bars %.3f (stated %.3f)" % (
            on, 1 - on, sso, stated[i]))
    say("  S2, the share on the orbit's slots no less than the stated overlap: %s" % ("so" if s2 else "NOT so"))

    say("\nThe measured part: %s." % ("nothing killed" if OK else "KILLED somewhere"))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
