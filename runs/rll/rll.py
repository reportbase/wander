"""RLL stage 1: a shape rolling without slipping on a line, read as a chain of pivots (plans/rll-plan.md).
Usage: python3 runs/rll/rll.py /tmp/lib.json   (draw's library dump, as CHN runs 3-5)
The referee rolls the body by search (rotate clockwise about the contact until the next vertex lands, floats, atan2);
the chain's reading uses only the hull's pairs (turns) and its link lengths (travel)."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'chn'))
from fractions import Fraction as F
import numpy as np
from chn2 import STAR, PENTA

SQRT = 0
def length(d):
    global SQRT; SQRT += 1; return math.hypot(*d)

def hull(P, exact=False):
    pts = sorted(set(map(tuple, P)))
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    scale = max(max(abs(x) for x, _ in pts), max(abs(y) for _, y in pts))
    tol = 0 if exact else 1e-12 * scale * scale
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= tol: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= tol: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]                      # counter-clockwise, no collinear corners

def roll(P, start):
    """Referee: P's vertices, rolled to the right on y = 0 starting with vertex `start` as the contact and the body
    resting on the edge before it. Returns the contact order (vertex indices), the rotation at each, the contact x's,
    one marked point's samples, and the lowest any vertex went."""
    V = np.array(P, float); n = len(V)
    # place: edge (start-1 -> start) on the ground... rotate so that edge is horizontal, body above
    H = hull([tuple(v) for v in V]); Hi = [next(i for i in range(n) if tuple(V[i]) == h) for h in H]
    k = Hi.index(start); a, b = V[Hi[k - 1]], V[Hi[k]]
    ang = -math.atan2(b[1] - a[1], b[0] - a[0]); R = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
    V = (V - b) @ R.T; V[:, 1] -= V[:, 1].min()     # pivot at origin on the ground, body above
    mark = V.mean(0) + np.array([0.123, 0.0457])  # a marked point of the body
    pivot = start; order = []; turns = []; xs = [0.0]; lowest = 0.0; arcs = []; total = 0.0
    for step in range(len(H)):
        p = V[pivot].copy(); best = None
        for j in range(n):
            if j == pivot: continue
            r = V[j] - p
            if np.hypot(*r) < 1e-12: continue
            a = math.atan2(r[1], r[0])
            if a < -1e-12: continue
            if best is None or a < best[0] - 1e-12 or (abs(a - best[0]) <= 1e-12 and np.hypot(*r) > np.hypot(*(V[best[1]] - p))):
                best = (max(a, 0.0), j)
        a, j = best
        # sample the rotation: every vertex's height, and the marked point's distance to the pivot
        r0 = np.hypot(*(mark - p)); dev = 0.0
        for s in np.linspace(0, a, 33):
            Rs = np.array([[math.cos(-s), -math.sin(-s)], [math.sin(-s), math.cos(-s)]])
            W = (V - p) @ Rs.T + p; lowest = min(lowest, W[:, 1].min() / max(1, np.abs(V).max()))
            m = (mark - p) @ Rs.T + p; dev = max(dev, abs(np.hypot(*(m - p)) - r0))
        Ra = np.array([[math.cos(-a), -math.sin(-a)], [math.sin(-a), math.cos(-a)]])
        V = (V - p) @ Ra.T + p; mark = (mark - p) @ Ra.T + p
        arcs.append((dev, a)); turns.append(a); total += a; order.append(j); xs.append(V[j][0]); pivot = j
    return order, turns, xs, arcs, lowest, total, mark

def pairs_t(H):
    n = len(H); out = []
    for k in range(n):
        a = (H[k][0] - H[k - 1][0], H[k][1] - H[k - 1][1]); b = (H[(k + 1) % n][0] - H[k][0], H[(k + 1) % n][1] - H[k][1])
        d = a[0] ** 2 + a[1] ** 2; x = (b[0] * a[0] + b[1] * a[1]) / d; y = (b[1] * a[0] - b[0] * a[1]) / d
        out.append((x, y))
    return out

