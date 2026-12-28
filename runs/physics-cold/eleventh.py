"""The figures and points of the cold reading of the physics paper's section 9, worked again (plans/physics-cold-11.md)."""
import numpy as np
from scipy import integrate, optimize
rng = np.random.default_rng(20261228)
def head(k, t): print(f"\n[{k}] {t}")
q = lambda x: np.quantile(np.abs(x), [.25, .5, .75]).round(4)
n = 1_000_000

head(1, "two independent centred channels of one spread: the quartiles of |ratio| (the turn's .4142, 1, 2.4142)")
for name, d in (("normal", lambda: rng.normal(size=n)), ("uniform", lambda: rng.uniform(-1, 1, n)), ("Laplace", lambda: rng.laplace(size=n)), ("sines", lambda: np.cos(rng.uniform(0, 2*np.pi, n)))):
    print(f"  {name:8s}", q(d()/d()))

head(2, "a shared part of correlation rho moves the angle's distance from uniform by")
u = lambda a: np.abs(np.sort(a)/np.pi + .5 - (np.arange(len(a))+.5)/len(a)).max()
for rho in (.002, .005, .01, .02):                                             # exact: the ratio is a Cauchy at rho + i sqrt(1 - rho^2)
    s = np.tan(np.linspace(-np.pi/2, np.pi/2, 200001)[1:-1]); F = .5+np.arctan((s-rho)/np.sqrt(1-rho*rho))/np.pi
    print(f"  rho {rho}: {np.abs(F-(.5+np.arctan(s)/np.pi)).max():.5f}")
print(f"  1.36/sqrt(N) at N = 2^21: {1.36/2**10.5:.5f}, for independent samples")

head(3, "white noise kept in the tide's band, .024 cycles a day wide, a year of hours, 30 days off each end")
N = 8760; f = np.fft.rfftfreq(N, 1/24); f0 = 1.9322736; keep = np.abs(f-f0) <= .012; S = []; K = []; D = []; Z = []
for _ in range(600):
    c = np.zeros(len(f), complex); c[keep] = rng.normal(size=keep.sum())+1j*rng.normal(size=keep.sum())
    eta = np.fft.irfft(c, N)[720:-720]; rate = np.fft.irfft(c*1j*2*np.pi*f, N)[720:-720]/(2*np.pi*f0); r = rate/eta
    S.append(np.quantile(r, [.25, .5, .75])); D.append(u(np.arctan(r))); K.append(np.mean((eta-eta.mean())**4)/eta.var()**2-3); Z.append((eta[1:]*eta[:-1] < 0).sum())
S = np.array(S); print("  bins kept", keep.sum(), "; quartiles, middle of 600 years:", np.median(S, 0).round(4), "; 5% to 95% of the first:", np.quantile(S[:, 0], [.05, .95]).round(3))
print("  distance from the even turn, middle and 5%:", np.quantile(D, [.5, .05]).round(4), "; excess kurtosis, least:", round(min(K), 3), "(a sine's -1.5); share of years at or under the tides' .0015:", np.mean(np.array(D) <= .0015).round(3), "; crossings, 5% to 95%:", np.quantile(Z, [.05, .95]))

head(4, "the pole: turns in the days kept"); 
for d in (9496, 9496-730): print(f"  {d} days at .843 a year: {d/365.25*.843:.1f} turns")
print("  days with 433 a turn:", round(9496/433, 1), round(8766/433, 1))

head(5, "the buckets' law |cos a / cos b|, exactly")
F = lambda x: integrate.quad(lambda b: 1-2/np.pi*np.arccos(min(1, x*np.cos(b))), 0, np.pi/2, points=[np.arccos(min(1, 1/x))] if x > 1 else None, limit=200)[0]*2/np.pi
print("  quartiles", [round(optimize.brentq(lambda x: F(x)-p, .01, 60), 5) for p in (.25, .5, .75)])

