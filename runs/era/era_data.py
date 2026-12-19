#!/usr/bin/env python3
"""ERA run 1, the measured part: the points of Schwindt, Kwiat and Englert (1999) Figs. 2 to 4 and of Ma et al.
(2013) Fig. 4, taken from the e-prints' figure files, against the plan's predictions (plans/era-plan.md, M1 to M4,
S1 to S3). The figure files are drawings, so the points are coordinates and nothing is read from a picture.

  python3 -I runs/era/era_data.py <dir of quant-ph/9908072's files> <dir of 1206.6578's files>

The files are not in the repo. They are the e-prints' sources from arxiv.org/e-print/<id>, untarred; their sha256
are below and are checked. A writer's angle is turned to a slope once, on the way in (tan); nothing else here calls
a trigonometric function."""
import sys, os, re, math, hashlib, zlib

SHA = {
    'FIG2.PS': 'dd42fde3d6ad9d9ede9299ce15a1c67912f2fbe70428f26a43978891bfc95ab6',
    'FIG3.PS': '8e4e4c84fa6eef97a6093293108021e4bee297abd26b4bc4ffba675c0a3033b5',
    'FIG4.PS': '2b2a8d5bb73d4a9f3a8508d84529b22b9a671a5b3b610916595e409957fc9506',
    'Figure4.pdf': 'a98ebe276c5f9bd5846414cca631e5f9de3c7803b4557448bf7c2ff70cceaf5c',
}
V0 = 0.98          # the empty interferometer's visibility, as Schwindt et al. state it
KILLS, UNTESTABLE = [], []


def say(*a):
    print(*a)
    sys.stdout.flush()


def verdict(name, ok, note=""):
    say("  => %s: %s%s" % (name, "held" if ok else "KILLED", ("  (" + note + ")") if note else ""))
    if not ok:
        KILLS.append(name)
    return ok


def check_file(path):
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    name = os.path.basename(path)
    say("  %-12s sha256 %s  %s" % (name, h, "as recorded" if h == SHA[name] else "DIFFERS from the recorded file"))
    if h != SHA[name]:
        raise SystemExit("the figure file is not the one the run was made on: " + path)


# ------------------------------------------------------------------------------------- Illustrator's PostScript

def parse_ai(path):
    """Paths in file order: dict(pts, op, curves, g) with g the fill gray in force; and the text with its place."""
    lines = open(path, errors='replace').read().replace('\r', '\n').split('\n')
    s = next(i for i, l in enumerate(lines) if l.startswith('%%EndSetup'))
    paths, texts, cur, tp, g = [], [], None, None, None
    for l in lines[s + 1:]:
        t = l.strip().split()
        if not t:
            continue
        op = t[-1]
        try:
            if op == 'g' and len(t) == 2:
                g = float(t[0])
            if op == 'm' and len(t) == 3:
                cur = {'pts': [(float(t[0]), float(t[1]))], 'curves': 0}
            elif op in ('l', 'L') and len(t) == 3 and cur is not None:
                cur['pts'].append((float(t[0]), float(t[1])))
            elif op in ('c', 'C') and len(t) == 7 and cur is not None:
                cur['pts'].append((float(t[4]), float(t[5])))
                cur['curves'] += 1
            elif op in ('v', 'V', 'y', 'Y') and len(t) == 5 and cur is not None:
                cur['pts'].append((float(t[2]), float(t[3])))
                cur['curves'] += 1
            elif op in ('S', 's', 'f', 'F', 'b', 'B', 'n', 'N') and len(t) == 1 and cur is not None:
                xs = [p[0] for p in cur['pts']]
                ys = [p[1] for p in cur['pts']]
                paths.append({'n': len(cur['pts']), 'op': op, 'curves': cur['curves'], 'g': g,
                              'x': (min(xs) + max(xs)) / 2, 'y': (min(ys) + max(ys)) / 2,
                              'w': max(xs) - min(xs), 'h': max(ys) - min(ys), 'i': len(paths)})
                cur = None
            elif op == 'Tp' and len(t) >= 7:
                tp = (float(t[4]), float(t[5]))
            elif op in ('Tx', 'Tj'):
                m = re.match(r'\((.*)\)\s*T[xj]', l.strip())
                if m and tp:
                    texts.append((m.group(1), tp[0], tp[1]))
        except ValueError:
            pass
    return paths, texts


