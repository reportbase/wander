"""OPV: an irregular shape from one pivot, and what a step adds.  plans/opv-plan.md.

Exact arithmetic throughout (integers and Fractions).  Run from the repository's root:
    python3 runs/opv/opv.py            (about two minutes)

A polygon's edges are its paint (edge k a colour of its own).  The read from a pivot O is, over the
directions from O (a cone under a half turn, since O is outside the convex hull), the first edge met
along each direction and the directions where that changes.  No lengths.
"""
import json, random, sys
from fractions import Fraction as F

def cross(a, b): return a[0] * b[1] - a[1] * b[0]
def dot(a, b): return a[0] * b[0] + a[1] * b[1]
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])

# ---------------------------------------------------------------- polygons
def simple(P):
    n = len(P)
    def segx(p, q, r, s):
        d1, d2 = cross(sub(q, p), sub(r, p)), cross(sub(q, p), sub(s, p))
        d3, d4 = cross(sub(s, r), sub(p, r)), cross(sub(s, r), sub(q, r))
        if d1 == 0 and d2 == 0:          # collinear: they meet only if their boxes overlap
            return (max(p[0], q[0]) >= min(r[0], s[0]) and max(r[0], s[0]) >= min(p[0], q[0]) and
                    max(p[1], q[1]) >= min(r[1], s[1]) and max(r[1], s[1]) >= min(p[1], q[1]))
        return (d1 * d2 <= 0) and (d3 * d4 <= 0)
    for i in range(n):
        for j in range(i + 1, n):
            if j == i + 1 or (i == 0 and j == n - 1): continue
            if segx(P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]): return False
    return True

def star(seed, n):
    rng = random.Random(seed)
    angs = sorted(rng.random() for _ in range(n))
    import math
    pts = []
    for a in angs:
        r = 1000 * (1 + 0.4 * (2 * rng.random() - 1))
        pts.append((round(r * math.cos(2 * math.pi * a)), round(r * math.sin(2 * math.pi * a))))
    return pts

def spiral():
    C = [(0, 0), (40, 0), (40, 40), (0, 40), (0, 8), (32, 8), (32, 32)]
    w = 2
    sgn = lambda x: (x > 0) - (x < 0)
    def ln(d): return (-sgn(d[1]), sgn(d[0]))   # the left normal of an axis-aligned direction
    L, R = [], []
    for k, p in enumerate(C):
        ns = []
        if k > 0: ns.append(ln(sub(p, C[k - 1])))
        if k < len(C) - 1: ns.append(ln(sub(C[k + 1], p)))
        off = (sum(n[0] for n in ns) * w, sum(n[1] for n in ns) * w)
        L.append(add(p, off)); R.append(sub(p, off))
    return [(x * 25, y * 25) for x, y in L + R[::-1]]

def scale(P, k): return [(x * k, y * k) for x, y in P]

POLYS = {
    'star12': star(11, 12), 'star20': star(12, 20), 'star30': star(13, 30), 'star40': star(14, 40),
    'U': scale([(0, 0), (30, 0), (30, 40), (20, 40), (20, 10), (10, 10), (10, 40), (0, 40)], 40),
    'comb': scale([(0, 0), (50, 0), (50, 30), (42, 30), (42, 8), (30, 8), (30, 30), (20, 30), (20, 8),
                   (8, 8), (8, 30), (0, 30)], 30),
    'Lpocket': scale([(0, 0), (40, 0), (40, 10), (30, 10), (30, 6), (22, 6), (22, 10), (12, 10), (12, 40),
                      (0, 40)], 40),
    'spiral': spiral(),
}

def centre(P):
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    return ((min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2), max(max(xs) - min(xs), max(ys) - min(ys))

def hull(P):
    pts = sorted(set(P))
    def half(it):
        h = []
        for p in it:
            while len(h) >= 2 and cross(sub(h[-1], h[-2]), sub(p, h[-2])) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(pts), half(reversed(pts))
    return lo[:-1] + up[:-1]

def outside(H, O):
    """+1 strictly outside the convex hull, 0 on a hull edge's line where that decides, -1 inside."""
    m = len(H); best = -1
    for i in range(m):
        c = cross(sub(H[(i + 1) % m], H[i]), sub(O, H[i]))
        if c < 0: return 1
        if c == 0: best = 0
    return best

# ---------------------------------------------------------------- the read
def first_edge(P, O, d):
    """The edge first met along direction d from O, exactly (no vertex lies on this ray)."""
    n = len(P); best = None; bi = None
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]
        e = sub(q, p); den = cross(d, e)
        if den == 0: continue
        po = sub(p, O)
        tn, un = cross(po, e), cross(po, d)
        if den < 0: den, tn, un = -den, -tn, -un
        if tn <= 0 or un < 0 or un > den: continue
        t = F(tn, den)
        if best is None or t < best: best, bi = t, i
    return bi

