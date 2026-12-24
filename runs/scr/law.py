"""SCR: how far a superconducting ring keeps its count of turns, worked from the law before the answers are opened.
A ring holds a whole number of turns of phase. It loses one only where a stretch of wire a coherence length long fails
all at once, at the cost dF = 0.83 kTc (Rq L / Rn xi0) (1 - t)^(3/2) (Tinkham and Lau 2002; Rq = h/4e^2 = 6453 ohm),
less by (1 - j/jc)^(5/4) where a current runs. It moves within the wait where dF/kT is under ln(attempts x wait).
d is how far the count stands from the flux, in turns. dc = R/(3^(1/2) xi) is where it fails with no shaking at all.
keeps(...) gives d*, where it moves within the wait. A count is told by the flux alone, a point, where d* is under 1/2."""
import math
H, K, RQ = 1.0546e-34, 1.3807e-23, 6453.2
def ends(R, xi0, t): return R/(math.sqrt(3)*xi0)*math.sqrt(1-t)              # dc, lengths in the same unit
def cost(perR, xi0, t): return .83*RQ/(perR*xi0)*(1-t)**1.5/t                # dF/kT; perR ohm a unit length
def attempts(R, xi0, Tc, t, wait, b):
    tau = math.pi*H/(8*K*Tc*(1-t)); return math.log(max(math.e, 2*math.pi*R/xi0*math.sqrt(1-t)*math.sqrt(max(b, 1))/tau*wait))
def keeps(R, xi0, perR, Tc, t, wait):
    dc, b = ends(R, xi0, t), cost(perR, xi0, t); a = attempts(R, xi0, Tc, t, wait, b)
    if b <= a: return 0.0, dc
    jj = 1-(a/b)**.8; lo, hi = 0.0, 1.0
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if m*(3-m*m)/2 < jj else (lo, m)
    return lo*dc, dc
def closes(R, xi0, perR, Tc, wait):                                          # the t at which the band closes to a point
    lo, hi = .02, .999999
    if keeps(R, xi0, perR, Tc, lo, wait)[0] < .5: return None
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if keeps(R, xi0, perR, Tc, m, wait)[0] >= .5 else (lo, m)
    why = 'ends' if ends(R, xi0, lo) < .55 else 'wait'
    return lo, why
if __name__ == '__main__':
    print('a made-up aluminium ring, R 1 um, xi0 0.1 um, Tc 1.2 K, ohm a um against where the band closes (t, which way):')
    for r in (.5, 2, 8, 32, 128, 512): print(' ', r, closes(1, .1, r, 1.2, 1), 'd*, dc at t = .5:', tuple(round(x, 1) for x in keeps(1, .1, r, 1.2, .5, 1)))
    print('the same at 8 ohm a um, waits of 1 us, 1 ms, 1 s, 1000 s:', [round(closes(1, .1, 8, 1.2, w)[0], 4) for w in (1e-6, 1e-3, 1, 1e3)])
