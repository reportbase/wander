"""Equal-width boxes on the Cauchy: the gap inside, the gap past the last box, and the count (plans/box-count.md).

Written before the run. Floats only; every integral is exact through the arctangent."""
import math
import sys

PI = math.pi


def F(t):
    """The Cauchy's weight from home to t: arctan(t)/pi."""
    return math.atan(t) / PI


def f(t):
    return 1 / (PI * (1 + t * t))


def box_gap(j, w):
    """Weight between box j's flat top, f at its middle, and the curve, exact."""
    c = j * w
    a, b = c - w / 2, c + w / 2
    h = f(c)
    if j == 0:
        return h * w - (F(b) - F(a))
    # f crosses h once in the box, at its middle
    left = (F(c) - F(a)) - h * (c - a)
    right = (F(b) - F(c)) - h * (b - c)
    return abs(left) + abs(right)


def inside(w, n):
    """Gap inside the 2n + 1 boxes centred at home."""
    return box_gap(0, w) + 2 * math.fsum(box_gap(j, w) for j in range(1, n + 1))


def floor(w, reach=1e4):
    """Gap inside every box out to the given reach in thumbs: what no count of boxes of width w goes under."""
    return inside(w, int(reach / w))


def tail(w, n):
    """Weight past the last of 2n + 1 boxes, both sides."""
    return 1 - 2 * F((n + 0.5) * w)


def gap(w, n):
    return inside(w, n) + tail(w, n)


def best_width(n):
    ws = [10 ** (-3 + 4 * i / 2000) for i in range(2001)]
    i = min(range(len(ws)), key=lambda k: gap(ws[k], n))
    lo, hi = ws[max(i - 1, 0)], ws[min(i + 1, len(ws) - 1)]
    g = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
        if gap(x1, n) < gap(x2, n):
            hi = x2
        else:
            lo = x1
    w = (lo + hi) / 2
    return w, gap(w, n)


def main():
    out = []
    ok = {}
    out.append("P1. Gap inside every box of width w, over w, against 1/(2 pi) = %.6f" % (1 / (2 * PI)))
    prev, p1 = None, True
    for w in (0.1, 0.05, 0.02):
        r = floor(w) / w
        off = abs(r * 2 * PI - 1)
        out.append("  w = %-5g  gap/w = %.6f  off by %.3f%%" % (w, r, 100 * off))
        p1 &= off < 0.02 and (prev is None or off <= prev)
        prev = off
    ok["P1"] = p1
    out.append("P2. Best width w* and the gap left E*, times sqrt(N), against 2 sqrt 2 = %.4f and 2 sqrt 2/pi = %.4f"
               % (2 * math.sqrt(2), 2 * math.sqrt(2) / PI))
    p2 = True
    for N in (41, 81, 161, 321, 641):
        w, e = best_width((N - 1) // 2)
        a, b = w * math.sqrt(N), e * math.sqrt(N)
        da, db = abs(a / (2 * math.sqrt(2)) - 1), abs(b / (2 * math.sqrt(2) / PI) - 1)
        out.append("  N = %-4d w* = %.4f  w* sqrt N = %.4f (%.2f%%)  E* = %.5f  E* sqrt N = %.4f (%.2f%%)"
                   % (N, w, a, 100 * da, e, b, 100 * db))
        p2 &= da < 0.03 and db < 0.03
    ok["P2"] = p2
    out.append("P3. Boxes of width delta/A: the first odd N whose tail is no more than the floor, against 8 (A/delta)^2")
    p3 = True
    for r in (2, 4, 8, 16, 32):
        w = 1 / r
        fl = floor(w)
        n = 0
        while tail(w, n) > fl:
            n += 1
        N = 2 * n + 1
        off = abs(N / (8 * r * r) - 1)
        out.append("  A/delta = %-3d floor = %.5f  N = %-6d 8 (A/delta)^2 = %-6d off by %.2f%%  gap left %.5f, delta/(pi A) = %.5f"
                   % (r, fl, N, 8 * r * r, 100 * off, inside(w, n) + tail(w, n), 1 / (PI * r)))
        p3 &= off < 0.05
    ok["P3"] = p3
    out.append("")
    out.append("  ".join("%s %s" % (k, "held" if v else "FAILED") for k, v in ok.items()))
    print("\n".join(out))
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