def check(name, P, exact=False, k=None, quiet=False):
    global SQRT
    H = hull(P, exact); idx = {tuple(map(float, p)): i for i, p in enumerate(P)}
    Hf = [tuple(map(float, h)) for h in H]; Hi = [idx[h] for h in Hf]
    order, turns, xs, arcs, lowest, total, mark = roll([tuple(map(float, p)) for p in P], Hi[0])
    # R1: the contacts are the hull's corners in order. Run 1b: rolling right, turning clockwise, goes forward round the
    # counter-clockwise hull; run 1a expected it backwards (my code).
    exp = Hi[1:] + Hi[:1]
    r1 = order == exp
    # R2: the turn at each contact is the hull pair's turn (the writer's atan2 only to compare), t finite and positive
    pr = pairs_t(H); n = len(H)
    t = [y / (math.sqrt(float(x * x + y * y)) + float(x)) for x, y in pr]
    walk = sum(1 for (x, y) in pr if y == 0 and x < 0) if exact else sum(1 for (x, y) in pr if abs(y) < 1e-12 and x < 0)
    pos = all(tv > 0 and math.isfinite(tv) for tv in t)
    past = sum(1 for x, y in pr if x < 0 and abs(x) > 1e-12 * math.hypot(float(x), float(y)))   # run 1b: a square held square
    turn_of = {Hi[kk]: math.atan2(float(pr[kk][1]), float(pr[kk][0])) for kk in range(n)}
    off_hull = sorted(set(order) - set(Hi))
    e2 = max((abs(turns[i] - turn_of[order[i - 1] if i else Hi[0]]) for i in range(n) if (order[i - 1] if i else Hi[0]) in turn_of), default=0)
    # R3: contacts at the running sums of the hull's link lengths (in roll order)
    s0 = SQRT; L = []; cur = Hi[0]
    sumx = [0.0]
    for i in range(n):
        nxt = order[i]; d = (P[nxt][0] - P[cur][0], P[nxt][1] - P[cur][1]); sumx.append(sumx[-1] + length((float(d[0]), float(d[1])))); cur = nxt
    e3 = max(abs(a - b) for a, b in zip(xs, sumx)) / max(1, sumx[-1]); roots = SQRT - s0
    # R4: arcs, one lap
    e4 = max(d for d, _ in arcs); lap = abs(total - 2 * math.pi)
    res = dict(name=name, n=len(P), hull=n, r1=r1, pos=pos, walk=walk, past=past, e2=e2, e3=e3, roots=roots, e4=e4,
               lap=lap, perim=sumx[-1], lowest=lowest, off_hull_pivots=off_hull)
    if not quiet: print(res)
    return res

print(f'tally before: sqrt {SQRT}')
star = check('star', STAR, exact=True); penta = check('pentagram', PENTA, exact=True)
# R5: scale the star by 7/3
k = F(7, 3); s7 = check('star x7/3', [(k * x, k * y) for x, y in STAR], exact=True)
print(f'R5 turns equal (from pairs, exact): {pairs_t(hull(STAR, True)) == pairs_t(hull([(k*x, k*y) for x, y in STAR], True))}; '
      f'perimeter ratio {s7["perim"] / star["perim"]:.12f} (7/3 = {7/3:.12f})')

L = json.load(open(sys.argv[1])); rows = []
for s in L:
    P = np.array(s['loops'][0], float)
    if len(P) > 1 and np.all(P[0] == P[-1]): P = P[:-1]
    keep = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1) > 1e-9 * np.ptp(P, axis=0).max(); P = P[keep]
    try: rows.append(check(s['key'], [tuple(p) for p in P], quiet=True))
    except Exception as e: rows.append(dict(name=s['key'], error=repr(e)))
bad = [r for r in rows if 'error' in r or not (r['r1'] and r['pos'] and r['walk'] == 0 and r['e2'] < 1e-9 and r['e3'] < 1e-9 and r['e4'] < 1e-9 and r['lap'] < 1e-9 and r['lowest'] > -1e-9 and not r['off_hull_pivots'])]
print(f'library: {len(rows)} shapes; every prediction held on {len(rows) - len(bad)}')
for r in bad: print('  off:', r)
print('hull corners past square (x < 0):', [(r['name'], r['past']) for r in rows if r.get('past')])
print('shapes whose outline has corners off the hull (never pivots):', sum(1 for s, r in zip(L, rows) if r.get('hull', 0) < r.get('n', 0)))
print(f'square roots: {SQRT} (one per link length, the travel; the turns from pairs used none but t\'s |z|)')
