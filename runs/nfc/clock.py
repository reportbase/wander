"""NFC run 2 (plans/nfc-plan.md): the q-state clock model, made magnets. Exact: a simulation on streams made for it.

Square lattice, periodic edges, stiffness J = 1, checkerboard Metropolis, each proposal a step of one place either way.
For one q (the argument) at L = 16, 32, 64 and twelve heats round 8*pi/q^2: m_q = <cos(q*Phi)>, Phi the direction of the
whole sheet, and s, the root-mean-square neighbour difference in radians, wrapped to (-pi, pi]. Each measured stretch is
also kept in two halves. Writes runs/nfc/clock_q{q}.json.
"""
import json, sys, time
import numpy as np

q = int(sys.argv[1])
SETTLE, MEASURE = 20_000, 100_000
SIZES = (16, 32, 64)
T0 = 8 * np.pi / q**2
HEATS = [round(T0 * f, 4) for f in np.linspace(0.6, 1.4, 12)]
ang = 2 * np.pi * np.arange(q) / q
costab = np.cos(ang)                       # cos of a difference of k places
dwrap = np.where(ang > np.pi, ang - 2 * np.pi, ang)   # a difference of k places, wrapped, in radians


def run(L, T, seed):
    rng = np.random.default_rng(seed)
    k = np.zeros((L, L), dtype=np.int64)
    par = (np.add.outer(np.arange(L), np.arange(L)) % 2).astype(bool)
    masks = (~par, par)
    cq, cq_half, s2 = 0.0, [0.0, 0.0], 0.0
    ns = 0
    for sweep in range(SETTLE + MEASURE):
        for m in masks:
            nb = (np.roll(k, 1, 0), np.roll(k, -1, 0), np.roll(k, 1, 1), np.roll(k, -1, 1))
            step = rng.integers(0, 2, size=k.shape) * 2 - 1
            kn = (k + step) % q
            dE = np.zeros(k.shape)
            for n in nb:
                dE -= costab[(kn - n) % q] - costab[(k - n) % q]
            acc = m & (rng.random(k.shape) < np.exp(-np.maximum(dE, 0) / T))
            k = np.where(acc, kn, k)
        if sweep >= SETTLE:
            c, s = costab[k].sum(), np.sin(ang)[k].sum()
            v = np.cos(q * np.arctan2(s, c))
            cq += v
            cq_half[(sweep - SETTLE) * 2 // MEASURE] += v
            if sweep % 10 == 0:
                d1, d2 = dwrap[(k - np.roll(k, 1, 0)) % q], dwrap[(k - np.roll(k, 1, 1)) % q]
                s2 += 0.5 * ((d1**2).mean() + (d2**2).mean()); ns += 1
    return dict(mq=cq / MEASURE, mq_halves=[h / (MEASURE / 2) for h in cq_half], s=float(np.sqrt(s2 / ns)))


out = dict(q=q, settle=SETTLE, measure=MEASURE, heats=HEATS, sizes=SIZES, points=[])
t0 = time.time()
for i, T in enumerate(HEATS):
    for L in SIZES:
        r = run(L, T, seed=100_000 * q + 1000 * L + i)
        r.update(L=L, T=T)
        out['points'].append(r)
        print(f'q={q} T={T:.4f} L={L:3d} mq={r["mq"]:+.4f} halves={r["mq_halves"][0]:+.3f},{r["mq_halves"][1]:+.3f} '
              f's={r["s"]:.4f}  ({time.time() - t0:.0f}s)', flush=True)
json.dump(out, open(f'runs/nfc/clock_q{q}.json', 'w'), indent=1)
