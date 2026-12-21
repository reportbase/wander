"""MEM bands (R1668): the spread of each statistic across whole samples simulated from the stated model, run before
any stage of three or more members is drawn. The model for one pair's share s = b/a is the half-Cauchy, drawn here
the writer's way, s = tan(u·π/2) with u even on (0, 1): a route that shares no code with the members' draws."""
import numpy as np, json, sys
KS = [2, 4, 8, 16, 64]
def edges(K):
    # K slots of equal weight from the map alone: halve the slope from the nexus until one step is 1/K of the whole,
    # then step out from home by tangent addition. No angle, no π.
    t, q = 1.0, K
    while q > 2: t = (np.sqrt(1 + t * t) - 1) / t; q //= 2
    e, out = 0.0, []
    for _ in range(K - 1): e = (e + t) / (1 - e * t); out.append(e)
    return np.array(out)
def stat(s, K):
    c = np.bincount(np.searchsorted(edges(K), s), minlength=K) / len(s)
    return float(np.max(np.abs(c * K - 1)))
def run(N, M, seed):
    rng = np.random.default_rng(seed)
    S = {K: [] for K in KS}; med = []
    for _ in range(M):
        s = np.tan(rng.random(N) * np.pi / 2)
        for K in KS: S[K].append(stat(s, K))
        med.append(abs(float(np.median(s)) - 1))
    return {('K%d' % K): max(S[K]) for K in KS} | {'median': max(med)}
if __name__ == '__main__':
    N, M = 1_000_000, 200
    out = {'whole': run(N, M, 1), 'third': run(N // 3, M, 2), 'N': N, 'M': M}
    json.dump(out, sys.stdout, indent=1)
