# SFT run 1, the exact part (plans/sft-plan.md, X1 to X5).
#   python3 runs/sft/sft.py > runs/sft/run1.txt
# A turn is held as a pair (x, y) on the unit circle of the pivot, in the rationals with the square root of 3
# adjoined; a read's first share is the heat at the half-slope, (1 + x)/2, and the paint doubled is the pair
# doubled, (x^2 - y^2, 2xy). The compiled circuit is held as amplitudes in the Gaussian rationals. The sixteen
# pivots' pairs are composed from one pair got by roots. No arctangent and no trigonometric call; the one
# logarithm is the writer's count of bits, marked.
import math
from fractions import Fraction as F

OK = True


def say(*a):
    print(*a)


def verdict(name, ok, note=""):
    global OK
    OK = OK and ok
    say("  %s: %s%s" % (name, "held" if ok else "KILLED", (" (" + note + ")") if note else ""))


class Q3:
    """a + b*sqrt(3), a and b fractions."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return Q3(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        n = o.a * o.a - 3 * o.b * o.b
        return self * Q3(o.a / n, -o.b / n)

    def __rtruediv__(self, o):
        return Q3(o) / self

    def __eq__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return self.a == o.a and self.b == o.b

    def __float__(self):
        return float(self.a) + float(self.b) * 3 ** 0.5

    def __str__(self):
        if self.b == 0:
            return str(self.a)
        if self.a == 0:
            return "(%s)r3" % self.b
        return "%s + (%s)r3" % (self.a, self.b)


R3 = Q3(0, 1)
PAINT = [(Q3(1), Q3(0)), (Q3(F(-1, 2)), Q3(0, F(1, 2))), (Q3(F(-1, 2)), Q3(0, F(-1, 2)))]   # 0, 1/3, 2/3 of a turn
QUARTER = [(1, 0), (0, 1), (-1, 0), (0, -1)]                                                  # the edges of L = 4


def compose(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def back(p, q):
    """p with the pivot moved to q."""
    return (p[0] * q[0] + p[1] * q[1], p[1] * q[0] - p[0] * q[1])


def double(p):
    return (p[0] * p[0] - p[1] * p[1], 2 * p[0] * p[1])


def heat(p):
    return (1 + p[0]) / 2


say("SFT run 1, the exact part. Pairs in Q(sqrt 3) (r3 its root), amplitudes in the Gaussian rationals.")

# ---------------------------------------------------------------------------------------------------------- X1
say("\nX1  the kept slot off an edge: four slots, the paint at 0, 1/3, 2/3 of a turn")
slots = []
bad = 0
for k in range(3):
    row = []
    for m in range(4):
        d = back(PAINT[k], QUARTER[m])                 # the paint's turn from edge m
        orbit = heat(d) * heat(double(d))              # the last read's heat times the first's (the turn doubled)
        row.append(orbit)
        if not (d[0] == -1):
            u = d[1] / (1 + d[0])                      # the leftover half-slope
            if not (u == 0):
                u1 = 2 * u / (1 - u * u) if not (u * u == 1) else None
                if u1 is not None and not (u1 * u1 == 1):
                    U = 2 * u1 / (1 - u1 * u1)
                    closed = U * U * (1 + u * u) / (16 * u * u * (1 + U * U))
                    bad += 0 if closed == orbit else 1
                    if k == 1:
                        say("    slot %d: u = %-22s u+u = %-14s U = %-10s chance %s = %.4f" % (
                            m, u, u1, U, orbit, float(orbit)))
    slots.append(row)
    say("  paint %d/3: %s   sum %s" % (k, ", ".join("%.4f" % float(x) for x in row), sum(row, Q3(0))))
want1 = [Q3(F(1, 16)), Q3(F(3, 8), F(3, 16)), Q3(F(3, 16)), Q3(F(3, 8), F(-3, 16))]
mix = [(slots[0][m] + slots[1][m] + slots[2][m]) / 3 for m in range(4)]
say("  mixed evenly: %s" % ", ".join(str(x) for x in mix))


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def circuit(pivot0=(F(1), F(0)), pivot1=(F(0), F(-1))):
    """The compiled order finding, two reads of one control. The work register's three ways are 1, 4, 16
    (4^x mod 21); U takes 1 to 4 to 16 to 1. pivot0, pivot1: the factor on the control's second way before the
    last read, after a first digit 0 and after a first digit 1 (the right ones: 1 and -i). Returns the shares
    of (first digit, second digit, way)."""
    U1 = {0: 1, 1: 2, 2: 0}
    U2 = {0: 2, 1: 0, 2: 1}
    out = {}
    for d1 in (0, 1):
        # first read: control (|0> + |1>), controlled U^2 on way 0, then the read: |0> + |1> or |0> - |1>
        work = {}
        for c, amp in ((0, (F(1), F(0))), (1, (F(1), F(0)))):
            w = U2[0] if c else 0
            sign = -1 if (c == 1 and d1 == 1) else 1
            work[w] = tuple(sign * x for x in amp)
        # second read: a new control, controlled U, the pivot's factor, the read
        piv = pivot1 if d1 else pivot0
        for d2 in (0, 1):
            for wout in range(3):
                amp = (F(0), F(0))
                for w, a in work.items():
                    for c in (0, 1):
                        if (U1[w] if c else w) != wout:
                            continue
                        x = gmul(a, piv) if c else a
                        if c == 1 and d2 == 1:
                            x = (-x[0], -x[1])
                        amp = (amp[0] + x[0], amp[1] + x[1])
                # four halvings: two controls made and two read
                out[(d1, d2, wout)] = (amp[0] * amp[0] + amp[1] * amp[1]) / 16
    return out


c0 = circuit()
tot = sum(c0.values())
outs = [sum(c0[(d1, d2, w)] for w in range(3)) for d2, d1 in ((0, 0), (0, 1), (1, 0), (1, 1))]
say("  the circuit's outputs 00, 01, 10, 11 (first digit written last): %s   sum %s" % (
    ", ".join(str(x) for x in outs), tot))
verdict("X1", bad == 0 and slots[1] == want1 and slots[2] == [want1[0], want1[3], want1[2], want1[1]]
        and slots[0] == [Q3(1), Q3(0), Q3(0), Q3(0)] and mix == [Q3(F(3, 8)), Q3(F(1, 4)), Q3(F(1, 8)), Q3(F(1, 4))]
        and outs == [F(3, 8), F(1, 4), F(1, 8), F(1, 4)] and tot == 1,
        "orbit, closed form and circuit; the nearest slot kept %.4f at a third of a turn" % float(slots[1][1]))

# ---------------------------------------------------------------------------------------------------------- X2
say("\nX2  the first read")
h1 = [heat(double(p)) for p in PAINT]
p0 = sum(h1, Q3(0)) / 3
w0 = [h / (3 * p0) for h in h1]
w1 = [(1 - h) / (3 * (1 - p0)) for h in h1]
say("  heats at the three paints: %s; the digit 0 in %s of the records" % (", ".join(str(h) for h in h1), p0))
say("  the paints given 0: %s; given 1: %s" % (", ".join(str(x) for x in w0), ", ".join(str(x) for x in w1)))
cd1 = sum(v for (d1, d2, w), v in c0.items() if d1 == 0)
verdict("X2", h1 == [Q3(1), Q3(F(1, 4)), Q3(F(1, 4))] and p0 == F(1, 2) and cd1 == F(1, 2)
        and w0 == [Q3(F(2, 3)), Q3(F(1, 6)), Q3(F(1, 6))] and w1 == [Q3(0), Q3(F(1, 2)), Q3(F(1, 2))])

# ---------------------------------------------------------------------------------------------------------- X3
say("\nX3  the second read against the pivot, the first digit 0")
fs = sorted(set(F(a, b) for a in range(-30, 31) for b in (1, 2, 3, 5, 7, 11, 13, 17)) - {F(0)})
fs = fs[len(fs) // 2 - 100:len(fs) // 2 + 100]        # the 200 nearest home, none at home
bad3 = bad4 = 0
whole = None
for f in fs:
    piv = ((1 - f * f) / (1 + f * f), -2 * f / (1 + f * f))
    c = circuit(pivot0=piv)
    half = sum(v for (d1, d2, w), v in c.items() if d1 == 0)
    sh = {(d2, w): c[(0, d2, w)] / half for d2 in (0, 1) for w in range(3)}
    if whole is None and f != 0:
        whole = [w for w in range(3) if sh[(0, w)] != 0 and sh[(1, w)] != 0 and sh[(0, w)] != sh[(1, w)]]
        assert len(whole) == 1
        whole = whole[0]
    if f == 0:
        continue
    four = [sh[(0, whole)], sum(sh[(0, w)] for w in range(3) if w != whole),
            sh[(1, whole)], sum(sh[(1, w)] for w in range(3) if w != whole)]
    want = [F(1, 2) / (1 + f * f), F(1, 4), F(1, 2) * f * f / (1 + f * f), F(1, 4)]
    bad3 += 0 if four == want else 1
    cc = (1 - f * f) / (1 + f * f)
    o = [sum(c[(d1, d2, w)] for w in range(3)) for d2, d1 in ((0, 0), (0, 1), (1, 0), (1, 1))]
    bad4 += 0 if o == [F(1, 4) + cc / 8, F(1, 4), F(1, 4) - cc / 8, F(1, 4)] else 1
say("  %d rational f; the whole pair on way %d of 0, 1, 2 (the ways 1, 4, 16); unequal: %d" % (len(fs), whole, bad3))
say("  e.g. f = 1/2: %s" % ", ".join(str(x) for x in (F(1, 2) / (1 + F(1, 4)), F(1, 4), F(1, 8) / (1 + F(1, 4)),
                                                         F(1, 4))))
verdict("X3", bad3 == 0, "the heat 1/(1 + f^2) where the pair arrives whole, a half each where it does not")

# ---------------------------------------------------------------------------------------------------------- X4
say("\nX4  what a wrong pivot costs")
bad4b = 0
for f in fs:
    if f == 0:
        continue
    # the first digit 1: its right pivot is -i; off by f
    piv = gmul((F(0), F(-1)), ((1 - f * f) / (1 + f * f), -2 * f / (1 + f * f)))
    c = circuit(pivot1=piv)
    o = [sum(c[(d1, d2, w)] for w in range(3)) for d2, d1 in ((0, 0), (0, 1), (1, 0), (1, 1))]
    ss = 2 * f / (1 + f * f)
    ok = (o[0] == F(3, 8) and o[2] == F(1, 8) and {o[1], o[3]} == {F(1, 4) + ss / 8, F(1, 4) - ss / 8})
    bad4b += 0 if ok else 1
say("  the first digit 0, its pivot off by f: 00 and 10 are 1/4 +- (1/8)(1 - f^2)/(1 + f^2); unequal: %d" % bad4)
say("  the first digit 1, its pivot off by f: 01 and 11 are 1/4 +- (1/8) 2f/(1 + f^2); unequal: %d" % bad4b)
# the sixteen pivots a sixteenth of a turn apart: the pair of an eighth of a half turn, by roots
c8 = math.sqrt(2 + math.sqrt(2)) / 2
s8 = math.sqrt(2 - math.sqrt(2)) / 2
pairs = [(1.0, 0.0)]
for j in range(1, 16):
    pairs.append(compose(pairs[-1], (c8, s8)))
m9 = sum(p[0] for p in pairs[:9]) / 9
m8 = sum(p[0] for p in pairs[:8]) / 8
say("  nine pivots, home to the horizon: 00 = %.15f, 10 = %.15f" % (0.25 + m9 / 8, 0.25 - m9 / 8))
say("  eight, the horizon left out:      00 = %.15f, 10 = %.15f (17/64 = %.6f, 15/64 = %.6f)" % (
    0.25 + m8 / 8, 0.25 - m8 / 8, 17 / 64, 15 / 64))
short = 2 + sum(float(x) * math.log2(float(x)) for x in outs)        # the writer's count of bits
say("  the two digits at the right pivots are %.4f bits short of two" % short)
verdict("X4", bad4 == 0 and bad4b == 0 and abs(m9) < 1e-12 and abs(0.25 + m8 / 8 - 17 / 64) < 1e-12
        and abs(0.25 - m8 / 8 - 15 / 64) < 1e-12 and abs(short - 0.0944) < 0.0001)

# added after the figure was read (the plan's Runs, faults): its settings are a fourteenth of a turn apart
lo, hi = 0.9, 0.91                                   # cos(pi/7) is the root of 8x^3 - 4x^2 - 4x + 1 there
for _ in range(200):
    mid = (lo + hi) / 2
    if 8 * mid ** 3 - 4 * mid ** 2 - 4 * mid + 1 > 0:
        hi = mid
    else:
        lo = mid
c7 = (lo + hi) / 2
s7 = math.sqrt(1 - c7 * c7)
p7 = [(1.0, 0.0)]
for j in range(1, 16):
    p7.append(compose(p7[-1], (c7, s7)))
m7 = sum(p[0] for p in p7[:8]) / 8
say("  (not in the plan) the figure's eight pivots, a fourteenth of a turn apart, home and the horizon both in:")
say("  00 = %.15f, 10 = %.15f; the pair composed fourteen times is (%.12f, %.1e)" % (
    0.25 + m7 / 8, 0.25 - m7 / 8, compose(p7[13], (c7, s7))[0], compose(p7[13], (c7, s7))[1]))

# ---------------------------------------------------------------------------------------------------------- X5
say("\nX5  on edges, eight slots (HND's X1): paints at quarters and at halves of a turn")
bad5 = 0
for name, edges in (("quarters", [0, 2, 4, 6]), ("halves", [0, 4])):
    kept_all = []
    for m in edges:
        kept, bit, certain = 0, 1, True
        for p in (4, 2, 1):                           # the passes, halved; the digits last first
            t = (p * (m - kept)) % 8                  # the turn read, in eighths, the pivot moved by the digits kept
            if t == 0:
                d = 0
            elif t == 4:
                d = 1
            else:
                certain, d = False, 0
            kept += d * bit
            bit *= 2
        bad5 += 0 if (certain and kept == m) else 1
        kept_all.append(kept)
    say("  %s: every read at home or the horizon; outputs %s, each kept in 1/%d" % (name, kept_all, len(edges)))
verdict("X5", bad5 == 0)

say("\nThe exact part: %s." % ("nothing killed" if OK else "KILLED somewhere"))