def near(a, b, tol):
    return abs(a - b) <= tol


class Panel:
    """One plot of a figure: its frame, its ticks, and the markers and error bars inside it."""

    def __init__(self, paths, texts, frame, xvals, yvals, legend=()):
        self.x0, self.x1, self.y0, self.y1 = frame
        inside = [p for p in paths if self.x0 - 6 <= p['x'] <= self.x1 + 6 and self.y0 - 6 <= p['y'] <= self.y1 + 12]
        ticks_y = sorted(p['y'] for p in inside if p['op'] == 'S' and p['n'] == 2 and near(p['w'], 7.68, 0.02)
                         and p['h'] < 0.01 and near(p['x'], self.x0, 0.3))
        ticks_x = sorted(p['x'] for p in inside if p['op'] == 'S' and p['n'] == 2 and near(p['h'], 7.68, 0.02)
                         and p['w'] < 0.01 and near(p['y'], self.y0, 0.3))
        if len(ticks_x) != len(xvals) or len(ticks_y) != len(yvals):
            raise SystemExit("ticks found %d, %d; labels %d, %d" % (len(ticks_x), len(ticks_y), len(xvals), len(yvals)))
        self.tx, self.ty, self.xv, self.yv = ticks_x, ticks_y, xvals, yvals
        # the ticks are even: the worst departure from a straight scale is part of the reading's precision
        self.fx = self._fit(ticks_x, xvals)
        self.fy = self._fit(ticks_y, yvals)
        leg = [(tx, ty) for (s, tx, ty) in texts if s in legend]

        def in_legend(p):
            return any(tx - 30 < p['x'] < tx and abs(p['y'] - (ty + 3)) < 6 for tx, ty in leg)

        body = [p for p in inside if not in_legend(p)]
        self.circles = [p for p in body if p['op'] == 's' and p['n'] == 6 and p['curves'] == 4 and p['w'] < 7]
        self.diamonds = [p for p in body if p['op'] == 'F' and p['n'] == 5 and p['curves'] == 0 and near(p['w'], 6.24, .1)]
        self.triangles = [p for p in body if p['op'] == 'F' and p['n'] == 4 and p['curves'] == 0 and near(p['w'], 6.24, .1)]
        self.caps = [p for p in body if p['op'] == 'S' and p['n'] == 2 and near(p['w'], 7.20, 0.02) and p['h'] < 0.01]

    @staticmethod
    def _fit(t, v):
        a = (v[-1] - v[0]) / (t[-1] - t[0])
        worst = max(abs(v[0] + a * (ti - t[0]) - vi) for ti, vi in zip(t, v))
        return (t[0], v[0], a, worst)

    def X(self, x):
        return self.fx[1] + self.fx[2] * (x - self.fx[0])

    def Y(self, y):
        return self.fy[1] + self.fy[2] * (y - self.fy[0])

    def bars(self):
        """The error bars, as (x, middle, half-length) in the plot's units: the caps come in the file as a run of
        upper caps for a series, then a run of lower caps for it."""
        runs, run = [], []
        for c in self.caps:
            if run and (c['i'] - run[-1]['i'] > 3 or c['x'] <= run[-1]['x']):
                runs.append(run)
                run = []
            run.append(c)
        if run:
            runs.append(run)
        out = []
        k = 0
        while k + 1 < len(runs):
            a, b = runs[k], runs[k + 1]
            if len(a) == len(b) and all(near(p['x'], q['x'], 0.3) for p, q in zip(a, b)):
                out.append([(self.X(p['x']), self.Y((p['y'] + q['y']) / 2), abs(self.fy[2]) * abs(p['y'] - q['y']) / 2)
                            for p, q in zip(a, b)])
                k += 2
            else:
                k += 1
        return out

    def series(self, marks):
        return sorted((self.X(p['x']), self.Y(p['y'])) for p in marks)