head(6, "the chord's even slots on the turn's paint, in bits lost as K grows")
p = lambda x: 2/np.pi/(x*x+(1-x)**2); print("  limit", round(integrate.quad(lambda x: p(x)*np.log2(p(x)), 0, 1)[0], 5))
for K in (2, 8, 64): e = np.linspace(0, 1, K+1); m = np.array([integrate.quad(p, a, b)[0] for a, b in zip(e, e[1:])]); print(f"  K {K}: {np.log2(K)+(m*np.log2(m)).sum():.5f}")

head(7, "second moments E cos 4t of four weights the exchange keeps, t the angle of |s|")
c4 = lambda s: np.cos(4*np.arctan(s))
for name, d in (("turn", lambda s: 2/np.pi/(1+s*s)), ("Bayes-Laplace", lambda s: 1/(1+s)**2), ("posit's Pareto", lambda s: .5/max(1, s)**2)):
    print(f"  {name}: {integrate.quad(lambda s: c4(s)*d(s), 0, 1)[0]+integrate.quad(lambda s: c4(s)*d(s), 1, np.inf)[0]:+.5f}")
print("  pi - 3 =", round(np.pi-3, 5))

head(8, "the median and the mean of ln s under the turn's weight, efficiency")
x = lambda t: 1/np.pi/np.cosh(t); v = integrate.quad(lambda t: t*t*x(t), -60, 60)[0]; I = integrate.quad(lambda t: np.tanh(t)**2*x(t), -60, 60)[0]
print(f"  mean {1/(I*v):.4f}, median {4*x(0)**2/I:.4f}, 8/pi^2 {8/np.pi**2:.4f}")

head(9, "the plane's rings: edges of equal area, and the near square")
for K in (4, 8): j = 3; h = 1-j/K; print(f"  K {K}, j {j}: tan^2 {1/h**2-1:.5f}, rule {(2*K*j-j*j)/(K-j)**2:.5f}")
print("  near square 1/3 :", round(2/np.pi*np.arcsin(.5), 5), "; near disc 1 - 1/sqrt 2 :", round(1-2**-.5, 5))

head(10, "a tangent sum of positive slopes, plain, and wrapped at the horizon (s below 0 to -1/s) as CNS has it")
s = np.exp(rng.normal(0, 1, n)); W = lambda s: (1+1j*s)/(1-1j*s); a, b = s[::2], s[1::2]; t = (a+b)/(1-a*b); m = lambda z: abs(z.mean())
print(f"  one slope: |E w| {m(W(s)):.4f}, |E w^2| {m(W(s)**2):.4f}")
print(f"  a sum of two: plain, |E w| {m(W(t)):.4f} against {m(W(s))**2:.4f}; wrapped, |E w^2| {m(W(np.where(t < 0, -1/t, t))**2):.4f} against {m(W(s)**2)**2:.4f}")

head(11, "a ratio of two totals of m squares each, normal: quartiles (the sum share's 1/3 and 3)")
from scipy.stats import f as Fd
for m in (1, 2, 4, 8): print(f"  m {m}: {Fd.ppf(.25, m, m):.4f}, {Fd.ppf(.75, m, m):.4f}")

head(12, "Boole's x - 1/x and s/(1 - s^2): the density each keeps, summed over the two places that go to y")
for y in (.3, 2., -5.):
    x = (y+np.array([1, -1])*np.sqrt(y*y+4))/2; s = (-1+np.array([1, -1])*np.sqrt(1+4*y*y))/(2*y)
    J = lambda s: (1+s*s)/(1-s*s)**2
    print(f"  y {y}: x - 1/x on dx {(1/(1+1/x**2)).sum():.6f} (1), on dx/x^2 {(1/x**2/(1+1/x**2)).sum():.6f} (would be {1/y**2:.6f}); s/(1 - s^2) on ds/s^2 {(1/s**2/J(s)).sum():.6f} ({1/y**2:.6f})")
print("  a scale falling as n^(-1/2) from n = 10 to 50 falls to", round(5**-.5, 3), "; the runs' .46 to .50 are that ratio")

head(13, "slopes read by CBU:"); print("  2,080,768 + 597,661 =", 2080768+597661, "; the paper has 2,680,429")

head(14, "PQU: share of sources under three errors"); print(" ", round(918984/1032689, 3))
