"""TSH: the heat of the best Bell settings (plans/tsh-plan.md). Run from the repository root: python3 runs/tsh/tsh.py

The family of best CHSH settings, in the singular frames (Alice's c1, c2; Bob's v1, v2; O maps one to the other, so a
pair is read as two directions in one plane): u = (cos psi, sin psi), u' = (-sin psi, cos psi); a ∥ (t1 cos psi,
t2 sin psi), a' ∥ (-t1 sin psi, t2 cos psi); tan phi = |Tu'|/|Tu|; b, b' = cos phi u ± sin phi u'."""
import numpy as np
exec(open('runs/tsr/tsr2.py').read().split('# ---- T1')[0])        # corr, optimize, slopes, opart, unit
rng = np.random.default_rng(1557)
OUT, kills = [], []

def say(*a):
    line = ' '.join(str(x) for x in a); OUT.append(line); print(line)

def check(name, ok, detail):
    say(f'{name}: {"not killed" if ok else "KILLED"} {detail}')
    if not ok: kills.append(name)

def family_lns(t1, t2, n=10000):
    psi = (np.arange(n) + 0.5) / n * np.pi
    c, s = np.cos(psi), np.sin(psi)
    a = np.stack([t1 * c, t2 * s], 1); a2 = np.stack([-t1 * s, t2 * c], 1)
    u = np.stack([c, s], 1); w = np.stack([-s, c], 1)
    phi = np.arctan2(np.linalg.norm(a2, axis=1), np.linalg.norm(a, axis=1))
    b = np.cos(phi)[:, None] * u + np.sin(phi)[:, None] * w
    b2 = np.cos(phi)[:, None] * u - np.sin(phi)[:, None] * w
    S = 2 * np.cos(phi) * np.linalg.norm(a, axis=1) + 2 * np.sin(phi) * np.linalg.norm(a2, axis=1)   # |Tu| = |a|, |Tu'| = |a'|
    out = []
    for p in (a, a2):
        for q in (b, b2):
            dot = np.einsum('ij,ij->i', p, q); cr = p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0]
            out.append(np.log(np.abs(cr) / np.abs(dot)))
    return np.concatenate(out), S

def heat_stats(lns):
    med = np.median(lns)
    edges = np.arange(-6, 6 + 1e-9, 0.05) - 0.025                  # a bin centred on ln s = 0
    h, e = np.histogram(lns, edges)
    k = np.argmax(h)
    centre = (e[k] + e[k + 1]) / 2
    return med, centre, h

def target(t1, t2): return 2 * np.sqrt(t1 ** 2 + t2 ** 2)

# ---- H1 ----------------------------------------------------------------------------------------------------------------
lns, S = family_lns(1.0, 1.0)
lnsw, Sw = family_lns(0.5, 0.5)
check('H1', np.max(np.abs(lns)) < 1e-12 and np.max(np.abs(lnsw)) < 1e-12 and np.allclose(S, target(1, 1)),
      f'(t1 = t2: every pair at ln s = 0, worst {max(np.max(np.abs(lns)), np.max(np.abs(lnsw))):.1e}; S = 2sqrt2 along the '
      f'family: {np.allclose(S, target(1, 1))})')

# ---- H2 ----------------------------------------------------------------------------------------------------------------
rows, ok2, meds, peaks, Sbad = [], True, [], [], 0
states = []
for s2 in (4 / 5, 3 / 5, 5 / 13, 12 / 13):
    states.append(('sin2a=%.4f' % s2, 1.0, s2))
for k in range(200):
    rank = 1 + k % 4
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    rho = G @ G.conj().T; rho /= np.trace(rho)
    sv = np.linalg.svd(corr(rho), compute_uv=False)
    states.append((f'random {k}', sv[0], sv[1]))
for name, t1, t2 in states:
    lns, S = family_lns(t1, t2)
    Sbad += not np.allclose(S, target(t1, t2), atol=1e-12)
    med, centre, h = heat_stats(lns)
    meds.append(med); peaks.append(centre)
    good = abs(med) < 1e-3 and abs(centre) < 1e-9
    ok2 &= good
    if name.startswith('sin2a') or not good:
        rows.append(f'{name} t2/t1={t2 / t1:.4f}: median ln s {med:+.2e}, densest bin at {centre:+.3f}')
check('H2', ok2 and Sbad == 0,
      f'(204 states; family S = Horodecki everywhere: {Sbad == 0}; worst |median ln s| {np.max(np.abs(meds)):.1e}; '
      f'densest bin off the corner at {sum(abs(c) > 1e-9 for c in peaks)} states; ' + '; '.join(rows[:12]) + ')')

# ---- H3 ----------------------------------------------------------------------------------------------------------------
rows, ok3 = [], True
for s2 in (4 / 5, 3 / 5, 5 / 13, 12 / 13):
    al = np.arctan2(1 - np.sqrt(1 - s2 * s2), s2)               # tan alpha from sin 2 alpha (alpha < pi/4)
    psi = np.array([np.cos(al), 0, 0, np.sin(al)], complex)
    T = corr(np.outer(psi, psi.conj()))
    best, sols = optimize(T, 2000)
    good_sols = [v for S, v in sols if S > target(1, s2) - 1e-9]
    lns = np.log(np.array([x for v in good_sols for row in slopes(v, T) for x in row]))
    med = np.median(lns)
    ok3 &= abs(med) < 0.05
    rows.append(f'sin2a={s2:.4f}: {len(good_sols)} landings, median ln s {med:+.3f}, quartiles '
                f'{np.percentile(lns, 25):+.3f} {np.percentile(lns, 75):+.3f}')
check('H3', ok3, '(' + '; '.join(rows) + ')')

# ---- C -----------------------------------------------------------------------------------------------------------------
x = rng.normal(size=(100000, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
y = rng.normal(size=(100000, 3)); y /= np.linalg.norm(y, axis=1)[:, None]
lc = np.log(np.linalg.norm(np.cross(x, y), axis=1) / np.abs(np.einsum('ij,ij->i', x, y)))
check('C', abs(np.median(lc) - np.log(np.sqrt(3))) < 0.01,
      f'(10^5 random pairs: median ln s {np.median(lc):.4f} against ln sqrt3 = {np.log(np.sqrt(3)):.4f})')

say('killed:', kills if kills else 'none')
open('runs/tsh/tsh-out.txt', 'w').write('\n'.join(OUT) + '\n')