def frames(paths, wmin=200, hmin=60):
    """The plots' frames: closed rectangles stroked, large."""
    fr = []
    for p in paths:
        if p['op'] == 's' and p['n'] == 5 and p['curves'] == 0 and p['w'] > wmin and p['h'] > hmin:
            fr.append((p['x'] - p['w'] / 2, p['x'] + p['w'] / 2, p['y'] - p['h'] / 2, p['y'] + p['h'] / 2))
    return sorted(set(fr), key=lambda f: -f[2])



# ------------------------------------------------------------------------------------------- a PDF's drawing

def pdf_paths(path):
    """The page's subpaths in page units, with the paint operator and the line width in force."""
    b = open(path, 'rb').read()
    best = None
    for m in re.finditer(rb'stream\r?\n', b):
        st = m.end()
        en = b.find(b'endstream', st)
        try:
            d = zlib.decompress(b[st:en])
        except Exception:
            continue
        if b' cm' in d[:400] and (best is None or len(d) > len(best)):
            best = d
    toks = best.decode('latin1').split()

    def mul(a, c):
        return (a[0] * c[0] + a[1] * c[2], a[0] * c[1] + a[1] * c[3], a[2] * c[0] + a[3] * c[2],
                a[2] * c[1] + a[3] * c[3], a[4] * c[0] + a[5] * c[2] + c[4], a[4] * c[1] + a[5] * c[3] + c[5])

    ctm, stack, cur, sub, out, st, lw = (1, 0, 0, 1, 0, 0), [], [], None, [], [], 1.0

    def P(x, y):
        return (ctm[0] * x + ctm[2] * y + ctm[4], ctm[1] * x + ctm[3] * y + ctm[5])

    for t in toks:
        try:
            st.append(float(t))
            continue
        except ValueError:
            pass
        if t == 'q':
            stack.append((ctm, lw))
        elif t == 'Q':
            ctm, lw = stack.pop()
        elif t == 'cm' and len(st) >= 6:
            ctm = mul(tuple(st[-6:]), ctm)
        elif t == 'w' and st:
            lw = st[-1]
        elif t == 'm' and len(st) >= 2:
            sub = [P(st[-2], st[-1])]
            cur.append(sub)
        elif t == 'l' and len(st) >= 2 and sub is not None:
            sub.append(P(st[-2], st[-1]))
        elif t in ('c', 'v', 'y') and len(st) >= 4 and sub is not None:
            sub.append(P(st[-2], st[-1]))
            sub.append('c')
        elif t == 're' and len(st) >= 4:
            x, y, w, h = st[-4:]
            sub = [P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)]
            cur.append(sub)
        elif t in ('f', 'F', 'f*', 'S', 's', 'B', 'b', 'B*', 'b*', 'n'):
            for sp in cur:
                pts = [q for q in sp if q != 'c']
                xs = [q[0] for q in pts]
                ys = [q[1] for q in pts]
                out.append({'op': t, 'n': len(pts), 'curves': sum(1 for q in sp if q == 'c'), 'lw': lw,
                            'x': (min(xs) + max(xs)) / 2, 'y': (min(ys) + max(ys)) / 2,
                            'w': max(xs) - min(xs), 'h': max(ys) - min(ys)})
            cur, sub = [], None
        st = []
    return out


# -------------------------------------------------------------------------------------------- the model, in slopes

def slope(deg):
    """A writer's angle, turned to a slope once."""
    return math.tan(math.radians(deg))


def pair_of(t):
    """A slope's own pair: (1 - t^2)/(1 + t^2) and 2t/(1 + t^2)."""
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def box(x, y):
    return (x + y) / (1 + x * y)


