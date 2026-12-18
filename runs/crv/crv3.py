# CRV run 3: C5's rate settled (plan: plans/crv-plan.md, "Run 3 plan"). Run 2's evidence functions, unchanged,
# carried to d = 1/4096. Fractions only inside the evidence block.
import re, time
t_start = time.time()
FAILS = []
def verdict(code, ok, msg):
    print(f"[{'held' if ok else 'KILLED'}] {code}: {msg}")
    if not ok: FAILS.append(code)

# >>> evidence
from fractions import Fraction as F

def dbl_plus(a, b):
    """Half-slopes (a, b), a^2 + b^2 < 1, to the doubled point (s, t) of the turn, with q = sqrt(1 + s^2 + t^2)."""
    r2 = a * a + b * b
    return (2 * a / (1 - r2), 2 * b / (1 - r2)), (1 + r2) / (1 - r2)

def dbl_minus(a, b):
    """The boost's doubled point in Klein's chart, with q = sqrt(1 - s^2 - t^2)."""
    r2 = a * a + b * b
    return (2 * a / (1 + r2), 2 * b / (1 + r2)), (1 - r2) / (1 + r2)

def corner(law, P, q, U, W):
    """The corner at P between edges to U and W, as the pair (re, im) whose ratio im/re is the corner's slope."""
    u = (U[0] - P[0], U[1] - P[1]); w = (W[0] - P[0], W[1] - P[1])
    uw = u[0] * w[0] + u[1] * w[1]; cr = u[0] * w[1] - u[1] * w[0]
    pu = P[0] * u[0] + P[1] * u[1]; pw = P[0] * w[0] + P[1] * w[1]
    r2 = P[0] ** 2 + P[1] ** 2
    if law == 'flat':
        return (uw, cr)
    if law == 'turn':
        return ((1 + r2) * uw - pu * pw, cr * q)
    if law == 'boost':
        return ((1 - r2) * uw + pu * pw, cr * q)

def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def ccw(pts):
    (x0, y0), (x1, y1), (x2, y2) = [p[0] for p in pts]
    return pts if (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) > 0 else [pts[0], pts[2], pts[1]]

def tri_W(law, pts):
    """pts: three (point, q), counterclockwise. W = product of the three interior corners."""
    Wp = (F(1), F(0))
    for i in range(3):
        P, q = pts[i]; U = pts[(i + 1) % 3][0]; Wv = pts[(i - 1) % 3][0]
        Wp = mul(Wp, corner(law, P, q, U, Wv))
    return Wp

def shoelace(pts):
    (x0, y0), (x1, y1), (x2, y2) = [p[0] for p in pts]
    return abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)) / 2

