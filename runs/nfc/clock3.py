"""NFC run 3 (plans/nfc-plan.md, "Run 3, the rerun"): the q-state clock model again. Exact: a simulation on streams
made for it. Ten heats from 0.85 to 1.15 times 8*pi/q^2; L = 16, 32, 64; four independent chains a point, each settling
10^4 sweeps from the ordered start and measuring 7.5*10^4. Per chain: m_q = <cos(q*Phi)> and s, the root-mean-square
neighbour difference (radians, wrapped). Writes runs/nfc/clock3_q{q}.json. Written before any run-3 output was read."""
import json, sys, time
import numpy as np

q = int(sys.argv[1])
SETTLE, MEASURE, CHAINS = 10_000, 75_000, 4
SIZES = (16, 32, 64)
T0 = 8 * np.pi / q**2
HEATS = [round(T0 * f, 5) for f in np.linspace(0.85, 1.15, 10)]
ang = 2 * np.pi * np.arange(q) / q
costab, sintab = np.cos(ang), np.sin(ang)
dwrap = np.where(ang > np.pi, ang - 2 * np.pi, ang)


def chain(L, T, seed):
    rng = np.random.default_rng(seed)
    k = np.zeros((L, L), dtype=np.int64)
    par = (np.add.outer(np.arange(L), np.arange(L)) % 2).astype(bool)
    cq, s2, ns = 0.0, 0.0, 0
    for sweep in range(SETTLE + MEASURE):
        for m in (~par, par):
            nb = (np.roll(k, 1, 0), np.roll(k, -1, 0), np.roll(k, 1, 1), np.roll(k, -1, 1))
            kn = (k + rng.integers(0, 2, size=k.shape) * 2 - 1) % q
            dE = np.zeros(k.shape)
            for n in nb:
                dE -= costab[(kn - n) % q] - costab[(k - n) % q]
            acc = m & (rng.random(k.shape) < np.exp(-np.maximum(dE, 0) / T))
            k = np.where(acc, kn, k)
        if sweep >= SETTLE:
            cq += np.cos(q * np.arctan2(sintab[k].sum(), costab[k].sum()))
            if sweep % 10 == 0:
                d1, d2 = dwrap[(k - np.roll(k, 1, 0)) % q], dwrap[(k - np.roll(k, 1, 1)) % q]
                s2 += 0.5 * ((d1**2).mean() + (d2**2).mean()); ns += 1
    return cq / MEASURE, float(np.sqrt(s2 / ns))


out = dict(q=q, settle=SETTLE, measure=MEASURE, chains=CHAINS, heats=HEATS, sizes=SIZES, points=[])
t0 = time.time()
for i, T in enumerate(HEATS):
    for L in SIZES:
        res = [chain(L, T, seed=10**7 * q + 10**4 * L + 10 * i + c) for c in range(CHAINS)]
        p = dict(L=L, T=T, mq=[r[0] for r in res], s=[r[1] for r in res])
        out['points'].append(p)
        print(f'q={q} T={T:.5f} L={L:3d} mq={np.mean(p["mq"]):+.4f} (chains {" ".join(f"{v:+.3f}" for v in p["mq"])}) '
              f's={np.mean(p["s"]):.4f}  ({time.time() - t0:.0f}s)', flush=True)
json.dump(out, open(f'runs/nfc/clock3_q{q}.json', 'w'), indent=1)