def half_contrast(theta, s, alpha):
    """The size of one half's contrast: the plate at theta (writer's), the third party of purity s, the analyser
    at alpha on the figure's axis. The midline (the plate's axis) stands at 90 + theta on that axis."""
    h, _ = pair_of(slope(theta))
    c, _ = pair_of(slope(alpha - 90.0 - theta))
    return abs(box(s * h, c))


def dist(meas, f, x, allow=1.0, step=0.01):
    """The least distance over settings within `allow` of the stated one."""
    n = int(round(allow / step))
    return min(abs(meas - f(x + k * step)) for k in range(-n, n + 1))


def rms(v):
    return math.sqrt(sum(a * a for a in v) / len(v))


def judge(name, pts, f, rms_max, worst_max, prec, allow=1.0):
    d = [dist(y, f, x, allow) for x, y in pts]
    d0 = [abs(y - f(x)) for x, y in pts]
    say("  %s: %d points; distance rms %.4f, worst %.4f (at the stated settings: rms %.4f, worst %.4f); "
        "bands %.3f and %.3f, plus the reading's %.4f" % (name, len(pts), rms(d), max(d), rms(d0), max(d0),
                                                         rms_max, worst_max, prec))
    return rms(d) <= rms_max + prec and max(d) <= worst_max + prec


