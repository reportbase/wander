#!/usr/bin/env python3
"""DCH run 1, the measured part (plans/dch-plan.md, K1 to K3, H1, H2).

The plotted points are recovered from the figure files of two e-prints, which are drawings (PostScript paths), by
reading the paths: no picture is traced.

  Kokorowski, Cronin, Roberts and Pritchard (2001), arXiv quant-ph/0009044: figure2.eps, figure4.eps (Igor),
      figure3.eps (Adobe Illustrator)
  Hornberger, Uttenthaler, Brezger, Hackermueller, Arndt and Zeilinger (2003), arXiv quant-ph/0303093:
      fig2.eps (CorelDRAW, every mark a filled outline), fig3.eps (MATLAB)

The files are not in the repository. Fetch each e-print's source from arXiv, unpack it into a directory of its own and
pass the two directories (the script checks each figure's sha256):

    python3 -I runs/dch/dch_data.py <dir of quant-ph/0009044> <dir of quant-ph/0303093> > runs/dch/run1-data.txt

This file is the script as corrected after its first execution, in two ways, neither changing a verdict: the point at
d = 0 of three of Fig. 2's four series had been counted (its marker's centre is 0.01 of a point off the axis), and the
lines marked "added after the first execution, reported only" were added. The plan's Runs record gives both.

The axes' calibrations below are the positions of the files' own tick marks, read once from the files after the plan
was merged; the script checks that the ticks are where it says. The choices the plan left open, made on seeing how
the figures are drawn and before any prediction was evaluated, are marked CHOICE.
"""
import sys, re, math, hashlib, os, time
import numpy as np

T0 = time.time()
KILLS = []
SHA = {
    'figure2.eps': '0f4e4d971a32bb5ef2158569e533add0e8881ead0e72eae6d8a5da212e284d80',
    'figure3.eps': '485b2c0acad7e68ef40d3b43eb7ff20601bd1ace42a6736e109e1426008656ba',
    'figure4.eps': 'a85b2073c180fbd505206c109711386449cc4c7702c7f5c9ec7f7cf5f7b3161d',
    'fig2.eps': '6b5c170322c909b961f45710ff09e96c2bd9379d67363ac4c7dfb862d541ce76',
    'fig3.eps': '3c53dd95c885809ea8233a7a1205646b4ee523b3e3bb7a98afbe03e9e035f6af',
}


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


# ------------------------------------------------------------------------------------------------ the four readers

NUM = r'(-?\d+\.?\d*)'


def parse_igor(path):
    """Igor's EPS. Objects in file order: ('cap', (x0, y0, x1, y1)), ('arc', (x, y, r), how drawn),
    ('path', points, closed), ('text', string, x, y). y runs down the page."""
    lines = open(path, errors='replace').read().split('\n')
    s = next(i for i, l in enumerate(lines) if 'AnObj save def' in l)
    objs = []
    i = s
    while i < len(lines):
        l = lines[i].strip()
        m = re.match(r'gsave ' + NUM + ' ps ' + NUM + ' ' + NUM + ' ' + NUM + ' ' + NUM + r' \d CapLine grestore', l)
        if m:
            objs.append(('cap', tuple(float(m.group(k)) for k in (2, 3, 4, 5))))
            i += 1
            continue
        m = re.match(r'newpath ' + NUM + ' ' + NUM + ' ' + NUM + r' 0 360 arc', l)
        if m:
            objs.append(('arc', (float(m.group(1)), float(m.group(2)), float(m.group(3))), lines[i + 1].strip()))
            i += 2
            continue
        m = re.match(r'(?:newpath )?' + NUM + ' ' + NUM + r' M$', l)
        if m:
            pts = [(float(m.group(1)), float(m.group(2)))]
            j = i + 1
            closed = False
            while j < len(lines):
                t = lines[j].strip()
                mm = re.match(NUM + ' ' + NUM + r' L$', t)
                if mm:
                    pts.append((float(mm.group(1)), float(mm.group(2))))
                    j += 1
                    continue
                if t == 'closepath':
                    closed = True
                    j += 1
                    continue
                break
            objs.append(('path', pts, closed))
            i = j + 1
            continue
        m = re.match(r'\((.*)\) ' + NUM + ' ' + NUM + ' ' + NUM + r' WS', l)
        if m:
            objs.append(('text', m.group(1), float(m.group(2)), float(m.group(3))))
        i += 1
    return objs


def parse_ai(path):
    """Adobe Illustrator's PostScript. Paths in file order: (points, closing operator, number of curves)."""
    lines = open(path, errors='replace').read().replace('\r', '\n').split('\n')
    s = next(i for i, l in enumerate(lines) if l.startswith('%%EndSetup'))
    objs = []
    cur = None
    for l in lines[s + 1:]:
        t = l.strip().split()
        if not t:
            continue
        op = t[-1]
        try:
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
                objs.append((cur['pts'], op, cur['curves']))
                cur = None
        except ValueError:
            pass
    return objs


def parse_corel(path):
    """CorelDRAW's EPS: every mark a filled outline. A list of bounding boxes (x0, y0, x1, y1), one an object."""
    L = open(path, errors='replace').read().split('\n')
    a = next(i for i, l in enumerate(L) if l.startswith('%%Page: 1'))
    out = []
    for i in range(a, len(L)):
        if L[i].startswith('@rax'):
            try:
                out.append(tuple(float(x) for x in L[i + 1].split()[:4]))
            except ValueError:
                pass
    return out


