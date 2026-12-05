# MMT run 1 (plans/mmt-plan.md): median-like or mean-like, predicted from a system's structure.
# Seeded; run from the repository's root: python3 runs/mmt/mmt.py  (numpy, numba)
# The operational choices the plan left open are fixed here before any output was seen, and repeated in the plan's
# "Run 1" section: a spread is an interquartile range (IQR) over seeds; "settles" means the spread falls with more data.
import json, math, sys
import numpy as np
from numba import njit

out = {}
log = lambda *a: (print(*a), sys.stdout.flush())

def slope(x, y):
    return float(np.polyfit(np.log(x), np.log(y), 1)[0])

def iqr(a):
    q = np.percentile(a, [25, 75]); return float(q[1] - q[0])

# ---------- case 1: running mean, median and EMA on an open ratio (Cauchy, true centre 0) ----------
def case1(seeds=400):
    rng = np.random.default_rng(1)
    Ns = [10, 100, 1000, 10000, 100000]
    mean_iqr, med_iqr = [], []
    for N in Ns:
        m, d = [], []
        for s in range(seeds):
            x = rng.standard_normal(N) / rng.standard_normal(N)
            m.append(x.mean()); d.append(np.median(x))
        mean_iqr.append(iqr(m)); med_iqr.append(iqr(d))
    # EMA with time constants 10, 100, 1000, read after 20 time constants
    ema = {}
    for tau in [10, 100, 1000]:
        a = 1.0 / tau; vals = []
        n = 20 * tau
        for s in range(seeds):
            x = rng.standard_normal(n) / rng.standard_normal(n)
            w = a * (1 - a) ** np.arange(n - 1, -1, -1)
            vals.append(float(w @ x))
        ema[tau] = iqr(vals)
    single = 2.0  # one standard Cauchy draw's IQR
    s_med = slope(Ns[1:], med_iqr[1:])
    r = dict(Ns=Ns, mean_iqr=mean_iqr, med_iqr=med_iqr, med_slope=s_med, ema_iqr=ema, single_iqr=single)
    r['A1_mean_flat'] = abs(mean_iqr[3] / mean_iqr[0] - 1) <= 0.20
    r['A1_median_slope'] = abs(s_med + 0.5) <= 0.05
    # EMA clause: a floor set by its time constant (so it differs between taus), never below single/tau
    r['A1_ema_floor_never_below'] = all(ema[t] >= single / t for t in ema)
    r['A1_ema_floor_set_by_tau'] = (max(ema.values()) / min(ema.values())) > 1.2
    return r

# ---------- case 2: fixed-memory medians on a growing stream of finite-moment amounts ----------
@njit(cache=True)
def p2_run(x, checkpoints):
    # Jain and Chlamtac's P² estimator for the median (five markers)
    q = np.sort(x[:5]).copy(); n = np.arange(5).astype(np.float64)
    np_ = np.array([0.0, 1.0, 2.0, 3.0, 4.0]); dn = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
    res = np.empty(len(checkpoints)); ci = 0
    for j in range(5, len(x)):
        v = x[j]
        if v < q[0]:
            q[0] = v; k = 0
        elif v >= q[4]:
            q[4] = v; k = 3
        else:
            k = 0
            while k < 3 and v >= q[k + 1]:
                k += 1
        for i in range(k + 1, 5):
            n[i] += 1
        for i in range(5):
            np_[i] += dn[i]
        for i in range(1, 4):
            d = np_[i] - n[i]
            if (d >= 1 and n[i + 1] - n[i] > 1) or (d <= -1 and n[i - 1] - n[i] < -1):
                s = 1.0 if d > 0 else -1.0
                qp = q[i] + s / (n[i + 1] - n[i - 1]) * ((n[i] - n[i - 1] + s) * (q[i + 1] - q[i]) / (n[i + 1] - n[i])
                                                        + (n[i + 1] - n[i] - s) * (q[i] - q[i - 1]) / (n[i] - n[i - 1]))
                if q[i - 1] < qp < q[i + 1]:
                    q[i] = qp
                else:
                    ii = i + int(s)
                    q[i] = q[i] + s * (q[ii] - q[i]) / (n[ii] - n[i])
                n[i] += s
        while ci < len(checkpoints) and j + 1 == checkpoints[ci]:
            res[ci] = q[2]; ci += 1
    return res