def schwindt(d):
    say("\nSchwindt, Kwiat and Englert (1999), quant-ph/9908072: Figs. 2 to 4, Illustrator drawings")
    for n in ('FIG2.PS', 'FIG3.PS', 'FIG4.PS'):
        check_file(os.path.join(d, n))
    ang7 = [0, 7.5, 15, 22.5, 30, 37.5, 45]
    y6 = [0, .2, .4, .6, .8, 1]
    a13 = [-90 + 15 * i for i in range(13)]

    # ---- Fig. 2
    paths, texts = parse_ai(os.path.join(d, 'FIG2.PS'))
    P = Panel(paths, texts, frames(paths)[0], ang7, y6)
    bars = P.bars()
    Kopt, Khv, C2 = P.series(P.diamonds), P.series(P.triangles), P.series(P.circles)

    def has_marker(run, marks):
        return all(any(abs(x - mx) < 0.05 and abs(y - my) < 0.01 for mx, my in marks) for x, y, e in run)

    Vrun = [r for r in bars if not (has_marker(r, Kopt) or has_marker(r, Khv) or has_marker(r, C2))]
    assert len(Vrun) == 1, "the visibility's error bars were not singled out"
    Vp = [(x, y) for x, y, e in Vrun[0]]
    # the reading's precision: the ticks' departure from an even scale, and a marker's middle against its error
    # bar's middle
    off = []
    for marks in (Kopt, Khv, C2):
        for r in bars:
            if has_marker(r, marks):
                off += [abs(y - my) for (x, y, e), (mx, my) in zip(r, marks)]
    prec = P.fy[3] + max(off)
    say("\nFig. 2: a pure third party; the plate at 0 to 45 (writer's), tφ its slope. Reading's precision %.4f "
        "(ticks %.4f, markers against their bars %.4f)." % (prec, P.fy[3], max(off)))
    say("  plate    V read   V0·h     K corner  D        K at τ=tφ  D²       V²+K² read")
    for (x, v), (_, ko), (_, kh), (_, c2) in zip(Vp, Kopt, Khv, C2):
        h, D = pair_of(slope(x))
        say("  %5.2f    %.3f    %.3f    %.3f     %.3f    %.3f      %.3f    %.3f"
            % (abs(x), v, V0 * h, ko, abs(D), kh, D * D, c2))
    oka = judge("M1a, the pair unsorted, V0·h", Vp, lambda x: V0 * pair_of(slope(x))[0], 0.03, 0.08, prec)
    okb = judge("M1b, K at the corner pivot, D", Kopt, lambda x: pair_of(slope(x))[1], 0.03, 0.08, prec)
    okc = judge("M1c, K at the pivot τ = tφ, D²", Khv, lambda x: pair_of(slope(x))[1] ** 2, 0.03, 0.08, prec)
    dd = [kh - ko * ko for (_, ko), (_, kh) in zip(Kopt, Khv)]
    say("  M1d, no setting used: K(τ = tφ) − K(corner)²: " + " ".join("%+.3f" % v for v in dd)
        + "; rms %.4f, worst %.4f; bands 0.030 and 0.080, plus the reading's %.4f" % (rms(dd), max(abs(v) for v in dd), prec))
    okd = rms(dd) <= 0.03 + prec and max(abs(v) for v in dd) <= 0.08 + prec
    Kbars = [r for r in bars if has_marker(r, Khv)][0]
    say("       the points' own bars at τ = tφ: " + " ".join("±%.3f" % e for x, y, e in Kbars))
    verdict("M1a", oka)
    verdict("M1b", okb)
    verdict("M1c", okc)
    verdict("M1d", okd)
    # S1: the mean of V² + K² over the pure points
    mean_c2 = sum(c for _, c in C2) / len(C2)
    model = 1 - (1 - V0 * V0) * sum(pair_of(slope(x))[0] ** 2 for x, _ in C2) / len(C2)
    say("  S1 (not blind): the paper's mean V² + K² 0.976 ± 0.017; the circles read here average %.4f; the model at "
        "the same seven plate angles %.4f" % (mean_c2, model))
    verdict("S1", abs(model - 0.976) <= 0.017, "apart by %.4f" % abs(model - 0.976))
    say("  S2 (not blind): K > 0.998 leaves V up to %.4f on the arc; the paper's 0.044; the point read at 45, %.3f"
        % (math.sqrt(1 - 0.998 ** 2), Vp[-1][1]))
    verdict("S2", 0.044 <= math.sqrt(1 - 0.998 ** 2))

    # ---- Fig. 3
    paths, texts = parse_ai(os.path.join(d, 'FIG3.PS'))
    fr = frames(paths)
    Pa = Panel(paths, texts, fr[0], ang7, [0, .2, .4, .6], ('Visibility', 'Knowledge', 'V'))
    Ka, Ca = Pa.series(Pa.diamonds), Pa.series(Pa.circles)
    say("\nFig. 3a: a mixed third party (s = 0). The drawing's visibility marks are not shapes this reader finds, "
        "so V is had from the circles (V² + K²) and the diamonds (K).")
    Va = [(x, math.sqrt(max(c - k * k, 0.0))) for (x, k), (_, c) in zip(Ka, Ca)]
    say("  K read: " + " ".join("%.3f" % k for _, k in Ka))
    say("  V² + K² read: " + " ".join("%.4f" % c for _, c in Ca) + "; so V: " + " ".join("%.3f" % v for _, v in Va))
    verdict("M2a", max(k for _, k in Ka) < 0.10 and max(v for _, v in Va) < 0.10,
            "greatest K %.3f, greatest V %.3f" % (max(k for _, k in Ka), max(v for _, v in Va)))
    Pb = Panel(paths, texts, fr[1], ang7, y6)
    bb = Pb.bars()
    Kb = Pb.series(Pb.diamonds)
    Cb = [c for c in Pb.series(Pb.circles) if any(abs(c[0] - x) < 0.05 for x in ang7)]
    stray = [c for c in Pb.series(Pb.circles) if c not in Cb]
    Vb = [r for r in bb if not (has_marker(r, Kb) or has_marker(r, Cb))]
    assert len(Vb) == 1
    Vb = [(x, y) for x, y, e in Vb[0]]
    s = 0.65
    say("\nFig. 3b: purity s = 0.65 (the paper's, ± 0.01). A circle off the grid of plate angles, with no error "
        "bar, is left out: " + " ".join("(%.2f, %.3f)" % c for c in stray))
    say("  plate    V read   V0·s·h   K read   s·D      V²+K² read  s²")
    for (x, v), (_, k), (_, c2) in zip(Vb, Kb, Cb):
        h, D = pair_of(slope(x))
        say("  %5.2f    %.3f    %.3f    %.3f    %.3f    %.3f       %.4f"
            % (abs(x), v, V0 * s * h, k, abs(s * D), c2, s * s))
    okv = judge("M2b, V = V0·s·h", Vb, lambda x: V0 * s * pair_of(slope(x))[0], 0.03, 0.08, Pb.fy[3])
    okk = judge("M2b, K = s·D", Kb, lambda x: s * pair_of(slope(x))[1], 0.03, 0.08, Pb.fy[3])
    verdict("M2b", okv and okk)
    Pc = Panel(paths, texts, fr[2], [0, 1 / 3, 2 / 3, 1], y6, ('Measured', 'Theory', 'Theory,'))
    Cc = Pc.series(Pc.circles)
    say("\nFig. 3c: V² + K² against the fraction pure, s. Each point between V0²s² − 0.05 and s² + 0.05.")
    out = 0
    for x, c in Cc:
        lo, hi = V0 * V0 * x * x - 0.05, x * x + 0.05
        inside = lo - Pc.fy[3] <= c <= hi + Pc.fy[3]
        out += 0 if inside else 1
        say("  s %.3f   read %.3f   s² %.3f   band %.3f to %.3f   %s" % (x, c, x * x, lo, hi, "in" if inside else "OUT"))
    verdict("M2c", out <= 1, "%d of %d outside" % (out, len(Cc)))

    # ---- Fig. 4
    paths, texts = parse_ai(os.path.join(d, 'FIG4.PS'))
    fr = frames(paths)
    Pa = Panel(paths, texts, fr[0], a13, y6)
    Pb = Panel(paths, texts, fr[1], a13, y6)
    Pc = Panel(paths, texts, fr[2], a13, y6)
    ca, ta = Pa.series(Pa.circles), Pa.series(Pa.triangles)
    cb = sorted(set((round(x, 3), round(y, 4)) for x, y in Pb.series(Pb.circles)))
    cc = Pc.series(Pc.circles)
    # panel (a)'s points stand off its own ticks by a common amount: the origin is fixed by the circles, which
    # are at the 15-degree settings (the two at which one way is blocked among them)
    offs = [x - 15 * round(x / 15) for x, _ in ca]
    o = sum(offs) / len(offs)
    say("\nFig. 4: one half's contrast as the pivot is moved. The analyser's axis: 0 blocks one way, ±90 the "
        "other; the midline at 90 + plate (the sense fixed by the second setting of no contrast: +20 with the "
        "plate at 10, −15.7 and +60.7 with the plate at 22.5).")
    say("  panel (a)'s points stand off its ticks by %+.2f to %+.2f, mean %+.3f: its origin is set by the circles "
        "(the 15-degree settings); the distances as drawn are given too." % (min(offs), max(offs), o))
    ca_r = [(x - o, y) for x, y in ca]
    ta_r = [(x - o, y) for x, y in ta]
    res = []
    for name, pts, th, s_, P_ in (("pure, plate 45, V0·|c|", ca_r, 45.0, 1.0, Pa),
                                 ("pure, plate 10, V0·|h ⊞ c|", ta_r, 10.0, 1.0, Pa),
                                 ("mixed (s = 0), plate 45, V0·|c|", cb, 45.0, 0.0, Pb),
                                 ("a third pure, plate 22.5, V0·|V_u ⊞ c|", cc, 22.5, 1 / 3, Pc)):
        f = (lambda th, s_: (lambda a: V0 * half_contrast(th, s_, a)))(th, s_)
        res.append(judge("M3, " + name, pts, f, 0.05, 0.12, P_.fy[3]))
    for name, pts, th in (("as drawn: pure, plate 45", ca, 45.0), ("as drawn: pure, plate 10", ta, 10.0)):
        f = (lambda th: (lambda a: V0 * half_contrast(th, 1.0, a)))(th)
        judge("    (" + name + ")", pts, f, 0.05, 0.12, Pa.fy[3])
    say("  the least contrast read: plate 10 at %s; plate 22.5 at %s; the model's settings of none: 0 and +20; "
        "−15.68 and +60.68" % (" and ".join("%+.2f (%.3f)" % p for p in sorted(ta_r, key=lambda p: p[1])[:2]),
                               " and ".join("%+.2f (%.3f)" % p for p in sorted(cc, key=lambda p: p[1])[:2])))
    verdict("M3", all(res))
    return Kopt, Khv