def parse_matlab(path):
    """MATLAB's EPS: the filled circles ('r r x y FO'), the closed squares ('... x y 5 MP' then 'DP') and the
    two-point strokes ('dx dy x y 2 MP stroke'), in file order."""
    L = open(path, errors='replace').read().split('\n')
    circ = []
    sq = []
    seg = []
    for i, l in enumerate(L):
        t = l.split()
        if len(t) == 5 and t[4] == 'FO':
            circ.append((float(t[2]), float(t[3]), float(t[0])))
        elif len(t) == 12 and t[10] == '5' and t[11] == 'MP' and i + 1 < len(L) and L[i + 1].strip() == 'DP':
            # MP moves to (x, y) and draws the pairs before it, last pair first: a square with (x, y) a corner
            x, y = float(t[8]), float(t[9])
            dx = [float(t[6]), float(t[4]), float(t[2]), float(t[0])]
            dy = [float(t[7]), float(t[5]), float(t[3]), float(t[1])]
            xs = [x]
            ys = [y]
            for a, b in zip(dx, dy):
                xs.append(xs[-1] + a)
                ys.append(ys[-1] + b)
            sq.append(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2))
        elif len(t) == 7 and t[4] == '2' and t[5] == 'MP' and t[6] == 'stroke':
            seg.append((float(t[2]), float(t[3]), float(t[0]), float(t[1])))
    return circ, sq, seg


# ------------------------------------------------------------------------------------------------- the plan's forms

def g(x):
    """The emitted photon's overlap: the dipole pattern's characteristic function (the plan's (d))."""
    x = np.asarray(x, dtype=float)
    small = np.abs(x) < 1e-3
    xs = np.where(small, 1.0, x)
    val = 1.5 * (np.sin(xs) / xs + np.cos(xs) / xs ** 2 - np.sin(xs) / xs ** 3)
    return np.where(small, 1 - x ** 2 / 5 + 3 * x ** 4 / 280, val)


def c_sum(nbar, sig, dl):
    """|sum over n of P(n) (e^(ix) g)^n|, P(n) in proportion to exp(-(n - nbar)^2 / 2 sig^2) on n = 0, 1, 2, ..."""
    x = 2 * math.pi * dl
    z = complex(math.cos(x), math.sin(x)) * float(g(x))
    nmax = int(nbar + 12 * sig + 60)
    n = np.arange(0, nmax + 1)
    w = np.exp(-(n - nbar) ** 2 / (2 * sig * sig))
    w = w / w.sum()
    return abs(np.sum(w * z ** n))


def pn(nbar, sig):
    n = np.arange(0, int(nbar + 12 * sig + 60) + 1)
    w = np.exp(-(n - nbar) ** 2 / (2 * sig * sig))
    return n, w / w.sum()


def pn_mean(nbar, sig):
    n, w = pn(nbar, sig)
    return float(np.sum(n * w))


def pn_zero(nbar, sig):
    return float(pn(nbar, sig)[1][0])


def c_poisson(nbar, dl):
    x = 2 * math.pi * dl
    return math.exp(-nbar * (1 - float(g(x)) * math.cos(x)))


KD = 3.3          # the detector's acceptance, in k0 (the paper's)


def c_k2(nbar, r, dl):
    """K2's curve: ln C = (ln of the sum with sig^2 = r nbar) / (1 + kappa^2/kd^2), kappa^2 = nbar (2/5 + r)."""
    if nbar <= 0:
        return 1.0
    c = c_sum(nbar, math.sqrt(r * nbar), dl)
    return math.exp(math.log(c) / (1 + nbar * (0.4 + r) / KD ** 2))


def bits_of(h):
    """The record's bits about the path after a meeting of overlap |h| (the plan's (a))."""
    v = math.sqrt(max(0.0, 1 - h * h))
    p = (1 + v) / 2
    if p >= 1:
        return 1.0
    return 1 + p * math.log2(p) + (1 - p) * math.log2(1 - p)


def wls(X, y, w):
    """Weighted least squares; the coefficients and their standard errors from the weights (1/variance)."""
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    w = np.asarray(w, float)
    A = X.T @ (X * w[:, None])
    b = X.T @ (w * y)
    cov = np.linalg.inv(A)
    coef = cov @ b
    return coef, np.sqrt(np.diag(cov))


# ============================================================================================ Kokorowski et al.

