# ABR stage 1: Brewster on an absorbing material, exact/50 digits. Run from the repo root.
import mpmath as mp, sympy as sp
mp.mp.dps = 50
NS = [mp.mpf(3)/2, mp.mpf(2), mp.mpf(7)/2, mp.mpf(4)]
KS = [mp.mpf(10)**-e for e in (4,3,2,1)] + [mp.mpf('0.3'), mp.mpf(1)]
def w(N, th):
    r = mp.sqrt(N**2 - mp.sin(th)**2)
    return r if mp.im(r) >= 0 else -r
def rp(N, th):
    c = mp.cos(th); W = w(N, th); return (N**2*c - W)/(N**2*c + W)
def rs(N, th):
    c = mp.cos(th); W = w(N, th); return (c - W)/(c + W)
def Rp(N, th): return abs(rp(N, th))**2
def pb(N, n):
    f = lambda th: mp.diff(lambda t: Rp(N, t), th)
    return mp.findroot(f, mp.atan(n))
out = []
P = out.append
# A1: symbolic, R_p as algebraic in t1, n, kappa (no angle)
t, n, k = sp.symbols('t n kappa', positive=True)
N = n*(1 + sp.I*k)
c = 1/sp.sqrt(1+t**2); s = t/sp.sqrt(1+t**2)
W = sp.sqrt(N**2 - s**2)
expr = (N**2*c - W)/(N**2*c + W)
P(f"A1 r_p in (t1, n, kappa): angle-free? {not expr.has(sp.sin, sp.cos, sp.tan, sp.atan)}")
# A2: no zero: solve for real tan^2 = N^2
P(f"A2 tan^2 theta = N^2 has real solution only if kappa=0: N^2 imag part = {sp.simplify(sp.im(sp.expand(N**2)))}")
a2ok = True
for nn in NS:
    for kk in KS:
        Nn = nn*(1+1j*kk); th = pb(Nn, nn)
        if Rp(Nn, th) <= 0: a2ok = False
P(f"A2 R_p,min > 0 at all (n,kappa): {a2ok}")
for nn in NS:
    lead = ((nn**2-1)/(2*nn**2))**2
    leads = ((nn**2+1)/(2*nn**2))**2
    P(f"\nn = {mp.nstr(nn,4)}")
    P(" kappa | Rp_min | A3 ratio | A4 (tan-n)/k^2 | A5 ratio | A6 |t1t2-1|/k")
    for kk in KS:
        Nn = nn*(1+1j*kk); th = pb(Nn, nn); R = Rp(Nn, th)
        t1 = mp.tan(th)
        t2 = t1/mp.sqrt(Nn**2 + (Nn**2-1)*t1**2)
        r3 = R/(lead*kk**2); r4 = (t1-nn)/kk**2
        r5 = R/abs(rs(Nn, th))**2/(leads*kk**2); r6 = abs(t1*t2-1)/kk
        P(f" {mp.nstr(kk,3):>6} | {mp.nstr(R,6):>12} | {mp.nstr(r3,10)} | {mp.nstr(r4,10)} | {mp.nstr(r5,10)} | {mp.nstr(r6,10)}")
print("\n".join(out))
