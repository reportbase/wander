# LBR: the paint from LIGO's strain (plans/lbr-plan.md). Reads the cached GWOSC strain in LBR_CACHE (default /tmp/lbr),
# checks its sha256, whitens each channel as FWD, divides by its IQR, and writes the paint e = w² − mean(w²) and its
# running sum as float64 (<det>.paint, <det>.csum) beside the cache, with the ten loud places (the full scan's route:
# non-overlapping 1/8-s windows ranked by their mean paint) in loud.json. Run: python3 -I runs/lbr/prep.py
import os, sys, json, hashlib
import numpy as np
from gwpy.timeseries import TimeSeries
CACHE = os.environ.get('LBR_CACHE', '/tmp/lbr'); GPS, DUR = 1258000000, 512
SHA = {'H1': '1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45',
       'L1': '80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc'}
out = {}
for det in ('H1', 'L1'):
    ts = TimeSeries.read(os.path.join(CACHE, f'{det}-{GPS}-{DUR}.hdf5'))
    sha = hashlib.sha256(ts.value.tobytes()).hexdigest(); assert sha == SHA[det], f'{det} differs from FWD run 2'
    sr = int(ts.sample_rate.value)
    w = np.asarray(ts.whiten(fftlength=4, overlap=2).value[2 * sr: -2 * sr], dtype=np.float64)
    q1, q3 = np.percentile(w, [25, 75]); w = w / (q3 - q1)
    e = w * w; e = e - e.mean()
    c = np.concatenate([[0.0], np.cumsum(e)])
    e.astype('<f8').tofile(os.path.join(CACHE, f'{det}.paint')); c.astype('<f8').tofile(os.path.join(CACHE, f'{det}.csum'))
    W = sr // 8; nw = len(e) // W; m = e[: nw * W].reshape(nw, W).mean(axis=1)
    top = np.argsort(-m)[:10]
    out[det] = {'sha256': sha, 'n': int(len(e)), 'fs': sr, 'T': len(e) / sr, 'windows': int(nw),
                'loud': [{'rank': r + 1, 't0': float(k * W / sr), 't1': float((k + 1) * W / sr), 'mean': float(m[k])} for r, k in enumerate(top)],
                'paint_sha256': hashlib.sha256(e.astype('<f8').tobytes()).hexdigest(),
                'max': float(e.max()), 'median_window': float(np.median(m))}
    print(f"{det}: sha256 {sha} (as FWD run 2); {len(e)} samples, T = {len(e) / sr:.3f} s; paint sha256 {out[det]['paint_sha256']}")
    print(f"{det}: the full scan's ten loud places (1/8-s windows of {nw}): " +
          ', '.join(f"{d['t0']:.3f} s ({d['mean']:.1f})" for d in out[det]['loud']) + f"; median window {out[det]['median_window']:.3f}")
json.dump(out, open(os.path.join(CACHE, 'loud.json'), 'w'))
