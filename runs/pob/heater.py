# Two heaters, left alone: two-heaters.html (plans/claim-demos.md, section 33), for section 4's "Point and band are one thing" (C4.21, C4.24; R1812). 27 December 2026.
# A heater has K bars lit. Each hour it takes n looks at a thermometer the draughts shake (a bell curve, no look hanging on the one before). More than half of them too cold, and a bar goes on; more than half too hot, and one goes off.
# u is how far the room is from the middle of the range that is neither, that range being 1 to either side, and s is the draughts' spread. Worked out from the hour's chances and not drawn. The count is of bars and not of a read's places. No evidence about the world.
from math import erf, sqrt, lgamma, log, exp
import numpy as np
Phi = lambda x: .5*(1 + erf(x/sqrt(2)))
def more_than_half(n, p): return 0. if p <= 0 else min(1., sum(exp(lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) + k*log(p) + (n-k)*log(1-p)) for k in range(n//2+1, n+1)))
def hour(top, wants, g, s, n):
    A = np.zeros((top+1, top+1)); out = []
    for K in range(top+1):
        u = g*(K - wants); on = more_than_half(n, Phi((-1-u)/s)) if K < top else 0.; off = more_than_half(n, Phi((u-1)/s)) if K else 0.
        A[K, K] = 1 - on - off; out.append(on + off)
        if K < top: A[K, K+1] = on
        if K: A[K, K-1] = off
    return A, out
D = lambda p, q=.5: q*log(q/p) + (1-q)*log((1-q)/(1-p))
WAITS = (('a day', 24), ('a month', 730), ('a year', 8766), ('a century', 876600)); SHAKE = (('light', 2/3), ('strong', 1.))
def left(A, a, b, T):
    P = np.linalg.matrix_power(A, T); P = (P + P@A)/2; k = np.arange(len(A)); return (P[b]@k - P[a]@k)/(b - a)
if __name__ == '__main__':
    print('1. Twenty small bars, the room wanting ten, begun with 5 and with 15: what is left of the band')
    for name, s in SHAKE:
        for n in (10, 25, 50, 150):
            A, out = hour(20, 10, .2, s, n); print('   %-6s draughts, %3d looks: ' % (name, n) + ', '.join('%s %.2f' % (w, abs(left(A, 5, 15, T))) for w, T in WAITS) + '; ln T/nD at a century %.2f; the middle count lasts 10^%.1f hours' % (log(876600)/(n*D(Phi(-1/s))), -log(out[10])/log(10)))
    print('2. The wait at which a quarter of the band is left, by its logarithm, for each look an hour more: near a straight line, its slope D two counts off the middle')
    for name, s in SHAKE:
        t = []
        for n in (30, 50, 70, 90, 110):
            A, _ = hour(20, 10, .2, s, n); lo, hi = 0., 60.
            for _ in range(40):
                m = (lo+hi)/2; P = np.linalg.matrix_power(A, max(1, round(exp(min(m, 36))))) if m < 36 else None
                if P is None or (P[15]-P[5])@np.arange(21)/10 < .25: hi = m
                else: lo = m
            t.append(lo)
        print('   %-6s: ' % name + ', '.join('%.1f' % x for x in t) + '; a look more adds ' + ', '.join('%.3f' % ((b-a)/20) for a, b in zip(t, t[1:])) + '; D %.3f' % D(Phi((-1+.4)/s)))
    print('3. Four large bars, the band\'s ends 0.83 of a count apart, begun with none lit and with all four')
    for wants, what in ((2, 'the room wants two'), (2.5, 'it wants two and a half')):
        for n in (10, 25, 50, 150):
            A, out = hour(4, wants, 2.4, 1., n); P = np.linalg.matrix_power(A, 730); print('   %s, %3d looks: after a month at 2 %.4f of the time, at 3 %.4f; a bar goes on or off in %.2g of the hours' % (what, n, (P[0]+P[0]@A)[2]/2, (P[0]+P[0]@A)[3]/2, P[0]@np.array(out)))