def ma(d):
    say("\nMa et al. (2013), arXiv 1206.6578: Fig. 4, a PDF drawing")
    check_file(os.path.join(d, 'Figure4.pdf'))
    ps = pdf_paths(os.path.join(d, 'Figure4.pdf'))
    tx = sorted(p['x'] for p in ps if p['op'] == 'S' and p['n'] == 2 and near(p['lw'], 2.08, .05) and near(p['h'], 5.4, .15) and p['w'] < 0.01)
    ty = sorted(p['y'] for p in ps if p['op'] == 'S' and p['n'] == 2 and near(p['lw'], 2.08, .05) and near(p['w'], 5.4, .15) and p['h'] < 0.01)
    assert len(tx) == 6 and len(ty) == 6, (len(tx), len(ty))
    vals = [0, .2, .4, .6, .8, 1]
    ax = (vals[-1] - vals[0]) / (tx[-1] - tx[0])
    ay = (vals[-1] - vals[0]) / (ty[-1] - ty[0])
    prec = max(max(abs(ax * (t - tx[0]) - v) for t, v in zip(tx, vals)), max(abs(ay * (t - ty[0]) - v) for t, v in zip(ty, vals)))
    sq = [p for p in ps if p['op'] == 'S' and p['n'] == 4 and near(p['w'], 3.2, .2) and near(p['h'], 3.2, .2)]
    capv = [p for p in ps if p['op'] == 'S' and p['n'] == 2 and near(p['lw'], 0.89, .05) and near(p['w'], 5.4, .15) and p['h'] < 0.01]
    caph = [p for p in ps if p['op'] == 'S' and p['n'] == 2 and near(p['lw'], 0.89, .05) and near(p['h'], 5.4, .15) and p['w'] < 0.01]
    say("  six ticks an axis, 0 to 1; the ticks' departure from an even scale %.4f; %d squares, %d and %d caps" % (prec, len(sq), len(capv), len(caph)))
    pts = []
    for p in sorted(sq, key=lambda p: p['x']):
        I, V = ax * (p['x'] - tx[0]), ay * (p['y'] - ty[0])
        cv = sorted(c['y'] for c in capv if abs(c['x'] - p['x']) < 0.6)
        ch = sorted(c['x'] for c in caph if abs(c['y'] - p['y']) < 0.6)
        sV = ay * (cv[-1] - cv[0]) / 2 if len(cv) >= 2 else None
        sI = ax * (ch[-1] - ch[0]) / 2 if len(ch) >= 2 else None
        pts.append((I, V, sI, sV))
    say("  I       V       bar on I  bar on V   (I/0.97)² + (V/0.95)²   off the arc, in its bars   I² + V²")
    far = outside = 0
    for I, V, sI, sV in pts:
        x, y = I / 0.97, V / 0.95
        r = math.sqrt(x * x + y * y)
        if sI is None or sV is None:
            sr, note = 0.05, " (a bar not had: 0.05)"
        else:
            sr, note = math.sqrt((x * sI / 0.97) ** 2 + (y * sV / 0.95) ** 2) / r, ""
        n = abs(r - 1) / (sr + prec)
        far += 1 if n > 3 else 0
        rb = math.sqrt(I * I + V * V)
        sb = 0.05 if (sI is None or sV is None) else math.sqrt((I * sI) ** 2 + (V * sV) ** 2) / rb
        outside += 1 if (rb - 1) / (sb + prec) > 3 else 0
        say("  %.3f   %.3f   %s    %s     %.3f                   %.2f%s                 %.3f"
            % (I, V, "%.3f" % sI if sI is not None else "  -  ", "%.3f" % sV if sV is not None else "  -  ", r * r, n, note, rb * rb))
    verdict("M4", far <= 1 and outside == 0, "%d of %d farther than 3 bars from the authors' arc; %d outside the bare arc" % (far, len(pts), outside))
    say("  S3 (not blind): with I = 0.955 the arc leaves V up to %.3f, where the paper reports no fringes; with I = "
        "0.077 and V = 0.951, (I/0.97)² + (V/0.95)² = %.4f, its bar on V giving ± %.3f"
        % (0.95 * math.sqrt(1 - (0.955 / 0.97) ** 2), (0.077 / 0.97) ** 2 + (0.951 / 0.95) ** 2, 2 * (0.951 / 0.95) * 0.018 / 0.95))
    verdict("S3", abs((0.077 / 0.97) ** 2 + (0.951 / 0.95) ** 2 - 1) <= 2 * (0.951 / 0.95) * 0.018 / 0.95)
    assert len(pts) == 10, "ten points were to be found"
    lo = min(pts, key=lambda p: p[1])
    hi = max(pts, key=lambda p: p[1])
    say("  the two ends as drawn: (%.3f, %.3f) and (%.3f, %.3f); as stated: (0.955, no fringes) and (0.077, 0.951)" % (lo[0], lo[1], hi[0], hi[1]))


