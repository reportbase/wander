#!/usr/bin/env python3
"""ZNO run 2: Z3 again (plans/zno-plan.md, "Run 2, the prediction").

Run 1's Z3 was killed at the shortest tick, h = 0.001, by 0.0078, with the five longer ticks exact to 1e-16 or better.
At h = 0.001 the cosine's half period is 3,142 wide in energy and the map's peak half a unit: the oscillatory rule's
first panel holds the whole peak and does not resolve it. Here the first half period is integrated in pieces whenever
it is wider than the peak (breakpoints at 1/2, 2, 8, ... times the half-width), and the oscillatory rule is given only
the tail past it. The integral, the six ticks and the band are run 1's.

  python3 runs/zno/zno2.py > runs/zno/run2.txt
"""
import sys, time
import mpmath as mp

mp.mp.dps = 40
T0 = time.time()


def say(*a):
    print(*a)
    sys.stdout.flush()


def survival(h):
    g = mp.mpf(1) / 2
    hm = mp.mpf(h)
    f = lambda E: (g / mp.pi) / (E * E + g * g) * mp.cos(E * hm)
    half = mp.pi / hm
    if half > 4 * g:
        # the first half period, where the cosine does not change sign and the peak sits, in pieces
        pts = [mp.mpf(0)]
        x = g
        while x < half:
            pts.append(x)
            x *= 4
        pts.append(half)
        head = mp.quad(f, pts)
        tail = mp.quadosc(f, [half, mp.inf], omega=hm)
        a = 2 * (head + tail)
        how = "first half period in %d pieces, the tail by the oscillatory rule" % (len(pts) - 1)
    else:
        a = 2 * mp.quadosc(f, [0, mp.inf], omega=hm)
        how = "the oscillatory rule from 0 (the half period is narrower than the peak)"
    return a * a, how


if __name__ == "__main__":
    say("ZNO run 2 (plans/zno-plan.md). mpmath %s, %d digits.\n" % (mp.__version__, mp.mp.dps))
    say("Z3 again. The Cauchy map in energy (half-width 1/2, so Gamma = 1), its transform by direct quadrature.")
    say("   tick h (lifetimes)   P(h) by quadrature          exp(-h)                     rate(h)/Gamma - 1   how")
    worst = mp.mpf(0)
    for h in ("0.001", "0.01", "0.1", "1", "10", "30"):
        P, how = survival(h)
        dev = -mp.log(P) / mp.mpf(h) - 1
        worst = max(worst, abs(dev))
        say("   %-8s             %-26s  %-26s  %-18s  %s" % (h, mp.nstr(P, 20), mp.nstr(mp.e ** (-mp.mpf(h)), 20), mp.nstr(dev, 3), how))
    ok = worst < mp.mpf(10) ** -10
    say("  => Z3 (run 2): %s  (largest |rate/Gamma - 1| = %s)" % ("held" if ok else "KILLED", mp.nstr(worst, 3)))
    say("\nKilled: %s." % ("none" if ok else "Z3 (run 2)"))
    say("(%.0f s)" % (time.time() - T0))
