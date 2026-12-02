"""CHN run 5: the pivot's whole turn as a read's half (plans/chn-plan.md, "Run 5").
Usage: python3 runs/chn/chn5.py /tmp/lib.json   (the dump as in runs 3-4)"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, sympy as sp
from fractions import Fraction as F
from chn import chain
from chn2 import STAR, PENTA

TRIG = 0   # trigonometric calls made inside a prediction's own check (the writer's tan(phi/2) is counted apart)

# N1, exact, in Q(|z|)
for name, P in (('star', STAR), ('pentagram', PENTA)):
    z = chain(P); n = len(P); bad = 0; rat = 0; edge = []
    for k, (x, y) in enumerate(z):
        j = (k + 1) % n; X, Y = sp.Rational(x.numerator, x.denominator), sp.Rational(y.numerator, y.denominator)
        r = sp.sqrt(X * X + Y * Y); t = Y / (r + X)
        if sp.simplify(sp.radsimp(2 * t / (1 - t * t)) - Y / X) != 0: bad += 1
        if r.is_Rational: rat += 1
        big = sp.simplify(sp.Abs(t) - 1) > 0
        kind = ('tip' if j % 2 == 0 else 'notch') if name == 'star' else 'point'
        edge.append((j, kind, x < 0, bool(big), float(t)))
    print(f'N1 {name}: identity fails at {bad}; |t|>1 iff x<0 at every pivot {all(a == b for _, _, a, b, _ in edge)}; '
          f'rational t at {rat} of {n}')
    for j, kind, neg, big, tv in edge: print(f'    pivot {j} ({kind}): x<0 {neg}, |t|>1 {big}, t {tv:+.5f}')

L = json.load(open(sys.argv[1])); r4 = json.load(open('runs/chn/chn-run4.json'))

def drop_repeats(P, tol=1e-9):
    l = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); keep = l > tol * l.max(); return P[keep]

def rounds_half(t, walkfac):
    """Run 5b: a half-direction landing on Re H = 0 is no crossing by itself; a crossing is counted when the side of
    Re H (zero within 1e-12 of |H| taken as no side) changes, its sense from the side of Im H. Run 5a counted a landing
    as a crossing (my code), so a square turn's 90 degrees of half-turn landing on the line and coming back counted 1."""
    H = 1 + 0j; c = 0; last = 1
    for tk in t:
        f = walkfac if not np.isfinite(tk) else complex(1, tk)
        H = H * f; H /= max(abs(H.real), abs(H.imag))                   # renormalised by a positive number
        side = 0 if abs(H.real) <= 1e-12 * abs(H) else (1 if H.real > 0 else -1)
        if side and side != last:
            c += (1 if H.imag > 0 else -1) * (1 if last > 0 else -1); last = side
    return c

n2w = 0; n3w = 0; n2cnt = []; equal = []; q_ok = []; horizon = []; n6 = []; npiv = 0
for s in L:
    key = s['key']
    for li, lp in enumerate(s['loops']):
        P = np.array(lp, float)
        if len(P) > 1 and np.all(P[0] == P[-1]): P = P[:-1]
        P = drop_repeats(P); n = len(P)
        a = np.roll(P, -1, 0) - P; c = a[:, 0] + 1j * a[:, 1]; z = np.roll(c, -1) / c      # z[k] read at pivot k+1
        x, y = z.real, z.imag; r = np.abs(z); den = r + x
        walk = den <= 1e-12 * r
        with np.errstate(divide='ignore', invalid='ignore'): t = np.where(walk, np.inf, y / den)
        for k in range(n): 
            if walk[k]: horizon.append((key, li, (k + 1) % n))
        npiv += n
        # N2 (writer's check, marked)
        wt = np.tan(np.angle(z[~walk]) / 2)
        e2 = np.abs(t[~walk] - wt) / np.maximum(1, np.abs(wt)); n2w = max(n2w, e2.max() if e2.size else 0)
        if li == 0:
            sq = np.abs(np.abs(t) - 1) <= 1e-12
            n2cnt.append((key, int(((np.abs(t) > 1) & ~sq).sum()), r4[key]['m1']))
        # N3: Q one next-link length behind pivot k+1 on its incoming line
        for k in range(n):
            if walk[k]: continue
            j = (k + 1) % n; u = a[k] / np.linalg.norm(a[k]); Q = P[j] - np.linalg.norm(a[j]) * u
            d = P[(j + 1) % n] - Q; along = d @ u; across = u[0] * d[1] - u[1] * d[0]
            sl = across / along
            n3w = max(n3w, abs(sl - t[k]) / max(1, abs(t[k])))
        # N4
        lens = np.linalg.norm(a, axis=1)
        if li == 0 and np.all(np.abs(lens - lens.mean()) <= 1e-9 * lens.mean()):
            u = a / lens[:, None]; Q = np.roll(P, -1, 0) - np.roll(lens, -1)[:, None] * u   # Q at pivot k+1 from link k
            equal.append(key); q_ok.append(bool(np.all(np.linalg.norm(Q - P, axis=1) <= 1e-9 * lens.mean())))
        # N6 against run 4's rounds (the writer's sum)
        if li < 6:
            hp = rounds_half(t, 1j); hm = rounds_half(t, -1j)
            ref = r4[key]['rounds'][li] if li < len(r4[key]['rounds']) else None
            n6.append((key, li, int(walk.sum()), hp, hm, ref))

print(f'N2 worst |t - tan(phi/2)| (relative) over {npiv} pivots: {n2w:.2e}')
off = [(k, a, b) for k, a, b in n2cnt if a != b]
print(f'N2 |t|>1 count = run 4 M1 count on {len(n2cnt) - len(off)} of {len(n2cnt)} shapes; differ: {off}')
print(f'N3 worst |slope from Q - t| (relative): {n3w:.2e}')
print(f'N4 shapes with every link equal: {equal}; Q is the previous pivot on all of them: {all(q_ok)}')
print(f'N5 pivots with t infinite (the horizon): {horizon}')
bad6 = []
for key, li, nb, hp, hm, ref in n6:
    if ref is None: continue
    rb, ra, rbb = ref
    if nb == 0 and not (hp == hm == ra == rbb): bad6.append((key, li, hp, hm, ra, rbb))
    if nb and sorted((hp, hm)) != sorted((ra, rbb)): bad6.append((key, li, 'walk', hp, hm, ra, rbb))
print(f'N6 loops compared {sum(1 for q in n6 if q[5] is not None)}; disagree: {bad6}')
print('N6 walk-back loops:', [(k, li, hp, hm, ref) for k, li, nb, hp, hm, ref in n6 if nb])
print(f'trig calls inside the predictions\' own checks: {TRIG}')