def reported(Kopt, Khv):
    say("\nReported only (the angles and the logarithm are the writer's).")
    say("  Worked after M1d's verdict, and no verdict: with K = D·w, the w of the pivot the fixed basis stood at is "
        "K(τ = tφ)/K(corner), against D = K(corner) if it stood at τ = tφ; as a writer's angle, how far off:")
    say("    plate   K(corner)   K(τ = tφ)/K(corner)   off by")
    for (x, ko), (_, kh) in zip(Kopt, Khv):
        if x > 5 and kh / ko < 1:
            say("    %5.1f   %.3f       %.3f                 %.1f°"
                % (x, ko, kh / ko, math.degrees(math.asin(min(ko, 1.0)) - math.asin(kh / ko)) / 2))
    say("  The shortfall E² + K² − 1 of one read at the pivots of Fig. 2: nothing at the corner pivot; at τ = tφ, −h²D²:")
    say("    plate " + " ".join("%6.1f" % a for a in (0, 7.5, 15, 22.5, 30, 37.5, 45)))
    say("          " + " ".join("%6.3f" % -(pair_of(slope(a))[0] * pair_of(slope(a))[1]) ** 2
                                for a in (0, 7.5, 15, 22.5, 30, 37.5, 45)))
    for th in (10.0, 22.5):
        h, D = pair_of(slope(th))
        worst = min((-(h * w_) ** 2 if abs(c_) >= h else -(D * c_) ** 2, a)
                    for a in range(-90, 91) for c_, w_ in [pair_of(slope(a - 90.0 - th + 1e-9))])
        say("  over the pivots of Fig. 4 with the plate at %.1f (h = %.4f, the third party pure): the greatest "
            "shortfall %.4f, at %+d on the figure's axis (where |c| = h)" % (th, h, worst[0], worst[1]))
    say("  n = ln h/ln g, the further meetings after which a record met again gives nothing back, for DCH's "
        "overlap for each photon (g = 0.903549, 0.596415, 0.433240 at d/λ = 0.06, 0.13, 0.16):")
    say("    plate    h        n at each g")
    for a in (7.5, 10, 15, 22.5, 30, 37.5):
        h = pair_of(slope(a))[0]
        say("    %5.1f   %.4f   " % (a, h) + "   ".join("%5.2f" % (math.log(h) / math.log(g))
                                                       for g in (0.903549, 0.596415, 0.433240)))


if __name__ == '__main__':
    say("ERA run 1, the measured part (plans/era-plan.md). V0 = %.2f." % V0)
    Kopt, Khv = schwindt(sys.argv[1])
    ma(sys.argv[2])
    reported(Kopt, Khv)
    say("\nKilled: %s" % (", ".join(KILLS) if KILLS else "none"))
