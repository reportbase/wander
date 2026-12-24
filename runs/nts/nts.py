"""NTS: the nexus between two streams (plans/nts-plan.md; predictions committed first, 5a8dfe5).
ln a = c - L/2, ln b = c + L/2; c a walk of step sc (shared), L a walk of step sqrt(2) si (own parts). RTM's moved-pivot
cycle reads the relation u = (2/pi) atan(b/a) and, as the baseline, a against a fixed unit, u_a = (2/pi) atan(a). The law's
depth is n*(sigma(t)) act by act, sigma(t) the step in u, from the streams alone. 4,000,000 acts, the last 2,000,000 settled.
Run: python3 -I runs/nts/nts.py | diff - runs/nts/run1.txt  (several minutes)."""
import numpy as np
ACTS = 4000000; CH = 20000; SEEDS = 5
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
LO, HI = np.sqrt(0.25 - 2 / np.pi ** 2), np.sqrt(1 / 12)
SIS = [1e-4, 1e-5, 1e-6]; SHARE = [10.0, 0.0]
cfg = [(si, k) for si in SIS for k in SHARE]; si = np.repeat([c[0] for c in cfg], SEEDS); sc = np.repeat([c[0] * c[1] for c in cfg], SEEDS)
R = si.size; rng = np.random.default_rng(1)
c = np.zeros(R); L = np.full(R, np.log(3)); half = ACTS // 2
cyc = {k: dict(n=np.zeros(R, np.int64), p=np.full(R, 0.5), d=np.zeros(R), sn=np.zeros(R), law=np.zeros(R),
               srh=np.zeros(R), nh=np.zeros(R), se=np.zeros(R)) for k in 'RA'}
above = np.zeros(R)
sa_step = np.sqrt(sc ** 2 + si ** 2 / 2); sr_step = np.sqrt(2) * si
for c0 in range(0, ACTS, CH):
    zc = rng.standard_normal((CH, R)); zl = rng.standard_normal((CH, R))
    for i in range(CH):
        t = c0 + i; c = c + sc * zc[i]; L = L + sr_step * zl[i]
        la = c - L / 2
        U = {'R': (2 / np.pi) * np.arctan(np.exp(L)), 'A': (2 / np.pi) * np.arctan(np.exp(la))}
        SG = {'R': sr_step / np.cosh(L) / np.pi, 'A': sa_step / np.cosh(la) / np.pi}
        if t >= half: above += U['R'] > 0.5
        for k in 'RA':
            s = cyc[k]; u = U[k]; n = s['n']; n2 = 2.0 ** n; w = 1 / n2
            s2 = np.floor(((u - s['p']) % 1) * 2 * n2); hold = (s2 == 0) | (s2 == 2 * n2 - 1); jn = J(n2)
            if t >= half:
                e2 = circ(u - s['p']) ** 2
                s['sn'] += n; s['law'] += nstar(SG[k]); s['se'] += e2
                s['srh'] += np.where(hold, e2 / w ** 2, 0.0); s['nh'] += hold
            s['d'] = np.where(hold, s['d'] + jn / (1 - jn), np.maximum(s['d'] - 1, 0.0))
            add = hold & (np.rint(s['d']) > n); drop = ~hold
            side = np.where(circ(u - s['p']) >= 0, 1.0, -1.0)
            s['p'] = np.where(add, (s['p'] + side * w / 4) % 1, s['p'])
            s['n'] = n + add - drop
G = lambda x: x.reshape(len(cfg), SEEDS)
M = {k: dict(dep=G(cyc[k]['sn'] / half), law=G(cyc[k]['law'] / half), rh=np.sqrt(G(cyc[k]['srh']).sum(1) / G(cyc[k]['nh']).sum(1)),
             err=np.sqrt(G(cyc[k]['se']).sum(1) / (half * SEEDS))) for k in 'RA'}
print("NTS: the nexus between two streams; R the cycle on the relation b/a, A the same cycle on a against a fixed unit")
print("own step  shared | R depth (seeds)                       mean   law    | A depth (seeds)                       mean   law"
      "    | R - A   law gap | R rms e/w held | R above the nexus")
V = dict(N1=True, N2=True, N3=True, N4=True)
for j, (s_, k_) in enumerate(cfg):
    r, a = M['R'], M['A']; rd, rl, ad, al = r['dep'][j].mean(), r['law'][j].mean(), a['dep'][j].mean(), a['law'][j].mean()
    print(f"{s_:<9.0e} {k_:>4.0f}x  | " + " ".join(f"{x:6.3f}" for x in r['dep'][j]) + f"  {rd:6.3f} {rl:6.3f} | "
          + " ".join(f"{x:6.3f}" for x in a['dep'][j]) + f"  {ad:6.3f} {al:6.3f} | {rd - ad:+.3f}  {rl - al:+.3f}  |"
          f" {r['rh'][j]:.4f}         | {G(above / half)[j].mean():.3f}")
    V['N1'] &= -0.5 <= rd - rl <= 0.25; V['N2'] &= -0.5 <= ad - al <= 0.25
    if k_ > 0: V['N3'] &= (rd > ad) and abs((rd - ad) - (rl - al)) <= 0.75
    V['N4'] &= LO <= r['rh'][j] <= HI
print("record's rms error in u, R: " + ", ".join(f"{x:.2e}" for x in M['R']['err']) + "; A: " + ", ".join(f"{x:.2e}" for x in M['A']['err']))
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
