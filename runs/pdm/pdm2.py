"""PDM run 2: a tracked swing, the amplitude and the timing read from one track.

Usage: python3 -I runs/pdm/pdm2.py <config.json>
config: {"file": path, "t": col, then either "angle": col (+ "angle_unit": "deg"|"rad", "angle_zero": value at rest
         or null to take the track's centre)  or  "x": col, "y": col (the pivot found by a circle fit)},
         optional "skiprows", "sep", "t_scale", "t_from", "t_to".
The method is the plan's (run 2, fixed before any recording was chosen): turning points by a parabola through the
three samples nearest each extreme; each half-swing paired with the mean of its two bounding amplitudes; one free
scale; the noise floor from half-swings within 1 degree of each other, else half the RMS of successive differences.
"""
import csv, json, math, sys

def R(th):                                     # 1/AGM(1, cos(th/2))
    a, b = 1.0, math.cos(th / 2)
    for _ in range(60):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 1.0 / a

def Rq(th): return 1 + math.sin(th / 2) ** 2 / 4
def Rc(th): return 1.0
def R3(th):
    k2 = math.sin(th / 2) ** 2
    return 1 + k2 / 4 + 9 * k2 * k2 / 64

def load(cfg):
    sep = cfg.get('sep', ',')
    rows = []
    with open(cfg['file'], newline='') as f:
        rd = csv.reader(f, delimiter=sep)
        for i, r in enumerate(rd):
            if i < cfg.get('skiprows', 1):
                header = r
                continue
            rows.append(r)
    idx = {name: k for k, name in enumerate(header)} if cfg.get('skiprows', 1) else {}
    col = lambda c: idx[c] if isinstance(c, str) else c
    t, a = [], []
    for r in rows:
        try:
            tt = float(r[col(cfg['t'])]) * cfg.get('t_scale', 1.0)
            if 'angle' in cfg:
                v = float(r[col(cfg['angle'])])
                if cfg.get('angle_unit', 'rad') == 'deg':
                    v = math.radians(v)
                a.append(v)
            else:
                a.append((float(r[col(cfg['x'])]), float(r[col(cfg['y'])])))
            t.append(tt)
        except (ValueError, IndexError):
            continue
    if 't_from' in cfg:
        keep = [i for i in range(len(t)) if cfg['t_from'] <= t[i] <= cfg.get('t_to', 1e300)]
        t = [t[i] for i in keep]; a = [a[i] for i in keep]
    return t, a

def circle_fit(pts):                           # Kasa fit: x² + y² + Dx + Ey + F = 0
    n = len(pts)
    sx = sy = sxx = syy = sxy = sz = szx = szy = 0.0
    for x, y in pts:
        z = x * x + y * y
        sx += x; sy += y; sxx += x * x; syy += y * y; sxy += x * y
        sz += z; szx += z * x; szy += z * y
    # normal equations for [D, E, F]
    A = [[sxx, sxy, sx], [sxy, syy, sy], [sx, sy, n]]
    bvec = [-szx, -szy, -sz]
    # solve 3x3
    import copy
    M = copy.deepcopy(A); v = bvec[:]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]; v[i], v[p] = v[p], v[i]
        for r in range(i + 1, 3):
            f = M[r][i] / M[i][i]
            for c in range(i, 3): M[r][c] -= f * M[i][c]
            v[r] -= f * v[i]
    sol = [0.0] * 3
    for i in (2, 1, 0):
        sol[i] = (v[i] - sum(M[i][c] * sol[c] for c in range(i + 1, 3))) / M[i][i]
    D, E, F = sol
    cx, cy = -D / 2, -E / 2
    return cx, cy, math.sqrt(cx * cx + cy * cy - F)

def angles(t, a, cfg):
    if 'angle' in cfg:
        zero = cfg.get('angle_zero')
        if zero is None:
            zero = 0.5 * (max(a) + min(a))
        elif cfg.get('angle_unit', 'rad') == 'deg':
            zero = math.radians(zero)
        return [v - zero for v in a], None
    cx, cy, r = circle_fit(a)
    # the hanging direction: from the pivot toward the track's mean point
    mx = sum(p[0] for p in a) / len(a); my = sum(p[1] for p in a) / len(a)
    down = math.atan2(my - cy, mx - cx)
    th = []
    for x, y in a:
        d = math.atan2(y - cy, x - cx) - down
        th.append((d + math.pi) % (2 * math.pi) - math.pi)
    return th, (cx, cy, r)

def turning_points(t, th):
    """One extreme per swing: the track is cut where it crosses the rest line (with a 2 degree hysteresis so
    noise near the bottom makes no crossing), the extreme sample of each piece is taken, and the plan's parabola
    through it and its two neighbours gives the turning time and angle."""
    arm = math.radians(2)
    pieces, cur, sign = [], [], 0
    for i, v in enumerate(th):
        sg = 1 if v > arm else (-1 if v < -arm else 0)
        if sg and sg != sign:
            if cur and sign:
                pieces.append((sign, cur))
            cur, sign = [], sg
        if sign:
            cur.append(i)
    if cur and sign:
        pieces.append((sign, cur))
    tp = []
    for sign, idx in pieces[1:-1]:                 # the first and last pieces may be cut off by the recording
        i = max(idx, key=lambda k: sign * th[k])
        if i == 0 or i == len(th) - 1:
            continue
        t0, t1, t2 = t[i - 1], t[i], t[i + 1]
        y0, y1, y2 = th[i - 1], th[i], th[i + 1]
        den = (t0 - t1) * (t0 - t2) * (t1 - t2)
        A = (t2 * (y1 - y0) + t1 * (y0 - y2) + t0 * (y2 - y1)) / den
        B = (t2 * t2 * (y0 - y1) + t1 * t1 * (y2 - y0) + t0 * t0 * (y1 - y2)) / den
        Cc = y0 - A * t0 * t0 - B * t0
        if A == 0 or not (t0 <= -B / (2 * A) <= t2):
            tp.append((t1, abs(y1), sign))      # the parabola's vertex outside its three samples: keep the sample
            continue
        tv = -B / (2 * A)
        tp.append((tv, abs(Cc - B * B / (4 * A)), sign))
    return tp