def is_square(x):
    x = F(x)
    if x < 0: return False
    def isq(n):
        r = int(n ** 0.5) if n < 2 ** 52 else None
        if r is None:
            lo, hi = 0, 1 << ((n.bit_length() + 1) // 2 + 1)
            while lo < hi:
                m = (lo + hi + 1) // 2
                if m * m <= n: lo = m
                else: hi = m - 1
            r = lo
        for c in (r - 1, r, r + 1):
            if c >= 0 and c * c == n: return True
        return False
    return isq(x.numerator) and isq(x.denominator)

EVID = {}
# C1 bookkeeping: every vertex checked doubled, every value a Fraction
VERT_OK = [True]; FRAC_OK = [True]
def vert(law, a, b):
    (s, t), q = (dbl_plus if law != 'boost' else dbl_minus)(F(a), F(b))
    r2 = s * s + t * t
    lhs = 1 + r2 if law != 'boost' else 1 - r2
    if not (lhs == q * q and q > 0 and is_square(lhs)): VERT_OK[0] = False
    for x in (s, t, q):
        if type(x) is not F: FRAC_OK[0] = False
    return ((s, t), q)

def check_frac(*xs):
    for x in xs:
        if isinstance(x, tuple):
            check_frac(*x)
        elif type(x) is not F:
            FRAC_OK[0] = False

OFF = [(-1, -1), (1, 0), (0, 1)]
CASES = {}
for law in ('turn', 'boost'):
    for (a0, b0) in ((F(1, 5), F(1, 7)), (F(1, 2), F(1, 3))):
        rows = []
        for k in range(2, 13):
            d = F(1, 2 ** k)
            pts = ccw([vert(law, a0 + d * o[0], b0 + d * o[1]) for o in OFF])
            W = tri_W(law, pts)
            L = W[1] / W[0]
            wbar = sum(1 / p[1] ** 3 for p in pts) / 3
            A = shoelace(pts)
            Rr = L / (wbar * A)
            check_frac(W, L, wbar, A, Rr)
            rows.append((d, Rr, L))
        CASES[(law, a0, b0)] = rows
# <<< evidence

print(f"CRV run 3, {time.strftime('%Y-%m-%d')}\n")
src = open(__file__).read()
block = src.split('# >>> evidence')[1].split('# <<< evidence')[0]
code_only = '\n'.join(l.split('#')[0] for l in block.splitlines())
code_only = re.sub(r'"""[\s\S]*?"""', '', code_only)
banned = re.findall(r'\b(sqrt|atan2?|pi|math|mpmath|sympy|numpy|tan|cos|sin|exp|log|float|mpf)\b', code_only)
verdict('D4', VERT_OK[0] and FRAC_OK[0] and not banned,
        f"doubled vertices {VERT_OK[0]}, all Fractions {FRAC_OK[0]}, names found in evidence: {sorted(set(banned)) or 'none'}")
for (law, a0, b0), rows in CASES.items():
    tgt = 1 if law == 'turn' else -1
    print(f"\n-- {law}, half-slope centre ({a0}, {b0})")
    devs = [r[1] - tgt for r in rows]
    facs = [devs[i - 1] / devs[i] for i in range(1, len(devs))]
    for i, (d, Rr, L) in enumerate(rows):
        print(f"   d = 1/{d.denominator:<5d} L = {float(L): .6e}  R - ({tgt}) = {float(devs[i]): .6e}"
              + (f"  factor {float(facs[i - 1]):.6f}" if i else ''))
    verdict('D1', all(abs(f - 4) <= F(1, 20) for f in facs[-3:]),
            f"{law} ({a0}, {b0}): last three factors " + ', '.join(f"{float(f):.5f}" for f in facs[-3:]) + " within 4 +- 0.05")
    verdict('D2', abs(devs[-1]) < F(1, 10 ** 5), f"{law} ({a0}, {b0}): |R - ({tgt})| at d = 1/4096 = {float(abs(devs[-1])):.3e}")
    # exact a, b from the two smallest sizes: dev = a d^2 + b d^3
    (d1, _, _), (d2, _, _) = rows[-2], rows[-1]
    e1, e2 = devs[-2], devs[-1]
    b = (e1 / d1 ** 2 - e2 / d2 ** 2) / (d1 - d2); a = e2 / d2 ** 2 - b * d2
    print(f"   reported: a = {float(a):.6f}, b = {float(b):.6f}, b/a = {float(b / a):.3f}")
    dist = [f - 4 for f in facs]
    rat = [dist[i - 1] / dist[i] for i in range(len(dist) - 3, len(dist))]
    print("   distance from 4: " + ', '.join(f"{float(x):.5f}" for x in dist[-4:]) + "; ratios " + ', '.join(f"{float(x):.4f}" for x in rat))
    if law == 'turn' and a0 == F(1, 5):
        verdict('D3', all(abs(x - 2) <= F(3, 20) for x in rat), "ratios of consecutive distances within 2 +- 0.15")
print(f"\n{len(FAILS)} killed: {sorted(set(FAILS)) or 'none'}; {time.time() - t_start:.1f} s")