def visible(P, O, k):
    """Vertex k seen from O: no edge not incident to it meets the open segment O-V."""
    n = len(P); V = P[k]; d = sub(V, O)
    for i in range(n):
        if i == k or (i + 1) % n == k: continue
        p, q = P[i], P[(i + 1) % n]
        e = sub(q, p); den = cross(d, e)
        if den == 0: continue
        po = sub(p, O); tn, un = cross(po, e), cross(po, d)
        if den < 0: den, tn, un = -den, -tn, -un
        if 0 < tn < den and 0 <= un <= den: return False
    return True

def angular(P, O):
    """Vertex indices in turning order from O, or None if two vertices share a direction."""
    idx = list(range(len(P)))
    from functools import cmp_to_key
    a = [sub(p, O) for p in P]
    def cmp(i, j):
        c = cross(a[i], a[j])
        return -1 if c > 0 else 1 if c < 0 else 0
    idx.sort(key=cmp_to_key(cmp))
    for x, y in zip(idx, idx[1:]):
        if cross(a[x], a[y]) == 0: return None
    return idx

def read(P, O):
    """The read: event vertices in turning order, the kinds, and the merged string of (edge, kind)."""
    order = angular(P, O)
    if order is None: return None
    n = len(P); a = [sub(p, O) for p in P]
    firsts = [first_edge(P, O, add(a[x], a[y])) for x, y in zip(order, order[1:])]
    events = [order[0]]; string = [('start', firsts[0])]
    for k in range(1, len(order) - 1):
        e1, e2, v = firsts[k - 1], firsts[k], order[k]
        if e1 == e2: continue
        inc = lambda e: v in (e, (e + 1) % n)
        kind = 'a' if inc(e1) and inc(e2) else 'f' if inc(e1) else 'n' if inc(e2) else 'x'
        events.append(v); string.append((kind, e2))
    events.append(order[-1])
    return events, tuple(string)

# ---------------------------------------------------------------- exact rank
def rank(M):
    M = [row[:] for row in M]; r = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

def slope_row(n, k, u, a):
    """Row of d(cross(u,a)/dot(u,a))/d(vertex k's coordinates), u a known direction."""
    c, p = cross(u, a), dot(u, a)
    row = [F(0)] * (2 * n)
    row[2 * k] = F(-u[1] * p - c * u[0], p * p)
    row[2 * k + 1] = F(u[0] * p - c * u[1], p * p)
    return row

def rel_row(n, k0, k, a0, a):
    """Row of d r / d(coordinates), r = cross(a0,a)/dot(a0,a), both vertices unknown."""
    c, p = cross(a0, a), dot(a0, a)
    row = [F(0)] * (2 * n)
    row[2 * k] += F(-a0[1] * p - c * a0[0], p * p)
    row[2 * k + 1] += F(a0[0] * p - c * a0[1], p * p)
    row[2 * k0] += F(a[1] * p - c * a[0], p * p)
    row[2 * k0 + 1] += F(-a[0] * p - c * a[1], p * p)
    return row

def apply(row, vec): return sum(x * y for x, y in zip(row, vec))

# ---------------------------------------------------------------- O1, O2, O5
def pivots(P, seed, dists=(2, 3, 5)):
    import math
    rng = random.Random(seed); (cx, cy), D = centre(P); out = []
    for dd in dists:
        for _ in range(2):
            t = rng.random() * 2 * math.pi
            out.append((cx + round(dd * D * math.cos(t)) + 1, cy + round(dd * D * math.sin(t)) + 3))
    return out

