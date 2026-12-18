# RWS run 1: score run1.json against plans/rws-plan.md and predict.txt. Run: python3 -I runs/rws/check.py runs/rws/run1.json
import json, sys
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
R = json.load(open(sys.argv[1]))
n = R['N'] - R['BURN']

# predict.py's paints and balance points, again (the same code, so the plan's numbers come back)
def lognorm(s): return lambda z: norm.cdf(np.log(np.maximum(z, 1e-300)) / s) * (z > 0)
def F_exp(z): return np.where(np.isinf(z), 1.0, 1.0 - np.exp2(-np.minimum(z, 1e300)))
def F_heavy(z):
    z = np.asarray(z, float); L = lognorm(0.3); return 0.99 * L(z) + 0.005 * L(z / 1e4) + 0.005 * L(z * 1e4)
def F_cauchy(z): return np.where(np.isinf(z), 1.0, 2 / np.pi * np.arctan(z))
F = {'steady': lognorm(0.5), 'skewed': F_exp, 'heavy': F_heavy, 'stage': F_cauchy}
def edges(K): e = np.tan(np.arange(K + 1) * np.pi / (2 * K)); e[0] = 0; e[-1] = np.inf; return e
def shares(Fz, b, K, jit=0.0):
    e = edges(K)
    if jit == 0: c = Fz(e * b); c[-1] = 1; return np.diff(c)
    x, w = np.polynomial.hermite_e.hermegauss(60); w = w / w.sum(); q = 0
    for xi, wi in zip(x, w): c = Fz(e * b * np.exp(jit * xi)); c[-1] = 1; q = q + wi * np.diff(c)
    return q
def lean_of(q): q = np.asarray(q, float); q = q / q.sum(); q = q[q > 0]; return np.log2(len_K) + (q * np.log2(q)).sum()
def balance(Fz, K):
    lm = np.log(np.tan((2 * np.arange(K) + 1) * np.pi / (4 * K)))
    return brentq(lambda lb: shares(Fz, np.exp(lb), K) @ lm, -6, 6, xtol=1e-12)

verdict = {}
def say(*a): print(*a)
say(f"RWS run 1. Streams of {R['N']:,} values, the first {R['BURN']:,} burn-in; n = {n:,} scored.")
say(f"The reader's per-value code calls a Math function: {R['readerCallsMath']}\n")

# S1
bad = [(p, K, d['mismatch']) for p, v in R['paints'].items() for K, d in v['K'].items()
       if d['mismatch'] > (0 if K == '2' else 10)]
mm = sum(d['mismatch'] for v in R['paints'].values() for d in v['K'].values())
verdict['S1'] = not bad; say(f"S1 two routes to one slot: {mm} mismatches over 18 runs of 10^6 -> {'held' if not bad else 'KILLED ' + str(bad)}")

# S2
st = R['paints']['steady']['K']; ok = not R['readerCallsMath']
for K, d in st.items():
    rel = abs(d['workLast'] - d['workFirst']) / d['workFirst']; ok &= rel <= 0.10
    say(f"  S2 K = {K:>3}: work a value {d['workFirst']:.4f} (first tenth), {d['workLast']:.4f} (last tenth), {100*rel:.2f}% apart")
verdict['S2'] = ok; say(f"S2 cost fixed from K: {'held' if ok else 'KILLED'} (reader: 3 numbers, 0 transcendental calls; exact median of all keeps {R['N']:,} values, the window {R['W']})\n")

# S3
ok = True
for p in ('steady', 'skewed', 'heavy', 'stage'):
    for K, d in R['paints'][p]['K'].items():
        Ki = int(K)
        if p == 'skewed' and Ki > 2:
            lb = balance(F[p], Ki); sb = float(F[p](np.array([np.exp(lb)]))[0]); tol = 0.01
        else: lb, sb, tol = 0.0, 0.5, 0.0020
        o1 = abs(d['shareBelow'] - sb) <= tol; o2 = abs(d['medianLnPm'] - lb) <= 0.03; ok &= o1 and o2
        say(f"  S3 {p:7s} K = {K:>3}: share below {d['shareBelow']:.5f} (predicted {sb:.4f} ± {tol}) {'ok' if o1 else 'OUT'};"
            f"  median ln(p/m) {d['medianLnPm']:+.4f} (predicted {lb:+.4f} ± 0.03) {'ok' if o2 else 'OUT'}")
