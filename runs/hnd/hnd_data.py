"""HND run 1, the measured part: the points of Higgins et al. (2007), Fig. 4, against the bands of bands.txt.

    python3 -I runs/hnd/hnd_data.py <folder holding the e-print's fig4-results.pdf> > runs/hnd/run1-data.txt

The figure's file writes every mark as coordinates, so nothing is read from a picture. The rules are the plan's: a
marker's place is the middle of its drawn path, an axis is fixed by its tick marks and their labels, a point's series
by the figure's own key. The figure draws "Standard Deviation × N^(1/2)"; it is turned to the deviation by that label.
"""
import hashlib
import math
import os
import re
import sys
import zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit

VERDICTS = []
READ = 0.01                                    # the plan's allowance for the reading, on each end of a band


def say(*a):
    print(*a)


def verdict(name, ok, note=""):
    VERDICTS.append((name, ok))
    say("  %-4s %s%s" % (name, "held" if ok is True else "KILLED" if ok is False else ok,
                         ("  (" + note + ")") if note else ""))


# ------------------------------------------------------------------------------------------------ the figure's file
def page(path):
    """The page's drawing: its paths with their paint, and its words with their places."""
    b = open(path, 'rb').read()
    best = None
    for m in re.finditer(rb'stream\r?\n', b):
        st = m.end()
        en = b.find(b'endstream', st)
        try:
            d = zlib.decompress(b[st:en])
        except Exception:
            continue
        if b' Tj' in d and b' l ' in d and (best is None or len(d) > len(best)):
            best = d
    text = best.decode('latin1')
    toks = re.findall(r'\((?:\\.|[^\\)])*\)|\[[^\]]*\]|[^\s\[\]()]+', text)
    paths, words = [], []
    st, cur, sub = [], [], None
    stroke, fill, lw, dash, tm = (0, 0, 0), (0, 0, 0), 1.0, '[]', None
    for t in toks:
        if re.match(r'^[-+]?(\d+\.?\d*|\.\d+)$', t):
            st.append(float(t))
            continue
        if t.startswith('['):
            dash = re.sub(r'\s+', ' ', t)
            continue
        if t.startswith('('):
            words.append((tm, re.sub(r'\\([()])', r'\1', t[1:-1]).replace('\\325', '’')))
            continue
        if t == 'SC' and len(st) >= 3:
            stroke = tuple(st[-3:])
        elif t == 'sc' and len(st) >= 3:
            fill = tuple(st[-3:])
        elif t == 'w' and st:
            lw = st[-1]
        elif t == 'Tm' and len(st) >= 6:
            tm = (st[-2], st[-1], st[-6])
        elif t == 'm' and len(st) >= 2:
            sub = {'pts': [(st[-2], st[-1])], 'curves': 0, 'closed': False}
            cur.append(sub)
        elif t == 'l' and len(st) >= 2 and sub is not None:
            sub['pts'].append((st[-2], st[-1]))
        elif t == 'c' and len(st) >= 6 and sub is not None:
            sub['pts'].append((st[-2], st[-1]))
            sub['curves'] += 1
        elif t == 're' and len(st) >= 4:
            x, y, w, h = st[-4:]
            sub = {'pts': [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 'curves': 0, 'closed': True, 're': True}
            cur.append(sub)
        elif t == 'h' and sub is not None:
            sub['closed'] = True
        elif t in ('S', 'f', 'B'):
            for sp in cur:
                xs = [q[0] for q in sp['pts']]
                ys = [q[1] for q in sp['pts']]
                paths.append({'op': t, 'pts': sp['pts'], 'curves': sp['curves'], 'closed': sp['closed'],
                              're': sp.get('re', False), 'stroke': stroke, 'fill': fill, 'lw': lw, 'dash': dash,
                              'x': (min(xs) + max(xs)) / 2, 'y': (min(ys) + max(ys)) / 2,
                              'w': max(xs) - min(xs), 'h': max(ys) - min(ys)})
            cur, sub = [], None
        st = []
    return paths, words


RED, BLUE, BLACK, WHITE = (1, 0, 0), (0, 0, 1), (0, 0, 0), (1, 1, 1)
SERIES = {'M=1': [1, 3, 7, 15, 31, 63], 'M=6': [6, 18, 42, 90, 186, 378], 'standard': [6, 18, 42, 90, 186, 378]}


def bands(path):
    """bands.txt: for each series and N the nine quantiles, and the slopes' bands."""
    out, slopes, series = {}, {}, None
    for line in open(path):
        s = line.strip()
        if s in SERIES:
            series = s
        elif series and re.match(r'^\d+\s', s):
            v = [float(x) for x in re.findall(r'[-+]?\d+\.\d+', s)]
            out[(series, int(s.split()[0]))] = dict(full=v[0:3], typical=v[3:6], lowest=v[6:9])
        elif series and s.startswith('slope on logs'):
            v = [float(x) for x in re.findall(r'[-+]?\d+\.\d+', s)]
            slopes[(series, 'six' if 'six' in s else 'four')] = dict(full=v[0:3], typical=v[3:6], lowest=v[6:9])
    return out, slopes


def main(folder):
    f = os.path.join(folder, 'fig4-results.pdf')
    say("HND run 1, the measured part: Higgins et al. (2007), Fig. 4")
    say("  %s  sha256 %s" % (os.path.basename(f), hashlib.sha256(open(f, 'rb').read()).hexdigest()))
    paths, words = page(f)
    B, SL = bands(os.path.join(HERE, 'bands.txt'))

    # ---- the axes: tick marks on the frame and the labels beside them
    label = {}
    for tm, w in words:
        if tm and re.match(r'^\d+(\.\d+)?$', w.strip()):
            label[(round(tm[0], 2), round(tm[1], 2))] = float(w)
    segs = [p for p in paths if p['op'] == 'S' and len(p['pts']) == 2 and p['stroke'] == BLACK and p['lw'] == 1.0]
    left = min(p['pts'][0][0] for p in segs if p['w'] > 5 and p['h'] == 0 and p['w'] < 20)
    yt = sorted({p['y'] for p in segs if p['h'] == 0 and 5 < p['w'] < 20 and abs(min(q[0] for q in p['pts']) - left)
                 < 0.01})
    ylab = sorted((y, v) for (x, y), v in label.items() if x < 60)
    ypairs = []
    for ty in yt:
        near = [(abs(ly + 6.36 - ty), v) for ly, v in ylab]
        d, v = min(near)
        if d < 3:
            ypairs.append((ty, v))
    ys = np.array([a for a, _ in ypairs])
    lv = np.log10([b for _, b in ypairs])
    dy, y1 = np.polyfit(lv, ys, 1)                                 # page units a decade; the place of 1.0
    say("  the upright axis: %d labelled ticks (%s); %.2f units a decade, 1.0 at %.2f; worst tick off the line by "
        "%.2f units (%.2f%% of a value)" % (len(ypairs), ", ".join("%g" % b for _, b in ypairs), dy, y1,
                                            np.abs(ys - (y1 + dy * lv)).max(),
                                            100 * (10 ** (np.abs(ys - (y1 + dy * lv)).max() / dy) - 1)))
    top = max(p['pts'][0][1] for p in segs if p['w'] == 0)
    xt = sorted((p['x'], p['h']) for p in segs if p['w'] == 0 and p['h'] < 20 and abs(max(q[1] for q in p['pts'])
                                                                                    - top) < 0.01)
    longs = [x for x, h in xt if h > 10]
    xlab = sorted(v for (x, y), v in label.items() if y < 60 and x > 100)
    assert len(longs) == 2 and xlab == [10.0, 100.0], (longs, xlab)
    dx = (longs[1] - longs[0]) / math.log10(xlab[1] / xlab[0])
    x10 = longs[0]
    minor = [x for x, h in xt if h <= 10]
    offs = []
    for x in minor:
        n = 10 ** (1 + (x - x10) / dx)
        k = 10 ** math.floor(math.log10(n))
        offs.append(abs(n / (round(n / k) * k) - 1))
    say("  the level axis: 10 at %.2f and 100 at %.2f, %.2f units a decade; %d small ticks, each on a whole "
        "multiple within %.2f%%" % (longs[0], longs[1], dx, len(minor), 100 * max(offs)))

    def N_of(x):
        return 10 ** (1 + (x - x10) / dx)

    def val(y):
        return 10 ** ((y - y1) / dy)

    # ---- the key's box, and the marks outside it
    box = [p for p in paths if p['op'] == 'f' and p['fill'] == WHITE][0]

    def inbox(p):
        return abs(p['x'] - box['x']) < box['w'] / 2 and abs(p['y'] - box['y']) < box['h'] / 2

    marks = {'M=6': [p for p in paths if p['op'] == 'f' and p['re'] and p['fill'] == RED and not inbox(p)],
             'M=1': [p for p in paths if p['op'] == 'B' and p['closed'] and len(p['pts']) == 3 and p['fill'] == BLUE
                     and not inbox(p)],
             'standard': [p for p in paths if p['op'] == 'f' and p['curves'] == 4 and p['fill'] == BLACK
                          and not inbox(p)]}
    colour = {'M=6': RED, 'M=1': BLUE, 'standard': BLACK}
    key = {'M=6': 'squares, red', 'M=1': 'triangles, blue', 'standard': 'discs, black'}
    say("  the key's words: " + "; ".join(w.strip() for tm, w in words if 'data' in w or 'calc' in w))

    pts, failed = {}, False
    for s in ('M=1', 'M=6', 'standard'):
        say("\n%s (%s): %d points drawn of %d" % (s, key[s], len(marks[s]), len(SERIES[s])))
        say("   N     read N    drawn ×√N   deviation   the authors' bar      band                 sharper end   "
            "full: 1%–99%        typical: 1%–99%")
        for p in sorted(marks[s], key=lambda p: p['x']):
            n = N_of(p['x'])
            N = min(SERIES[s], key=lambda k: abs(math.log(n / k)))
            if abs(math.log(n / N)) > 0.02:
                failed = True
            bar = [q for q in paths if q['op'] == 'S' and q['w'] == 0 and q['stroke'] == colour[s]
                   and abs(q['x'] - p['x']) < 0.2 and q['h'] > 1 and not inbox(q)
                   and q['y'] - q['h'] / 2 <= p['y'] <= q['y'] + q['h'] / 2]
            b = B[(s, N)]
            dev = val(p['y']) / math.sqrt(N)
            lo, hi, hi2 = b['full'][0], b['lowest'][2], b['typical'][2]
            blo, bhi = ((val(bar[0]['y'] - bar[0]['h'] / 2) / math.sqrt(N), val(bar[0]['y'] + bar[0]['h'] / 2)
                         / math.sqrt(N)) if bar else (float('nan'), float('nan')))
            pts[(s, N)] = dict(dev=dev, inside=lo * (1 - READ) <= dev <= hi * (1 + READ),
                               sharp=lo * (1 - READ) <= dev <= hi2 * (1 + READ), bar=(blo, bhi))
            say("   %-4d  %7.2f   %7.4f     %.5f     %.5f to %.5f  %.5f to %.5f  %.5f       %.5f to %.5f  %.5f to "
                "%.5f  %s%s" % (N, n, val(p['y']), dev, blo, bhi, lo, hi, hi2, b['full'][0], b['full'][2],
                               b['typical'][0], b['typical'][2], "" if pts[(s, N)]['inside'] else "OUTSIDE ",
                               "" if pts[(s, N)]['sharp'] else "outside the sharper band"))
        missing = [N for N in SERIES[s] if (s, N) not in pts]
        if missing:
            say("   not drawn: N = %s (the level axis begins at %.1f)" % (", ".join(map(str, missing)),
                                                                        N_of(min(x for x, h in xt))))
    if failed:
        say("\nThe points could not be matched to the stated N within 2%: the measured part is not testable.")
        for n in ('M1', 'M2', 'M3', 'M4', 'M5'):
            verdict(n, "not testable")
        return

    # ---- the verdicts
    say("\nVerdicts")
    out = {s: [N for N in SERIES[s] if (s, N) in pts and not pts[(s, N)]['inside']] for s in SERIES}
    shp = {s: [N for N in SERIES[s] if (s, N) in pts and not pts[(s, N)]['sharp']] for s in SERIES}
    for name, s in (('M1', 'M=1'), ('M2', 'M=6'), ('M3', 'standard')):
        n = sum(1 for N in SERIES[s] if (s, N) in pts)
        verdict(name, len(out[s]) < 2, "%d of %d drawn points in their bands%s" % (
            n - len(out[s]), n, "" if n == 6 else "; %d not drawn, not testable" % (6 - n)))
    slope = {}
    for s in SERIES:
        Ns = [N for N in SERIES[s] if (s, N) in pts]
        slope[s] = np.polyfit(np.log(Ns), np.log([pts[(s, N)]['dev'] for N in Ns]), 1)[0]
    ok4 = True
    for s in SERIES:
        n = sum(1 for N in SERIES[s] if (s, N) in pts)
        which = 'six' if n == 6 else 'four'
        b = SL[(s, which)]
        inside = b['full'][0] <= slope[s] <= b['lowest'][2]
        ok4 &= inside
        say("  the slope of ln deviation on ln N, %-8s %d points: %.4f   band %.4f to %.4f (the %s points' band of "
            "bands.txt; medians %.4f full, %.4f typical, %.4f lowest)%s"
            % (s + ',', n, slope[s], b['full'][0], b['lowest'][2], which, b['full'][1], b['typical'][1],
               b['lowest'][1], "" if inside else "  OUTSIDE"))
    diff = slope['standard'] - slope['M=6']
    verdict("M4", bool(ok4 and diff > 0.15), "M = 6 steeper than the standard series by %.3f" % diff)
    verdict("M5", all(len(shp[s]) < 3 for s in SERIES),
            "outside the sharper band: " + "; ".join("%s %d" % (s, len(shp[s])) for s in SERIES))
    stated = 1 / math.sqrt(4333)
    b = B[('M=6', 378)]
    verdict("S1", b['full'][0] <= stated <= b['typical'][2],
            "1/√4333 = %.5f, in %.5f to %.5f; the point drawn at N = 378 is %.5f, which is 1/√%.0f, %.2fπ/N and "
            "%.1f dB under 1/N" % (stated, b['full'][0], b['typical'][2], pts[('M=6', 378)]['dev'],
                                   pts[('M=6', 378)]['dev'] ** -2, pts[('M=6', 378)]['dev'] * 378 / math.pi,
                                   -10 * math.log10(pts[('M=6', 378)]['dev'] ** 2 * 378)))

    # ---- reported only
    say("\nReported only (not in the plan's predictions: the figure also draws the authors' own lines as coordinates)")
    lines = [p for p in paths if p['op'] == 'S' and len(p['pts']) >= 5 and not inbox(p)]
    rng = np.random.default_rng(20261219 + 3000)
    for p in lines:
        kind = ('red' if p['stroke'] == RED else 'blue' if p['stroke'] == BLUE else 'black') + (
            ', dashed' if p['dash'] != '[]' else '')
        say("  a %s line of %d corners:" % (kind, len(p['pts'])))
        row = []
        for (x, y) in p['pts']:
            n = N_of(x)
            N = round(n)
            if abs(n / N - 1) > 0.01 or N not in (6, 7, 15, 18, 31, 42, 63, 90, 186, 378):
                continue
            d = val(y) / math.sqrt(N)
            if p['stroke'] == RED and p['dash'] == '[]':
                K = int(round(math.log2(N / 6 + 1))) - 1
                sim = math.sqrt(kit.holevo(np.concatenate([kit.estimates(20000, 6, K, rng) for _ in range(10)])))
                row.append("N = %d: %.5f (rebuilt, 200,000 estimates: %.5f)" % (N, d, sim))
            elif p['stroke'] == BLUE:
                row.append("N = %d: %.5f (√(2N + 1)/N = %.5f)" % (N, d, math.sqrt(2 * N + 1) / N))
            elif p['stroke'] == RED:
                row.append("N = %d: %.5f (tan(π/(N + 2)) = %.5f)" % (N, d, math.tan(math.pi / (N + 2))))
            elif ('standard', N) in B:
                row.append("N = %d: %.5f (rebuilt, the median of samples of 1,000: %.5f)"
                           % (N, d, B[('standard', N)]['full'][1]))
        for r in row:
            say("    " + r)
    say("  where each drawn point lies among the simulated samples of 1,000 (ratio to the median):")
    for s in SERIES:
        say("    %-9s" % s + "; ".join("N = %d: %.3f full, %.3f typical, %.3f lowest" % (
            N, pts[(s, N)]['dev'] / B[(s, N)]['full'][1], pts[(s, N)]['dev'] / B[(s, N)]['typical'][1],
            pts[(s, N)]['dev'] / B[(s, N)]['lowest'][1]) for N in SERIES[s] if (s, N) in pts))
    say("  the authors' bars (95%) against the simulated samples' 1% to 99% at the typical contrasts, as widths in "
        "ln:")
    for s in SERIES:
        say("    %-9s" % s + "; ".join("N = %d: %.3f against %.3f" % (
            N, math.log(pts[(s, N)]['bar'][1] / pts[(s, N)]['bar'][0]),
            math.log(B[(s, N)]['typical'][2] / B[(s, N)]['typical'][0])) for N in SERIES[s] if (s, N) in pts))
    say("  the deviation times N/π, drawn: " + "; ".join("%s " % s + ", ".join(
        "%.2f" % (pts[(s, N)]['dev'] * N / math.pi) for N in SERIES[s] if (s, N) in pts) for s in SERIES))
    say("\nVerdicts: " + ", ".join("%s %s" % (n, "held" if ok is True else "KILLED" if ok is False else ok)
                                    for n, ok in VERDICTS))


if __name__ == '__main__':
    main(sys.argv[1])
