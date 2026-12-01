# RGZ run 2: G4 at 400 digits. Prediction in plans/rgz-plan.md (Run 2). Run: python3 runs/rgz/rgz2.py
import mpmath as mp
def off_circle(c, a):
    f = lambda t: 1 - 1 / mp.sqrt(1 + (c * mp.cos(t) + mp.sqrt(a * a - c * c * mp.sin(t) ** 2)) ** 2)
    return 2 * mp.quad(f, [0, mp.pi / 4, mp.pi / 2, 3 * mp.pi / 4, mp.pi]) / (2 * mp.pi)
def basis(v):
    s2, s5, s13 = mp.sqrt(2), mp.sqrt(5), mp.sqrt(13)
    return [v, 1, mp.pi, 1 / mp.pi, s2, s5, s13, mp.pi * s2, mp.pi * s5, mp.pi * s13, mp.log(2), mp.log(3), mp.log(5), mp.log(13)]
mp.mp.dps = 430
g = off_circle(mp.mpf(1) / 2, 1)
mp.mp.dps = 410
gcheck = off_circle(mp.mpf(1) / 2, 1)
print('quadrature agreement 430 vs 410 digits:', mp.nstr(abs(g - gcheck), 3))
mp.mp.dps = 400
rel = mp.pslq(basis(g), maxcoeff=10 ** 12, maxsteps=10 ** 7)
print('G4 share', mp.nstr(g, 25), ' relation:', rel)
ok = True
if rel is not None and rel[0] != 0:
    mp.mp.dps = 820; v = off_circle(mp.mpf(1) / 2, 1); res = abs(sum(c * b for c, b in zip(rel, basis(v))))
    print('   residual at 800 digits:', mp.nstr(res, 5)); ok = res > mp.mpf(10) ** -780
print('verdicts:', {'G4': 'not killed' if ok and rel is None else ('not killed (relation spurious)' if ok else 'KILLED')})