verdict['S3'] = ok; say(f"S3 place: {'held' if ok else 'KILLED'}\n")

# S4
ok = True
for p in ('drift', 'jump'):
    rt = R['paints'][p]['routes']
    for K, d in R['paints'][p]['K'].items():
        a = d['rms'] <= rt['mean'] / 3 and d['rms'] <= rt['all'] / 3; ok &= a
        line = f"  S4a {p:5s} K = {K:>3}: pivot {d['rms']:.4f}, carried mean {rt['mean']:.4f}, median of all {rt['all']:.4f} {'ok' if a else 'OUT'}"
        if p == 'drift':
            c = d['rms'] <= 1.5 * min(rt['win'], rt['filt']); ok &= c
            line += f";  S4c window {rt['win']:.4f}, filter {rt['filt']:.4f}, ratio to the better {d['rms']/min(rt['win'], rt['filt']):.3f} {'ok' if c else 'OUT'}"
        say(line)
jr = R['paints']['jump']['recovery']
for K, d in R['paints']['jump']['K'].items():
    rc = d['recovery']; b = (rc['firstMedian'] <= 30 and rc['settleMedian'] <= 100 and rc['firstMedian'] < jr['win']['firstMedian']
                             and rc['firstMedian'] < jr['filt']['firstMedian']); ok &= b
    say(f"  S4b jump K = {K:>3}: over {rc['jumps']} jumps, median first hit {rc['firstMedian']}, median settle {rc['settleMedian']} {'ok' if b else 'OUT'}")
for r_ in ('win', 'filt', 'mean', 'all'):
    say(f"      {r_:5s}: median first hit {jr[r_]['firstMedian']}, median settle {jr[r_]['settleMedian']} (1500 = not within the segment)")
verdict['S4'] = ok; say(f"S4 a moving stream: {'held' if ok else 'KILLED'}\n")

# S5
ok = True
for p in ('heavy', 'stage'):
    rt = R['paints'][p]['routes']
    for K, d in R['paints'][p]['K'].items():
        o = d['rms'] <= 0.35 and rt['mean'] >= 1; ok &= o
        say(f"  S5 {p:5s} K = {K:>3}: pivot {d['rms']:.4f}, carried mean {rt['mean']:.4f} {'ok' if o else 'OUT'}")
verdict['S5'] = ok; say(f"S5 heavy tails and the stage's own paint: {'held' if ok else 'KILLED'}\n")

# S6
ok = True
for p in ('steady', 'skewed', 'heavy', 'stage'):
    for K in ('16', '256'):
        d = R['paints'][p]['K'][K]; Ki = int(K); len_K = Ki
        globals()['len_K'] = Ki
        lb = balance(F[p], Ki) if p == 'skewed' else 0.0
        fixed = lean_of(shares(F[p], np.exp(lb), Ki)); jit = lean_of(shares(F[p], np.exp(lb), Ki, d['jitter']))
        meas = lean_of(d['counts']); H = np.log2(Ki) - meas
        if p == 'stage': o = meas <= 0.01; band = '≤ 0.01'
        else: o = jit - 0.03 <= meas <= fixed + 0.01; band = f"[{jit - 0.03:.4f}, {fixed + 0.01:.4f}]"
        ok &= o
        say(f"  S6 {p:7s} K = {K:>3}: lean {meas:.4f} bits (fixed pivot {fixed:.4f}, with jitter {d['jitter']:.4f}: {jit:.4f}); band {band} {'ok' if o else 'OUT'};  bits held a write {H:.4f}")
verdict['S6'] = ok; say(f"S6 the record is the paint's: {'held' if ok else 'KILLED'}\n")

say("Reported: each route's r.m.s. ln-error from the paint's median now")
for p, v in R['paints'].items():
    rt = v['routes']; pv = ', '.join(f"K={K} {d['rms']:.4f}" for K, d in v['K'].items())
    say(f"  {p:7s} pivot {pv} | mean {rt['mean']:.4f} | log filter {rt['filt']:.4f} | window {rt['win']:.4f} | median of all {rt['all']:.4f}")
say("Gear share (steady): " + '; '.join(f"K={K} " + ' '.join(f"{x:.3f}" for x in d['gearShare']) for K, d in st.items()))
say("\nVerdicts: " + ', '.join(f"{k} {'held' if v else 'KILLED'}" for k, v in verdict.items()))