def kokorowski(d):
    say("=" * 100)
    say("Kokorowski, Cronin, Roberts and Pritchard (2001), arXiv quant-ph/0009044")
    for f in ('figure2.eps', 'figure3.eps', 'figure4.eps'):
        check_file(os.path.join(d, f))

    # ------------------------------------------------------------------------------------------------ K1, Fig. 4
    say("")
    say("K1. Many photons, nothing fitted (Fig. 4)")
    o = parse_igor(os.path.join(d, 'figure4.eps'))
    caps = [c[1] for c in o if c[0] == 'cap']
    texts = {(t[1]): (t[2], t[3]) for t in o if t[0] == 'text'}
    # the axes: contrast 1.0 at y = 18.00 and 0.0 at y = 265.00; d/lambda 0.00 at x = 80.50 and 0.30 at x = 415.00
    assert (62.0, 18.0, 75.5, 18.0) in caps and (62.0, 265.0, 75.5, 265.0) in caps and '1.0' in texts and '0.0' in texts
    assert (80.5, 283.5, 80.5, 270.0) in caps and (415.0, 283.5, 415.0, 270.0) in caps and '0.30' in texts
    Xd = lambda x: (x - 80.5) / (415.0 - 80.5) * 0.30
    Yc = lambda y: (265.0 - y) / (265.0 - 18.0)
    say("  axes from the file's ticks: contrast 1.0 at y = 18.00, 0.0 at y = 265.00; d/lambda 0.00 at x = 80.50, 0.30 at x = 415.00")
    series = {}
    for a in o:
        if a[0] != 'arc':
            continue
        kind = 'open' if 'StrokePath' in a[2] else 'filled'
        x, y, r = a[1]
        bar = [c for c in caps if abs(c[0] - x) < 0.01 and abs(c[2] - x) < 0.01 and min(c[1], c[3]) <= y <= max(c[1], c[3])
               and abs(c[1] - c[3]) < 60]
        half = abs(bar[0][1] - bar[0][3]) / 2 / (265.0 - 18.0) if bar else None
        series.setdefault(kind, []).append((Xd(x), Yc(y), half))
    # the caption: filled circles nbar = 4.8(2), sig_n = 1.8(1); open circles nbar = 8.1(3), sig_n = 3.5(1)
    par = {'open': (8.1, 3.5), 'filled': (4.8, 1.8)}
    ok_all = True
    for kind in ('open', 'filled'):
        nbar, sig = par[kind]
        k2 = nbar * 0.4 + sig * sig
        kp = math.sqrt(k2 / (1 + k2 / KD ** 2))
        pts = series[kind]
        say("")
        say("  %s circles: nbar = %.1f, sigma_n = %.1f; kappa' from the paper's stated numbers = %.4f k0; %d points" % (kind, nbar, sig, kp, len(pts)))
        say("     d/lambda   contrast   bar     exp(-kappa'^2 d^2/2)")
        for dl, c, h in pts:
            say("     %.4f     %.4f     %s   %.4f" % (dl, c, ("%.4f" % h) if h is not None else "  -   ", math.exp(-0.5 * (kp * 2 * math.pi * dl) ** 2)))
        res = {}
        for cmin in (0.10, 0.05, 0.15, 0.20):
            use = [(dl, c, h) for dl, c, h in pts if dl > 1e-6 and cmin <= c < 1 and h]
            dl = np.array([p[0] for p in use])
            c = np.array([p[1] for p in use])
            h = np.array([p[2] for p in use])
            # the power: ln(-ln C) = ln A + m ln(d/lambda), weighted by the bars carried through
            Y = np.log(-np.log(c))
            sY = h / (c * np.abs(np.log(c)))
            coef, se = wls(np.column_stack([np.ones(len(dl)), np.log(dl)]), Y, 1 / sY ** 2)
            # the size: ln C against d^2 through the origin, weighted
            xx = (2 * math.pi * dl) ** 2
            slnc = h / c
            b = np.sum(xx * np.log(c) / slnc ** 2) / np.sum(xx * xx / slnc ** 2)
            sb = 1 / math.sqrt(np.sum(xx * xx / slnc ** 2))
            kfit = math.sqrt(-2 * b)
            res[cmin] = (len(use), coef[1], se[1], kfit, sb / (-2 * b) * kfit)
        # on the contrast itself, every point past d = 0
        use = [(dl, c, h) for dl, c, h in pts if dl > 1e-6 and h]
        dl = np.array([p[0] for p in use])
        c = np.array([p[1] for p in use])
        h = np.array([p[2] for p in use])
        best = None
        for m in np.arange(0.8, 3.6001, 0.005):
            for lnA in np.arange(1.0, 9.0, 0.02):
                chi = np.sum(((c - np.exp(-math.exp(lnA) * dl ** m)) / h) ** 2)
                if best is None or chi < best[0]:
                    best = (chi, m, lnA)
        kk = np.arange(0.5, 4.0, 0.0005)
        chis = [np.sum(((c - np.exp(-0.5 * (k * 2 * math.pi * dl) ** 2)) / h) ** 2) for k in kk]
        kc = kk[int(np.argmin(chis))]
        n, m, sm, kfit, sk = res[0.10]
        say("     judged (CHOICE: the points with contrast at least 0.1, past which the drawing sits on a floor of 0.03 to 0.06;")
        say("             weights from the drawn bars): %d points" % n)
        say("        power m = %.3f +- %.3f   (the plan: 2 within 0.3; first power would be Cauchy kicks)" % (m, sm))
        say("        kappa' = %.4f +- %.4f k0, %+.2f%% from %.4f k0   (the plan: within 10%%)" % (kfit, sk, 100 * (kfit / kp - 1), kp))
        for cmin in (0.05, 0.15, 0.20):
            n2, m2, sm2, k2f, sk2 = res[cmin]
            say("     reported, contrast at least %.2f (%d points): m = %.3f +- %.3f, kappa' = %.4f k0 (%+.2f%%)" % (cmin, n2, m2, sm2, k2f, 100 * (k2f / kp - 1)))
        say("     reported, fitted on the contrast itself, all %d points past d = 0: m = %.3f; kappa' (m held at 2) = %.4f k0 (%+.2f%%)" % (len(use), best[1], kc, 100 * (kc / kp - 1)))
        ok = abs(m - 2) <= 0.3 and abs(kfit / kp - 1) <= 0.10
        ok_all = ok_all and ok
        say("     this series: %s" % ("both hold" if ok else "FAILS (m %s, kappa' %s)" % ("ok" if abs(m - 2) <= 0.3 else "out", "ok" if abs(kfit / kp - 1) <= 0.10 else "out")))
    verdict("K1", ok_all)

    # ------------------------------------------------------------------------------------------------ K2, Fig. 3
    say("")
    say("K2. Each photon the same factor (Fig. 3)")
    o = parse_ai(os.path.join(d, 'figure3.eps'))
    segs = [p for p, op, nc in o if len(p) == 2 and op == 'S']
    hseg = [s for s in segs if abs(s[0][1] - s[1][1]) < 0.01]
    vseg = [s for s in segs if abs(s[0][0] - s[1][0]) < 0.01]
    # the axes: contrast 0.1 at y = 379.32 and 1 at y = 549.96 (a logarithmic axis); nbar 0 at x = 170.52, 14 at x = 456.60
    assert any(abs(s[0][1] - 379.32) < 0.01 and abs(min(s[0][0], s[1][0]) - 152.04) < 0.01 for s in hseg)
    assert any(abs(s[0][1] - 549.96) < 0.01 and abs(min(s[0][0], s[1][0]) - 152.04) < 0.01 for s in hseg)
    assert any(abs(s[0][0] - 170.52) < 0.01 and abs(min(s[0][1], s[1][1]) - 271.56) < 0.01 for s in vseg)
    assert any(abs(s[0][0] - 456.60) < 0.01 and abs(min(s[0][1], s[1][1]) - 271.56) < 0.01 for s in vseg)
    Xn = lambda x: (x - 170.52) / (456.60 - 170.52) * 14
    Yc = lambda y: 10 ** ((y - 549.96) / (549.96 - 379.32))
    say("  axes from the file's ticks: contrast 0.1 at y = 379.32, 1 at y = 549.96 (logarithmic); nbar 0 at x = 170.52, 14 at x = 456.60")
    marks = {'triangle': [], 'diamond': [], 'circle': []}
    for p, op, nc in o:
        xs = [q[0] for q in p]
        ys = [q[1] for q in p]
        if max(xs) - min(xs) > 9 or max(ys) - min(ys) > 9 or min(ys) < 286:
            continue
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        if op == 's' and len(p) == 4 and nc == 0:
            marks['triangle'].append((cx, cy))
        elif op == 's' and len(p) == 5 and nc == 0:
            marks['diamond'].append((cx, cy))
        elif op == 'S' and nc == 4:
            marks['circle'].append((cx, cy))
    sep = {'triangle': 0.06, 'diamond': 0.13, 'circle': 0.16}      # the caption
    data = {}
    for kind in ('triangle', 'diamond', 'circle'):
        pts = []
        for cx, cy in marks[kind]:
            bar = [s for s in vseg if abs(s[0][0] - cx) < 1.0 and min(s[0][1], s[1][1]) - 0.5 <= cy <= max(s[0][1], s[1][1]) + 0.5
                   and abs(s[0][1] - s[1][1]) < 100 and min(s[0][1], s[1][1]) > 286]
            c = Yc(cy)
            if bar:
                b = min(bar, key=lambda s: abs(s[0][0] - cx))
                lo, hi = Yc(min(b[0][1], b[1][1])), Yc(max(b[0][1], b[1][1]))
            else:
                lo = hi = None
            pts.append((Xn(cx), c, lo, hi))
        data[kind] = sorted(pts)
    RS = np.linspace(0.675, 1.51, 41)
    # added after the first execution, reported only: the paper's own theory lines, read from the file
    own = [p for p, op, nc in o if op == 'S' and nc == 0 and len(p) > 50]
    own = {'triangle': own[0], 'diamond': own[1], 'circle': own[2]}

    def own_at(kind, nb):
        xs = np.array([Xn(q[0]) for q in own[kind]])
        ys = np.array([math.log(Yc(q[1])) for q in own[kind]])
        return math.exp(float(np.interp(nb, xs, ys))) if nb <= xs.max() else float('nan')
    ok_env = True
    slopes = {}
    for kind in ('triangle', 'diamond', 'circle'):
        dl = sep[kind]
        pts = [p for p in data[kind] if p[0] > 0.05]      # CHOICE: the point at nbar = 0 is the normalization, not counted
        say("")
        say("  %ss, d/lambda = %.2f: %d points past the one at nbar = 0 (which is the normalization and is not counted)" % (kind, dl, len(pts)))
        say("     nbar     contrast  bar: low   high    envelope: low    high     Poisson   inside")
        inside = 0
        for nb, c, lo, hi in pts:
            env = [c_k2(nb, r, dl) for r in RS]
            e0, e1 = min(env), max(env)
            if lo is None:
                a, b = c - 0.03, c + 0.03
            else:
                a, b = c - 2 * (c - lo), c + 2 * (hi - c)
            ins = (a <= e1) and (b >= e0)
            inside += ins
            say("     %6.3f   %.4f    %s  %s    %.4f   %.4f   %.4f    %s" % (nb, c, ("%.4f" % lo) if lo else "  -   ", ("%.4f" % hi) if hi else "  -   ", e0, e1,
                                                                    c_poisson(nb, dl), "yes" if ins else "NO"))
        frac = inside / len(pts)
        say("     inside the envelope widened by twice the bar: %d of %d = %.3f   (the plan: at least 0.75)" % (inside, len(pts), frac))
        say("     added after the first execution, reported only. The paper's own line in the file at these nbar: " + " ".join("%.4f" % own_at(kind, p[0]) for p in pts))
        xo = np.array([Xn(q[0]) for q in own[kind]])
        yo = np.array([math.log(Yc(q[1])) for q in own[kind]])
        so = float(np.sum(xo * yo) / np.sum(xo * xo))
        say("        that line is ln C = %.4f nbar (largest departure from a straight line %.4f in ln C); the plan's curve, r = 1, at nbar = 2, 6, 10: %.4f %.4f %.4f; this line: %.4f %.4f %.4f" % (
            so, float(np.max(np.abs(yo - so * xo))), c_k2(2, 1, dl), c_k2(6, 1, dl), c_k2(10, 1, dl), math.exp(2 * so), math.exp(6 * so), math.exp(10 * so)))
        nin = sum(1 for nb, c, lo, hi in pts if (c - 2 * (c - lo) if lo else c - 0.03) <= own_at(kind, nb) <= (c + 2 * (hi - c) if lo else c + 0.03))
        say("        points within twice their bar of the paper's own line: %d of %d" % (nin, len(pts)))
        ok_env = ok_env and frac >= 0.75
        nbs = np.array([p[0] for p in pts])
        med = float(np.median(nbs))
        first = [p for p in pts if p[0] <= med + 1e-9]
        x = np.array([p[0] for p in first])
        y = np.log(np.array([p[1] for p in first]))
        s0 = float(np.sum(x * y) / np.sum(x * x))                      # judged: through the origin, unweighted
        sy = np.array([(math.log(p[3]) - math.log(p[2])) / 2 if p[2] else 0.03 / p[1] for p in first])
        s0w = float(np.sum(x * y / sy ** 2) / np.sum(x * x / sy ** 2))
        coef, _ = wls(np.column_stack([np.ones(len(x)), x]), y, np.ones(len(x)))
        allx = nbs
        ally = np.log(np.array([p[1] for p in pts]))
        sall = float(np.sum(allx * ally) / np.sum(allx * allx))
        slopes[kind] = (s0, s0w, coef[1], sall)
        xg = 2 * math.pi * dl
        say("     median nbar %.3f; the %d points up to it: slope of ln C on nbar through the origin = %.4f a photon" % (med, len(first), s0))
        say("        (weighted by the bars %.4f; with an intercept %.4f; every point, through the origin %.4f; Poisson exactly %.4f)" % (
            s0w, coef[1], sall, -(1 - float(g(xg)) * math.cos(xg))))
    r1 = slopes['diamond'][0] / slopes['triangle'][0]
    r2 = slopes['circle'][0] / slopes['triangle'][0]
    say("")
    say("  CHOICE: the slope is the least-squares line through the origin (the contrast is 1 at no photon), unweighted.")
    say("  ratio of first-half slopes, 0.13 over 0.06: %.3f   (the plan: 4.0 to 4.9; the squares 4.69, Poisson 4.18)" % r1)
    say("  ratio of first-half slopes, 0.16 over 0.06: %.3f   (the plan: 5.6 to 7.4; the squares 7.11, Poisson 5.88)" % r2)
    for i, nm in ((1, 'weighted by the bars'), (2, 'with an intercept'), (3, 'every point, through the origin')):
        say("     reported, %s: %.3f and %.3f" % (nm, slopes['diamond'][i] / slopes['triangle'][i], slopes['circle'][i] / slopes['triangle'][i]))
    ok_rat = 4.0 <= r1 <= 4.9 and 5.6 <= r2 <= 7.4
    say("  envelope: %s; ratios: %s" % ("holds" if ok_env else "FAILS", "hold" if ok_rat else "FAIL"))
    verdict("K2", ok_env and ok_rat)

    # ------------------------------------------------------------------------------------------------ K3, Fig. 2
    say("")
    say("K3. A few photons, and the part that met none (Fig. 2)")
    o = parse_igor(os.path.join(d, 'figure2.eps'))
    caps = [c[1] for c in o if c[0] == 'cap']
    assert (53.75, 18.0, 63.13, 18.0) in caps and (53.75, 294.25, 63.13, 294.25) in caps
    assert (68.12, 308.63, 68.12, 299.25) in caps and (467.5, 308.63, 467.5, 299.25) in caps
    Xd = lambda x: (x - 68.12) / (467.5 - 68.12) * 1.4
    Yc = lambda y: (294.25 - y) / (294.25 - 18.0)
    say("  axes from the file's ticks: contrast 1.0 at y = 18.00, 0.0 at y = 294.25; d/lambda 0.0 at x = 68.12, 1.4 at x = 467.50")
    groups = []
    for a in o:
        if a[0] == 'arc':
            k, cx, cy = 'circle', a[1][0], a[1][1]
        elif a[0] == 'path' and a[2] and len(a[1]) in (3, 4):
            xs = [q[0] for q in a[1]]
            ys = [q[1] for q in a[1]]
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            if len(a[1]) == 4:
                k = 'diamond'
            else:
                # y runs down the page: the lone vertex below the other two is a triangle pointing down
                apex = [q for q in a[1] if sum(abs(q[1] - w[1]) < 0.01 for w in a[1]) == 1][0]
                k = 'triangle down' if apex[1] > cy else 'triangle up'
        else:
            continue
        if groups and groups[-1][0] == k:
            groups[-1][1].append((Xd(cx), Yc(cy)))
        else:
            groups.append((k, [(Xd(cx), Yc(cy))]))
    curve1 = [a[1] for a in o if a[0] == 'path' and not a[2] and len(a[1]) == 141][0]
    zero = max(curve1, key=lambda q: q[1])
    say("  the file's single-photon curve touches zero at d/lambda = %.4f (the dipole's first zero is 0.4367): the axis reads true" % Xd(zero[0]))
    cap_n = {'triangle up': 0.9, 'diamond': 1.4, 'circle': 1.8, 'triangle down': 2.6}     # the caption
    say("  marker series in the file: " + ", ".join("%s (%d points)" % (k, len(p)) for k, p in groups))
    say("  the caption's fifth series (nbar = 8.2, +) has no markers in the file: it is not testable from the e-print.")
    say("  no bars are drawn in this figure, so the allowance is 0.05 for every point.")
    ok_fit = True
    floor_mean = None
    dls_seen = None
    for k, pts in sorted(groups, key=lambda t: cap_n[t[0]]):
        nbar = cap_n[k]
        use = [p for p in pts if p[0] > 1e-3]          # CHOICE: the point at d = 0 is the normalization, not counted
        dl = np.array([p[0] for p in use])
        c = np.array([p[1] for p in use])
        dls_seen = dl
        sig_grid = np.arange(0.20, 6.0001, 0.005)
        sse = [float(np.sum((c - np.array([c_sum(nbar, s, x) for x in dl])) ** 2)) for s in sig_grid]
        sig = float(sig_grid[int(np.argmin(sse))])
        fitc = np.array([c_sum(nbar, sig, x) for x in dl])
        within = int(np.sum(np.abs(c - fitc) <= 0.05))
        poi = np.array([c_poisson(nbar, x) for x in dl])
        whole = math.exp(-nbar)
        say("")
        say("  %s, nbar = %.1f (the caption's): %d points past d = 0" % (k, nbar, len(use)))
        say("     fitted sigma_n = %.3f, sigma_n^2/nbar = %.3f   (the plan: 0.4 to 2.5)" % (sig, sig * sig / nbar))
        say("     within 0.05 of the fitted curve: %d of %d = %.3f   (the plan: at least 0.80); rms %.4f" % (within, len(use), within / len(use), math.sqrt(np.mean((c - fitc) ** 2))))
        say("     reported: Poisson, nothing fitted: within 0.05 %d of %d, rms %.4f" % (int(np.sum(np.abs(c - poi) <= 0.05)), len(use), math.sqrt(np.mean((c - poi) ** 2))))
        say("     reported: a whole write for every photon (C = %.4f at every d > 0): within 0.05 %d of %d, rms %.4f" % (whole, int(np.sum(np.abs(c - whole) <= 0.05)), len(use),
                                                                                                         math.sqrt(np.mean((c - whole) ** 2))))
        say("     reported: the same at d/lambda < 0.3 only (%d points): fitted rms %.4f, Poisson rms %.4f, whole write rms %.4f" % (
            int(np.sum(dl < 0.3)), math.sqrt(np.mean((c - fitc)[dl < 0.3] ** 2)), math.sqrt(np.mean((c - poi)[dl < 0.3] ** 2)), math.sqrt(np.mean((c - whole)[dl < 0.3] ** 2))))
        say("     d/lambda:  " + " ".join("%.3f" % x for x in dl))
        say("     contrast:  " + " ".join("%.3f" % x for x in c))
        say("     fitted:    " + " ".join("%.3f" % x for x in fitc))
        best = None
        for nb in np.arange(max(0.2, nbar - 0.8), nbar + 0.8001, 0.02):
            for sg in np.arange(0.20, 4.0001, 0.02):
                e = float(np.sum((c - np.array([c_sum(nb, sg, x) for x in dl])) ** 2))
                if best is None or e < best[0]:
                    best = (e, nb, sg)
        fit2 = np.array([c_sum(best[1], best[2], x) for x in dl])
        say("     added after the first execution, reported only. Both numbers fitted, as the paper did: nbar = %.2f, sigma_n = %.2f, sigma_n^2/nbar = %.3f;" % (
            best[1], best[2], best[2] ** 2 / best[1]))
        say("        within 0.05: %d of %d, rms %.4f; the mean of that form's P(n), which is not its nbar when it is cut at n = 0: %.3f; its share that scattered none: %.4f" % (
            int(np.sum(np.abs(c - fit2) <= 0.05)), len(use), math.sqrt(np.mean((c - fit2) ** 2)), pn_mean(best[1], best[2]), pn_zero(best[1], best[2])))
        say("        the caption's nbar with the fitted sigma_n: mean of P(n) %.3f, share that scattered none %.4f" % (pn_mean(nbar, sig), pn_zero(nbar, sig)))
        fl = c[dl >= 1.0]
        say("     mean of the points at d/lambda >= 1.0: %.4f (%d points); the fitted form's share that scattered none %.4f; Poisson's %.4f" % (
            float(np.mean(fl)), len(fl), c_sum(nbar, sig, 0.4367), math.exp(-nbar)))
        if k == 'triangle up':
            floor_mean = float(np.mean(fl))
        ok = within / len(use) >= 0.80 and 0.4 <= sig * sig / nbar <= 2.5
        ok_fit = ok_fit and ok
        say("     this series: %s" % ("holds" if ok else "FAILS"))
    say("")
    say("  the floor, nbar = 0.9: mean of the points at d/lambda >= 1.0 = %.4f   (the plan: 0.25 to 0.45; Poisson 0.407)" % floor_mean)
    ok_floor = 0.25 <= floor_mean <= 0.45
    say("  fits: %s; floor: %s" % ("hold" if ok_fit else "FAIL", "holds" if ok_floor else "FAILS"))
    verdict("K3", ok_fit and ok_floor)
    say("")
    say("  reported: what one photon's record holds at the figure's separations")
    say("     d/lambda   |g|       bits      slope s = v/h")
    for x in dls_seen:
        gg = abs(float(g(2 * math.pi * x)))
        say("     %.3f      %.4f    %.4f    %s" % (x, gg, bits_of(gg), ("%.3f" % (math.sqrt(1 - gg * gg) / gg)) if gg > 1e-3 else "past 1000"))