def run_O1_O2_O5():
    res = {}
    for name, P in POLYS.items():
        assert simple(P), name
        n = len(P); (cx, cy), D = centre(P)
        rows_out = []
        for j, O in enumerate(pivots(P, sum(map(ord, name)))):
            R = read(P, O)
            if R is None: continue
            events, _ = R
            vis = [k for k in range(n) if visible(P, O, k)]
            ev_ok = sorted(events) == sorted(vis)
            a = [sub(p, O) for p in P]
            k0 = events[0]
            J = [rel_row(n, k0, k, a[k0], a[k]) for k in events[1:]]
            rk = rank(J); null = 2 * n - rk
            turn = []; sc = []
            for k in range(n): turn += [F(-a[k][1]), F(a[k][0])]; sc += [F(a[k][0]), F(a[k][1])]
            kernel_ok = all(apply(r, turn) == 0 and apply(r, sc) == 0 for r in J)
            v = len(events)
            # O5: k focuses, each event read from one focus and composed by tangent addition
            rng = random.Random(j + 7)
            o5 = True
            for kf in (2, 5, 17):
                foc = [add(a[rng.choice(events)], a[rng.choice(events)]) for _ in range(kf)]
                f1 = foc[0]
                for k in events:
                    fj = foc[rng.randrange(kf)]
                    x = F(cross(fj, a[k]), dot(fj, a[k])); g = F(cross(f1, fj), dot(f1, fj))
                    comp = (x + g) / (1 - x * g)
                    if comp != F(cross(f1, a[k]), dot(f1, a[k])): o5 = False
            # O2: a step b along a random direction, two reads, the zero of direction a known vector
            o2 = []
            for bfrac in (F(1, 10), F(1, 2)):
                import math
                t = rng.random() * 2 * math.pi
                Op = (O[0] + round(float(bfrac) * D * math.cos(t)), O[1] + round(float(bfrac) * D * math.sin(t)))
                if outside(hull(P), Op) != 1 or angular(P, Op) is None: continue
                visA = set(k for k in range(n) if visible(P, O, k))
                visB = set(k for k in range(n) if visible(P, Op, k))
                u = (cx - O[0], cy - O[1])
                J2 = [slope_row(n, k, u, sub(P[k], O)) for k in visA]
                J2 += [slope_row(n, k, u, sub(P[k], Op)) for k in visB]
                rk2 = rank(J2) if J2 else 0
                n2 = len(visA & visB); n1 = len(visA ^ visB); n0 = n - len(visA | visB)
                coll = sum(1 for k in visA & visB if cross(sub(Op, O), sub(P[k], O)) == 0)
                o2.append(dict(b=str(bfrac), both=n2, one=n1, neither=n0, nullity=2 * n - rk2,
                               predicted=n1 + 2 * n0 + coll, collinear=coll))
            rows_out.append(dict(pivot=O, n=n, read=v, visible=len(vis), events_are_visible=ev_ok,
                                 nullity=null, predicted_nullity=2 * n - v + 1,
                                 family_dim=null - 2, plan_formula=2 * n - v - 1,
                                 turn_scale_in_kernel=kernel_ok, O5=o5, O2=o2))
        res[name] = rows_out
    return res

# ---------------------------------------------------------------- O3
def run_O3(G=25):
    out = {}
    for name, P in POLYS.items():
        n = len(P); H = hull(P); (cx, cy), D = centre(P)
        step = (4 * D) // (G - 1)
        x0, y0 = cx - 2 * D + 7, cy - 2 * D + 11       # offsets keep the grid off most vertex lines
        S = {}; skipped = 0
        for i in range(G):
            for j in range(G):
                O = (x0 + i * step, y0 + j * step)
                if outside(H, O) != 1: continue
                R = read(P, O)
                if R is None: skipped += 1; continue
                S[(i, j)] = R[1]
        lines = [(P[i], P[j]) for i in range(n) for j in range(i + 1, n)]
        diff = sep = 0; bad = []
        for (i, j), s in S.items():
            for di, dj in ((1, 0), (0, 1)):
                q = (i + di, j + dj)
                if q not in S or S[q] == s: continue
                diff += 1
                Op = (x0 + i * step, y0 + j * step); Oq = (x0 + q[0] * step, y0 + q[1] * step)
                if any(cross(sub(B, A), sub(Op, A)) * cross(sub(B, A), sub(Oq, A)) <= 0 for A, B in lines):
                    sep += 1
                else: bad.append((Op, Oq))
        out[name] = dict(pivots=len(S), skipped_degenerate=skipped, neighbour_pairs_differing=diff,
                         separated_by_a_vertex_line=sep, unexplained=bad[:5],
                         distinct_strings=len(set(S.values())))
    return out