def fit(halves, f, off=0.0):
    num = sum(f(a - off) * d for a, d in halves)
    den = sum(f(a - off) ** 2 for a, d in halves)
    s = num / den
    res = [d - s * f(a - off) for a, d in halves]
    return s, math.sqrt(sum(r * r for r in res) / len(res)), res

def main(cfgpath):
    cfg = json.load(open(cfgpath))
    t, a = load(cfg)
    th, circ = angles(t, a, cfg)
    dt = (t[-1] - t[0]) / (len(t) - 1)
    print('samples', len(t), 'mean step', round(dt, 6), 's;  pivot fit', circ)
    tp = turning_points(t, th)
    # small-noise guard: a half-swing shorter than a fifth of the median is a wiggle, merge it
    halves_mean, halves_start = [], []
    for i in range(len(tp) - 1):
        d = tp[i + 1][0] - tp[i][0]
        halves_mean.append(((tp[i][1] + tp[i + 1][1]) / 2, d))
        halves_start.append((tp[i][1], d))
    med = sorted(d for _, d in halves_mean)[len(halves_mean) // 2]
    keep = [k for k, (_, d) in enumerate(halves_mean) if 0.5 * med < d < 1.5 * med]
    halves_mean = [halves_mean[k] for k in keep]
    halves_start = [halves_start[k] for k in keep]
    amps = [math.degrees(x) for x, _ in halves_mean]
    print('half-swings', len(halves_mean), ' amplitude from', round(max(amps), 2), 'to', round(min(amps), 2), 'deg')
    decay = [abs(tp[i][1] - tp[i + 1][1]) / tp[i][1] for i in range(len(tp) - 1)]
    print('decay per half-swing: median', round(sorted(decay)[len(decay) // 2] * 100, 3), '%, max',
          round(max(decay) * 100, 3), '%')
    # noise floor
    pairs = []
    for i in range(len(halves_mean)):
        for j in range(i + 1, len(halves_mean)):
            if abs(halves_mean[i][0] - halves_mean[j][0]) < math.radians(1):
                pairs.append(halves_mean[i][1] - halves_mean[j][1])
    if len(pairs) >= 10:
        floor = math.sqrt(sum(p * p for p in pairs) / len(pairs) / 2)
        how = f'{len(pairs)} pairs within 1 deg'
    else:
        diffs = [halves_mean[i + 1][1] - halves_mean[i][1] for i in range(len(halves_mean) - 1)]
        floor = 0.5 * math.sqrt(sum(x * x for x in diffs) / len(diffs))
        how = 'half the RMS of successive differences'
    print(f'noise floor {floor * 1e3:.3f} ms ({how})')
    out = {}
    for name, f in [('E', R), ('Q', Rq), ('C', Rc), ('S3 (post hoc reference)', R3)]:
        s, rms, res = fit(halves_mean, f)
        out[name] = rms
        print(f'{name}: T0/2 = {s:.6f} s, RMS {rms * 1e3:.3f} ms, RMS/floor {rms / floor:.2f}')
    best = None
    for i in range(-400, 401):
        off = math.radians(i * 0.025)
        s, rms, _ = fit(halves_mean, R, off)
        if best is None or rms < best[1]:
            best = (i * 0.025, rms, s)
    print(f'E+delta: delta = {best[0]:+.3f} deg, RMS {best[1] * 1e3:.3f} ms, T0/2 {best[2]:.6f} s')
    s2, rms2, _ = fit(halves_start, R)
    print(f'P8 check, paired with the starting amplitude: RMS {rms2 * 1e3:.3f} ms against {out["E"] * 1e3:.3f} ms')
    print('\nP5 (E RMS <= 1.5 floor):', 'not killed' if out['E'] <= 1.5 * floor else 'KILLED')
    if max(amps) >= 60:
        ok = out['Q'] >= 2 * out['E'] and out['C'] > out['Q']
        print('P6 (Q >= 2 E, C larger):', 'not killed' if ok else 'KILLED')
    else:
        print('P6: void (start below 60 deg)')
    print('P7 (|delta| <= 1 deg):', 'not killed' if abs(best[0]) <= 1 else 'KILLED')
    print('P8 (start-pairing change below the floor where decay < 2%):',
          'not killed' if abs(rms2 - out['E']) < floor else 'KILLED')
    # a table by amplitude band, for the record
    print('\nband (deg)  n  mean measured/fitted ratio of E')
    sE = fit(halves_mean, R)[0]
    for lo in range(0, 180, 15):
        sel = [(a, d) for a, d in halves_mean if lo <= math.degrees(a) < lo + 15]
        if sel:
            m = sum(d / (sE * R(a)) for a, d in sel) / len(sel)
            print(f'{lo:3d}-{lo + 15:3d}  {len(sel):3d}  {m:.5f}')

if __name__ == '__main__':
    main(sys.argv[1])