# ============================================================================================== Hornberger et al.

KB = 1.380649e-23
HBAR = 1.054571817e-34
AMU = 1.66053906660e-27
MEV_NM6 = 1.602176634e-22 * 1e-54
GASES = [('H2', 2.016, 0.80), ('D2', 4.028, 0.77), ('He', 4.0026, 0.31), ('CH4', 16.043, 3.3), ('Ne', 20.180, 0.71),
         ('Ar', 39.948, 2.3), ('Kr', 83.798, 3.4), ('Xe', 131.293, 5.1), ('N2', 28.014, 2.1)]     # the paper's table of C6
TEMP, LEN, VM = 300.0, 0.22, 117.0


def sigma_eff(mass_u, c6):
    vg = math.sqrt(2 * KB * TEMP / (mass_u * AMU))
    return (c6 * MEV_NM6 / HBAR) ** 0.4 * vg ** 0.6 / VM * (8.4946 + 1.6989 * VM * VM / (vg * vg)), vg


def hornberger(d):
    say("")
    say("=" * 100)
    say("Hornberger, Uttenthaler, Brezger, Hackermueller, Arndt and Zeilinger (2003), arXiv quant-ph/0303093")
    for f in ('fig2.eps', 'fig3.eps'):
        check_file(os.path.join(d, f))

    # ------------------------------------------------------------------------------------------------ H1, Fig. 2
    say("")
    say("H1. Each collision a whole write (Fig. 2, methane)")
    bb = parse_corel(os.path.join(d, 'fig2.eps'))
    wh = lambda b: (b[2] - b[0], b[3] - b[1])
    mid = lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    # the axes, from the file's tick marks (the labels are outlines; the long ticks stand at 1, 2, 5, 10, 20, 50, a
    # logarithmic axis: their spacings are log 2 and log 2.5 of one decade to four figures, and the paper's vacuum
    # visibility, 41 per cent, lies under the top one). CHOICE, made on seeing the drawing.
    yt = sorted(set(round(mid(b)[1], 2) for b in bb if abs(b[0] - 58.2) < 1.0 and wh(b)[1] < 0.8 and 3.3 < wh(b)[0] < 3.7))
    xt = sorted(set(round(mid(b)[0], 2) for b in bb if abs(b[1] - 503.3) < 1.0 and wh(b)[0] < 0.8 and 3.3 < wh(b)[1] < 3.7))
    say("  long ticks on the left axis at y = " + ", ".join("%.2f" % v for v in yt))
    say("  ticks on the bottom axis at x = " + ", ".join("%.2f" % v for v in xt))
    assert len(yt) == 6 and len(xt) == 6
    dec = yt[3] - yt[0]
    say("  spacings in decades (first to fourth tick the decade): " + ", ".join("%.4f" % ((b - a) / dec) for a, b in zip(yt, yt[1:])) +
        "   (log 2 = 0.3010, log 2.5 = 0.3979)")
    Xp = lambda x: (x - xt[0]) / (xt[5] - xt[0]) * 2.5                   # 10^-6 mbar
    Yv = lambda y: 10 ** ((y - yt[0]) / dec)                              # per cent
    say("  so: visibility 1%% at y = %.2f, 10%% at y = %.2f, a decade %.2f; pressure 0 at x = %.2f, 2.5e-6 mbar at x = %.2f" % (yt[0], yt[3], dec, xt[0], xt[5]))
    dia = [b for b in bb if 6.8 < wh(b)[0] < 7.3 and 8.9 < wh(b)[1] < 9.4 and xt[0] < mid(b)[0] < xt[5] and mid(b)[1] < 776]
    pts = []
    for b in sorted(dia):
        cx, cy = mid(b)
        bars = [q for q in bb if abs(wh(q)[0] - 0.5) < 0.1 and abs(mid(q)[0] - cx) < 0.6 and q[1] - 0.5 <= cy <= q[3] + 0.5 and wh(q)[1] > 1.5]
        q = min(bars, key=lambda q: abs(mid(q)[0] - cx))
        pts.append((Xp(cx), Yv(cy), Yv(q[1]), Yv(q[3])))
    say("  %d points (the diamond in the legend left out)" % len(pts))
    say("     p (1e-6 mbar)  V (%)     bar: low    high")
    for p, v, lo, hi in pts:
        say("     %.4f         %7.3f   %7.3f  %7.3f" % (p, v, lo, hi))
    p = np.array([q[0] for q in pts])
    lnv = np.log(np.array([q[1] for q in pts]))
    s = np.array([(math.log(q[3]) - math.log(q[2])) / 2 for q in pts])
    say("  CHOICE: the fit is weighted by the drawn bars (half their length in ln V); the last point's bar is cut at the axis's foot.")
    c1, e1 = wls(np.column_stack([np.ones(len(p)), p]), lnv, 1 / s ** 2)
    c2, e2 = wls(np.column_stack([np.ones(len(p)), p, p * p]), lnv, 1 / s ** 2)
    p0 = -1 / c1[1]
    v0 = math.exp(c1[0]) / 100
    chi1 = float(np.sum(((lnv - c1[0] - c1[1] * p) / s) ** 2))
    pmax = float(p.max())
    ratio = abs(c2[2] * pmax * pmax) / abs(c2[1] * pmax)
    u1, _ = wls(np.column_stack([np.ones(len(p)), p]), lnv, np.ones(len(p)))
    u2, _ = wls(np.column_stack([np.ones(len(p)), p, p * p]), lnv, np.ones(len(p)))
    sg, vg = sigma_eff(16.043, 3.3)
    p0f = KB * TEMP / (2 * LEN * sg) / 100 * 1e6
    say("  line: ln V = %.4f - p/%.4f; p0 = %.4f +- %.4f e-6 mbar; V at zero pressure = %.4f; chi^2 %.1f on %d" % (c1[0], p0, p0, e1[1] / c1[1] ** 2, v0, chi1, len(p) - 2))
    say("  with a term in p^2: its size at the largest pressure (%.3f) is %.3f of the line's   (the plan: under 0.15); the term %.4f +- %.4f" % (pmax, ratio, c2[2], e2[2]))
    say("  the formula for methane: gas speed %.1f m/s, sigma_eff = %.4e m^2, p0 = %.4f e-6 mbar; the fitted is %+.2f%% from it   (the plan: within 25%%)" % (
        vg, sg, p0f, 100 * (p0 / p0f - 1)))
    say("  V at zero pressure %.4f   (the plan: at most 0.45; the paper's vacuum visibility 0.41)" % v0)
    say("  reported, unweighted: p0 = %.4f e-6 mbar (%+.2f%%), V0 = %.4f, p^2 term %.3f of the line's" % (
        -1 / u1[1], 100 * (-1 / u1[1] / p0f - 1), math.exp(u1[0]) / 100, abs(u2[2] * pmax) / abs(u2[1])))
    say("  reported: the whole fall, %.2f collisions' worth (ln of %.1f%% over %.1f%%) across the pressures plotted" % (pmax / p0, 100 * v0, 100 * v0 * math.exp(-pmax / p0)))
    ok = ratio < 0.15 and abs(p0 / p0f - 1) <= 0.25 and v0 <= 0.45
    verdict("H1", ok)

    # ------------------------------------------------------------------------------------------------ H2, Fig. 3
    say("")
    say("H2. Other gases (Fig. 3)")
    circ, sq, seg = parse_matlab(os.path.join(d, 'fig3.eps'))
    L = open(os.path.join(d, 'fig3.eps'), errors='replace').read()
    # the axes: the frame from x = 709 to 4934 and y = 3819 to 322; labels 40 to 110 (nm^2) and 0 to 2 (1e-6 mbar)
    assert ' 709 3819 mt 4934 3819 L' in L and ' 709 3819 mt  709  322 L' in L and '(40) s' in L and '(110) s' in L and '(1.8) s' in L
    Xs = lambda x: 40 + (x - 709) / (4934 - 709) * 70
    Yp = lambda y: (3819 - y) / (3819 - 322) * 2
    say("  axes from the file: sigma_eff 40 nm^2 at x = 709, 110 at x = 4934; p0 0 at y = 3819, 2e-6 mbar at y = 322")
    ex = [c for c in circ if c[2] == 42 and c[1] > 900]          # the legend's circle is above the frame's data
    assert len(ex) == 10 and len(sq) >= 9
    th = sq[:9]
    names = [n for n, _, _ in GASES] + ['Air']
    say("  the experiment's circles, in the file's order (which is the labels' order): " + ", ".join(names))
    say("  the molecular speed: the figure and its caption give none, so the text's 117 m/s is used; T = 300 K, L = 0.22 m.")
    say("     gas   C6     gas speed  formula: sigma_eff  p0      figure: sigma_eff  theory p0  measured p0  bar     measured/formula")
    okc = 0
    rows = 0
    for i, (name, mass, c6) in enumerate(GASES):
        sg, vg = sigma_eff(mass, c6)
        p0f = KB * TEMP / (2 * LEN * sg) / 100 * 1e6
        cx, cy, _ = ex[i]
        bar = [s for s in seg if s[0] == cx and s[2] == 0 and s[1] <= cy <= s[1] + s[3]]
        half = Yp(bar[0][1]) - Yp(bar[0][1] + bar[0][3]) if bar else float('nan')
        tx, ty = th[i]
        meas = Yp(cy)
        r = meas / p0f
        rows += 1
        okc += abs(r - 1) <= 0.30
        say("     %-4s  %.2f   %7.1f    %8.2f nm^2      %.4f   %8.2f nm^2       %.4f     %.4f       %.3f   %.3f %s" % (
            name, c6, vg, sg * 1e18, p0f, Xs(cx), Yp(ty), meas, half / 2, r, "" if abs(r - 1) <= 0.30 else " OUT"))
    cx, cy, _ = ex[9]
    say("     Air   (no C6 in the paper's table: not counted)                %8.2f nm^2                  %.4f" % (Xs(cx), Yp(cy)))
    say("  within 30%% of the formula: %d of %d = %.3f   (the plan: at least 0.75)" % (okc, rows, okc / rows))
    rr = []
    for i, (name, mass, c6) in enumerate(GASES):
        rr.append(Yp(ex[i][1]) / Yp(th[i][1]))
    say("  reported: measured over the paper's own plotted theory (which also weights by which molecules reach the detector): " + ", ".join("%.3f" % x for x in rr))
    rs = []
    for i, (name, mass, c6) in enumerate(GASES):
        sg, vg = sigma_eff(mass, c6)
        rs.append(sg * 1e18 / Xs(ex[i][0]))
    say("  reported: the formula's sigma_eff over the figure's: " + ", ".join("%.3f" % x for x in rs))
    verdict("H2", okc / rows >= 0.75)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    say("DCH run 1, the measured part. " + time.strftime("%Y-%m-%d"))
    kokorowski(sys.argv[1])
    hornberger(sys.argv[2])
    say("")
    say("=" * 100)
    say("kills: " + (", ".join(KILLS) if KILLS else "none"))
    say("time %.1f s" % (time.time() - T0))
