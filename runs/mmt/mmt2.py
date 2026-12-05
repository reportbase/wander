# MMT run 2 (plans/mmt-plan.md, "Run 2 predictions"): fixed-memory medians on streams that do not hold still.
# Seeded; from the repository's root: python3 runs/mmt/mmt2.py
import json, math, sys
import numpy as np
from numba import njit
sys.path.insert(0, 'runs/mmt')
from mmt import p2_run

CK = np.array([100, 1000, 10000, 100000, 1000000])
K = 256

@njit(cache=True)
def reservoir_run(x, K, checkpoints, seed):
    np.random.seed(seed)
    res = np.empty(K); out = np.empty(len(checkpoints)); ci = 0
    for i in range(len(x)):
        if i < K:
            res[i] = x[i]
        else:
            j = np.random.randint(0, i + 1)
            if j < K:
                res[j] = x[i]
        while ci < len(checkpoints) and i + 1 == checkpoints[ci]:
            m = min(i + 1, K)
            out[ci] = np.median(res[:m]); ci += 1
    return out

def stream(kind, rng, N):
    z = rng.standard_normal(N)
    if kind == 'iid': return z
    if kind == 'drift': return z + 4.0 * np.arange(N) / N
    if kind == 'blocks':
        h = N // 2; return np.concatenate([z[:h] - 2.0, z[h:] + 2.0])
    if kind == 'ascending': return np.sort(z)

def main(seeds=50, N=1_000_000):
    rng = np.random.default_rng(22)
    out = {}
    for kind in ['iid', 'drift', 'blocks', 'ascending']:
        e_mean, e_p2, e_res, norm = [], [], [], []
        for s in range(seeds):
            x = stream(kind, rng, N)
            cs = np.cumsum(x)
            meds = np.array([np.median(x[:n]) for n in CK])
            means = np.array([x[:n].mean() for n in CK])  # the record's exact mean, summed afresh
            spread = np.array([x[:n].std() for n in CK])
            e_mean.append(np.abs(cs[CK - 1] / CK - means) / spread)
            e_p2.append(np.abs(p2_run(x, CK) - meds))
            e_res.append(np.abs(reservoir_run(x, K, CK, 1000 * s + 7) - meds))
            # the K-sample median's rms error for the record: 1 / (2 f(m) sqrt(K)), f its density at its median
            f = np.array([np.mean(np.abs(x[:n] - m) < 0.05) / 0.1 for n, m in zip(CK, meds)])
            norm.append(1.0 / (2 * f * math.sqrt(K)))
        rms = lambda a: np.sqrt(np.mean(np.square(np.array(a)), axis=0))
        em, ep, er, nk = rms(e_mean), rms(e_p2), rms(e_res), np.mean(norm, axis=0)
        sl = lambda y, i0=2: float(np.polyfit(np.log(CK[i0:]), np.log(y[i0:]), 1)[0])
        out[kind] = dict(mean_err_max=float(np.max(e_mean)), p2_rmse=ep.tolist(), p2_slope_1e4_1e6=sl(ep),
                         p2_slope_all=sl(ep, 1), res_rmse=er.tolist(), res_expected=nk.tolist(),
                         res_ratio=(er / nk).tolist(), res_slope_1e4_1e6=sl(er))
        print(kind, json.dumps(out[kind]), flush=True)
    v = {}
    v['M1'] = all(out[k]['mean_err_max'] <= 1e-9 for k in out)
    v['M2_iid'] = abs(out['iid']['p2_slope_all'] + 0.5) <= 0.1
    v['M2_nonstat_floor'] = all(out[k]['p2_rmse'][-1] >= 0.05 and out[k]['p2_slope_1e4_1e6'] > -0.25
                                for k in ['drift', 'blocks', 'ascending'])
    v['M2_killed'] = any(out[k]['p2_slope_1e4_1e6'] <= -0.4 for k in ['drift', 'blocks', 'ascending'])
    v['M3_floor'] = all(0.5 <= out[k]['res_ratio'][-1] <= 2 and out[k]['res_slope_1e4_1e6'] > -0.25 for k in out)
    a = out['iid']['res_ratio'][-1]
    v['M3_killed'] = any(not (0.5 <= out[k]['res_ratio'][-1] / a <= 2) for k in ['drift', 'blocks', 'ascending'])
    out['verdict'] = v
    print(json.dumps(v))
    json.dump(out, open('runs/mmt/mmt2-out.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
