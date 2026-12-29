"""R1958's case in §15a, "What a hold costs": a home drawn by a push ab/(a^2 + b^2) and stopped by a hold h.
Written after the reading (29 Dec 2026), to check it: that the count of places the hold cannot tell apart is
2K with K about (pi/2) times the greatest push over the hold, and that each is an equal share of the Cauchy
wherever home stands, though the push and the hold have no Cauchy in them (a needle's torque goes as the sine of
its turn, and u = b/a is the slope of half that turn).
Run: python3 -I runs/r1958-hold/check.py   (standard library only)"""
import math

FMAX = 0.5   # push u/(1 + u^2) = sin(2d)/2, d the half turn from home to the thing; greatest at d = pi/4


def zone(h):
    """Half-width, in the half turn, of where home rests short of the thing: the push falls to the hold."""
    return 0.5 * math.asin(h / FMAX)


def main():
    print('[1] Places the hold cannot tell apart, counted right round (slopes run over a half turn), against (pi/2) Fmax/h:')
    for r in (0.1, 0.02, 0.004):
        k = math.pi / (2 * zone(r * FMAX)) / 2
        print(f'    hold/greatest push = {r}: K = {k:.3f}; (pi/2)/{r} = {math.pi / 2 / r:.3f}')
    print('[2] The zone at a hold of a tenth of the greatest push, at four homes: its width in t = b/a, and its share of the Cauchy')
    d0 = zone(0.1 * FMAX)
    for t in (0.0, 0.423, 1.965, -3.602):
        ph = math.atan(t); lo, hi = math.tan(ph - d0), math.tan(ph + d0)
        print(f'    home at t = {t:+.3f}: width {hi - lo:.3f}, share {(math.atan(hi) - math.atan(lo)) / math.pi:.5f}')


if __name__ == '__main__':
    main()
