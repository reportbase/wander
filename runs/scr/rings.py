"""SCR: the rings of inputs.md put through law.py, before answers.md is opened. No ring's resistance was measured, so the
cost of one failure is taken from the penetration depth and the coherence length instead, the same law before it is
written in resistances: dF = (8 sqrt2/3)(Bc^2/2 mu0) A xi, Bc = flux quantum/(2 sqrt2 pi lambda xi). J has neither depth
nor thickness: 60 nm and a resistance from its mean free path are put in for it. Waits not given are put in (marked ?).
H's depth of 800 nm is taken with the nominal wire, since the fitted thinner one with it would count its thinness twice.
In a ring not much longer round than xi the end stands a little farther out, ((R/xi)^2 + 1/2)^(1/2)/3^(1/2) (known): given
in brackets, not scored. E and K are left out: the law has no field in the wire's width and no wide rings.
Run: python3 -I runs/scr/rings.py"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import law
PHI, MU, KB = 2.0678e-15, 4e-7*math.pi, 1.3807e-23
def two(x0): return lambda t: x0*math.sqrt((1+t*t)/(1-t*t))
def pen(l0): return lambda t: l0/math.sqrt(1-t**4)
def gl(x0): return lambda t: x0/math.sqrt(1-t)
def table(T, V, Tc):
    def f(t):
        x = t*Tc; i = max(0, min(len(T)-2, sum(a <= x for a in T)-1)); return V[i]+(V[i+1]-V[i])*(x-T[i])/(T[i+1]-T[i])
    return f
FT = [.25, .3, .4, .5, .6, .7, .8, .9, .95, 1, 1.05, 1.1, 1.15, 1.2]
FX = [167, 170, 178, 195, 216, 247, 282, 337, 370, 419, 479, 614, 770, 1066]
FL = [1000/math.sqrt(v) for v in (73.8, 73.4, 72.8, 71, 67.9, 62.6, 55.4, 46.2, 40.9, 35, 28.8, 22.1, 14.7, 6.7)]
# R nm, area nm^2, xi(t), lambda(t), Tc, wait s, temperatures K
RINGS = {
 'A': (288, 65*90, two(205), pen(97), 1.32, 1e3, (.405, .758, .993, 1.073, 1.158, 1.241)),
 'B': (406, 48*90, two(205), pen(95), 1.32, 1e3, (.406, .762, 1.03, 1.133, 1.215, 1.251)),
 'C': (538, 65*90, two(205), pen(95), 1.32, 1e3, (.412, .758, 1.061, 1.158, 1.228, 1.255)),
 'D': (780, 51*90, two(205), pen(98), 1.32, 1e3, (.406, .757, .999, 1.105, 1.169, 1.231, 1.254)),
 'F': (2000, 180*60, table(FT, FX, 1.25), table(FT, FL, 1.25), 1.25, .1, (.25, .5, .8, 1.0, 1.1)),
 'G': (1200, 120*40, two(70), pen(430), 1.53, .1, (1.0, 1.4, 1.47, 1.5)),
 'H': (1970, 90*40, two(80), pen(800), 1.555, .1, (1.2, 1.35, 1.45, 1.48)),
 'I': (1400, 212*45, gl(108), gl(164), 1.163, 10, (.92, 1.01, 1.12)),
 'J': (1000, 250*60, gl(180), None, 1.25, 1e3, (.4,))}
def cost(k, t):
    R, A, xi, lam, Tc = RINGS[k][:5]
    if lam is None: return law.cost(4.5e-16/25e-9/(250*60e-18)*1e-9, 180, t)   # ohm a nm: rho l = 4.5e-16 ohm m^2, l 25 nm
    x, l = xi(t)*1e-9, lam(t)*1e-9; B = PHI/(2*math.sqrt(2)*math.pi*l*x)
    return 8*math.sqrt(2)/3*B*B/2/MU*A*1e-18*x/(KB*t*Tc)
def keeps(k, t, wait=None):
    R, A, xi, lam, Tc, w = RINGS[k][:6]; w = wait or w; dc = R/math.sqrt(3)/xi(t); b = cost(k, t)
    tau = math.pi*law.H/(8*KB*Tc*(1-t)); a = math.log(max(math.e, 2*math.pi*R/xi(t)*math.sqrt(max(b, 1))/tau*w))
    if b <= a: return 0.0, dc, b, a
    jj = 1-(a/b)**.8; lo, hi = 0.0, 1.0
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if m*(3-m*m)/2 < jj else (lo, m)
    return lo*dc, dc, b, a
def closes(k, i=0, wait=None):           # t where d* (i = 0) or dc (i = 1) falls under a half
    lo, hi = .1, .99999
    if keeps(k, lo, wait)[i] < .5: return 0.0
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if keeps(k, m, wait)[i] >= .5 else (lo, m)
    return lo
if __name__ == '__main__':
    print('ring: T where the band closes (K), 1 - t; the same from the ends alone; b at t = .9')
    for k in RINGS: Tc = RINGS[k][4]; t, u = closes(k), closes(k, 1); print(f'  {k}: {t*Tc:.3f} K, {1-t:.4f}; ends {u*Tc:.3f} K, {1-u:.4f}; b {cost(k, .9):.0f}')
    print('ring, T: d*, dc, failure cost over warmth, ln(attempts x wait)')
    for k in RINGS:
        for T in RINGS[k][6]: d, c, b, a = keeps(k, T/RINGS[k][4]); g = math.sqrt(1+1/6/c/c); print(f'  {k} {T:.3f}: {d:.2f} ({d*g:.2f}), {c:.2f} ({c*g:.2f}), {b:.0f}, {a:.0f}')
    print('scored apart, H with the fitted thinner wire, 583 nm^2:', end=' '); RINGS['H'] = (1970, 583) + RINGS['H'][2:]
    print('closes', round(closes('H')*1.555, 3), 'K; d*', [round(keeps('H', T/1.555)[0], 2) for T in RINGS['H'][6]]); RINGS['H'] = (1970, 3600) + RINGS['H'][2:]
    print('a wait ten thousand times longer moves the closing T by (K):', {k: round((closes(k, 0, 1e4*RINGS[k][5])-closes(k))*RINGS[k][4], 4) for k in RINGS})