def case2(seeds=200):
    rng = np.random.default_rng(2)
    r = {}
    for dist in ['normal', 'exponential']:
        true_med = 0.0 if dist == 'normal' else math.log(2)
        draw = (lambda n: rng.standard_normal(n)) if dist == 'normal' else (lambda n: rng.exponential(1.0, n))
        rd = {}
        for K in [16, 64, 256]:
            K2 = K * K
            Ns = sorted(set([K, 4 * K, K2 // 4, K2, 3 * K2, 10 * K2, 30 * K2, 100 * K2]))
            Ns = [n for n in Ns if n >= K]
            err_mean = {n: [] for n in Ns}; err_res = {n: [] for n in Ns}
            for s in range(seeds if K < 256 else 60):
                x = draw(Ns[-1])
                cs = np.cumsum(x)
                for n in Ns:
                    err_mean[n].append(abs(cs[n - 1] / n - (0.0 if dist == 'normal' else 1.0)))
                    idx = rng.choice(n, K, replace=False)  # the reservoir at time n: a uniform K-subset of the first n
                    err_res[n].append(abs(np.median(x[idx]) - true_med))
            rmse = lambda d: [float(np.sqrt(np.mean(np.square(d[n])))) for n in Ns]
            em, er = rmse(err_mean), rmse(err_res)
            iK2 = Ns.index(K2)
            floor_ok = all(er[i] >= er[iK2] / 3 for i in range(iK2, len(Ns)))
            past = [i for i, n in enumerate(Ns) if n >= 10 * K2]
            res_slope_past = slope([Ns[i] for i in [iK2] + past], [er[i] for i in [iK2] + past])
            rd[K] = dict(Ns=Ns, mean_rmse=em, reservoir_rmse=er, mean_slope=slope(Ns, em),
                         reservoir_floor_ok=floor_ok, reservoir_slope_past_K2=res_slope_past)
        # P² has five markers: run it alone, as "fixed memory" of 5
        P2N = [100, 1000, 10000, 100000, 1000000]
        p2err = []
        for s in range(100):
            x = draw(P2N[-1])
            p2err.append(np.abs(p2_run(x, np.array(P2N)) - true_med))
        p2err = np.array(p2err)
        p2r = [float(np.sqrt(np.mean(p2err[:, i] ** 2))) for i in range(len(P2N))]
        rd['P2'] = dict(Ns=P2N, rmse=p2r, slope=slope(P2N[1:], p2r[1:]))
        r[dist] = rd
    # verdict: mean falls as N^-1/2; each fixed-memory median floors past K^2; killed if a fixed-K median keeps
    # improving as N^-1/2 past 10 K^2
    mean_ok = all(abs(r[d][K]['mean_slope'] + 0.5) <= 0.05 for d in r for K in [16, 64, 256])
    res_ok = all(r[d][K]['reservoir_floor_ok'] for d in r for K in [16, 64, 256])
    p2_killed = any(r[d]['P2']['slope'] <= -0.45 for d in r)
    r['A2_mean'] = mean_ok; r['A2_reservoir_floor'] = res_ok; r['A2_P2_keeps_improving'] = p2_killed
    return r

# ---------- case 3: automatic gain control, mean-absolute against log detector ----------
def case3(windows=200):
    rng = np.random.default_rng(3)
    r = {}
    for scaling in ['cauchy', 'lognormal']:
        rs = {}
        for W in [1000, 10000, 100000]:
            lg_mean, lg_log = [], []
            for w in range(windows):
                t = np.arange(W)
                carrier = np.cos(2 * math.pi * 0.0137 * t + rng.uniform(0, 2 * math.pi))
                if scaling == 'cauchy':
                    a = np.abs(rng.standard_normal(W) / rng.standard_normal(W))
                else:
                    a = np.exp(0.5 * rng.standard_normal(W))
                x = a * carrier
                # the settled gain of each loop over this window: 1 / its level estimate
                lg_mean.append(-math.log(np.mean(np.abs(x))))
                lg_log.append(-float(np.mean(np.log(np.abs(x) + 1e-300))))
            rs[W] = dict(meanabs_sd=float(np.std(lg_mean)), log_sd=float(np.std(lg_log)),
                         meanabs_iqr=iqr(lg_mean), log_iqr=iqr(lg_log))
        Ws = [1000, 10000, 100000]
        rs['meanabs_slope'] = slope(Ws, [rs[W]['meanabs_iqr'] for W in Ws])
        rs['log_slope'] = slope(Ws, [rs[W]['log_iqr'] for W in Ws])
        r[scaling] = rs
    # "does not fall as windows lengthen": slope of its spread against W shallower than -0.25; settles: about -0.5
    r['A3_meanabs_cauchy_unsettled'] = r['cauchy']['meanabs_slope'] > -0.25
    r['A3_log_cauchy_settles'] = abs(r['cauchy']['log_slope'] + 0.5) <= 0.1
    r['A3_both_settle_lognormal'] = all(abs(r['lognormal'][k] + 0.5) <= 0.1 for k in ['meanabs_slope', 'log_slope'])
    return r

# ---------- case 4: a first-order PLL, mixer against sign detector ----------
@njit(cache=True)
def pll(noise, mu, sign):
    th = 0.0; acc = 0.0; n = len(noise); half = n // 2
    for i in range(n):
        e = noise[i] - th  # true phase 0
        e = (e + math.pi) % (2 * math.pi) - math.pi
        s = math.sin(e)
        th += mu * ((1.0 if s > 0 else (-1.0 if s < 0 else 0.0)) if sign else s)
        if i >= half:
            acc += th
    return acc / (n - half)

def case4(runs=100, N=20000, mu=0.01, gamma=0.5):
    rng = np.random.default_rng(4)
    # wrapped normal sigma with the same median |wrapped error| as the wrapped Cauchy
    big = rng.standard_cauchy(2_000_000) * gamma
    wc = (big + math.pi) % (2 * math.pi) - math.pi
    med_c = float(np.median(np.abs(wc)))
    sigma = med_c / 0.6744897501960817  # median |N(0, s)| = 0.6745 s (wrapping negligible at this size)
    r = dict(gamma=gamma, sigma=sigma, mu=mu, N=N, median_abs_wrapped_cauchy=med_c)
    for noise_kind in ['wrapped_cauchy', 'wrapped_normal']:
        mix, sgn = [], []
        for k in range(runs):
            nz = rng.standard_cauchy(N) * gamma if noise_kind == 'wrapped_cauchy' else rng.standard_normal(N) * sigma
            mix.append(pll(nz, mu, False)); sgn.append(pll(nz, mu, True))
        mix, sgn = np.array(mix), np.array(sgn)
        r[noise_kind] = dict(mixer_sd=float(mix.std()), sign_sd=float(sgn.std()),
                             mixer_maxabs=float(np.abs(mix).max()), sign_maxabs=float(np.abs(sgn).max()),
                             ratio=float(mix.std() / sgn.std()))
    r['A4_sign_within_005'] = r['wrapped_cauchy']['sign_maxabs'] <= 0.05
    r['A4_mixer_twice_as_wide'] = r['wrapped_cauchy']['ratio'] >= 2.0
    r['A4_normal_within_30pct'] = abs(r['wrapped_normal']['ratio'] - 1) <= 0.30
    return r

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4']
    for c in which:
        res = {'1': case1, '2': case2, '3': case3, '4': case4}[c]()
        out['case' + c] = res
        log(f'case {c}:', json.dumps(res, indent=1, default=str))
    with open('runs/mmt/mmt-out.json', 'w') as f:
        json.dump(out, f, indent=1, default=str)