# ---------------------------------------------------------------- O4
def notch(D, w, d, L):
    """A square side x = D facing O at the origin, a V-notch of half-width w and depth d in it."""
    return [(D, -L), (D, -w), (D + d, 0), (D, w), (D, L), (D + 4, L), (D + 4, -L)]   # a block 4 deep

def run_O4():
    D, w, L = F(1), F(1, 5), F(1, 2)
    res = []
    # one pivot: the read the same at every depth
    reads = set()
    for d in (F(1, 100), F(1, 10), F(1, 2), F(3, 2)):
        P = notch(D, w, d, L); O = (F(0), F(0))
        ev, st = read(P, O)
        a = [sub(p, O) for p in P]; k0 = ev[0]
        slopes = tuple(F(cross(a[k0], a[k]), dot(a[k0], a[k])) for k in ev)
        reads.add((st, slopes))
    one_pivot_same = len(reads) == 1
    for eps in (F(1, 1000), F(1, 10000)):
        for b in (F(1, 100), F(1, 20), F(1, 10)):
            for d in (F(1, 10), F(1, 2)):
                Op = (F(0), b)
                def apex_slope(dd):
                    P = notch(D, w, dd, L)
                    assert simple(P) and visible(P, Op, 2)
                    return F(-b, D + dd)
                s0 = apex_slope(d)
                lo, hi = F(0), F(1)
                while abs(apex_slope(d + hi) - s0) < eps: hi *= 2
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if abs(apex_slope(d + mid) - s0) >= eps: hi = mid
                    else: lo = mid
                formula = eps * (D + d) ** 2 / b
                exact = eps * (D + d) ** 2 / (b - eps * (D + d))
                res.append(dict(eps=str(eps), b=str(b), delta=str(d), found=float(hi),
                                formula=float(formula), off=float(hi / formula - 1),
                                exact_law=float(exact), off_exact=float(hi / exact - 1)))
    return one_pivot_same, res

if __name__ == '__main__':
    out = {}
    out['O1_O2_O5'] = run_O1_O2_O5(); print('O1, O2, O5 done', flush=True)
    out['O4_one_pivot_same'], out['O4'] = run_O4(); print('O4 done', flush=True)
    out['O3'] = run_O3(); print('O3 done', flush=True)
    json.dump(out, open('runs/opv/opv-out.json', 'w'), indent=1, default=str)
    # summary
    O = out['O1_O2_O5']
    rows = [r for v in O.values() for r in v]
    print('O1: pivots', len(rows),
          '| events are the visible vertices:', all(r['events_are_visible'] for r in rows),
          '| nullity = 2n - v + 1:', all(r['nullity'] == r['predicted_nullity'] for r in rows),
          '| turn and scale in the kernel:', all(r['turn_scale_in_kernel'] for r in rows))
    print('   family modulo turn and scale = nullity - 2 = 2n - v - 1:',
          all(r['family_dim'] == r['plan_formula'] for r in rows))
    for name, v in O.items():
        print('  ', name, [(r['n'], r['read'], r['nullity']) for r in v])
    o2 = [s for r in rows for s in r['O2']]
    print('O2: steps', len(o2), '| nullity = n1 + 2 n0 (+ collinear):', all(s['nullity'] == s['predicted'] for s in o2),
          '| any collinear:', sum(s['collinear'] for s in o2))
    for name, v in O.items():
        print('  ', name, [(s['b'], s['both'], s['one'], s['neither'], s['nullity']) for r in v for s in r['O2']])
    print('O5: composition by tangent addition equals one read:', all(r['O5'] for r in rows))
    print('O4: one pivot reads alike at every depth:', out['O4_one_pivot_same'])
    for r in out['O4']:
        print('   eps %-6s b %-5s delta %-4s found %.6g  formula %.6g  off %+.3f  exact law off %+.1e'
              % (r['eps'], r['b'], r['delta'], r['found'], r['formula'], r['off'], r['off_exact']))
    print('O4 within 10%:', all(abs(r['off']) <= 0.10 for r in out['O4']))
    for name, r in out['O3'].items():
        print('O3', name, r)
