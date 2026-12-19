# LBR run 3: the two arms' paints (plans/lbr-plan.md, run 3). Arm U: run 2's strain (cached in /tmp/lbr, sha256 checked),
# unwhitened: u = (h − mean h)/IQR, e = u² − mean(u²), 2 s cut at each end. Arm E: the GW150914 segment (GPS 1126259206
# to 1126259718, cached in /tmp/lbr3 by gwpy's fetch_open_data, sha256 recorded below), whitened as runs 1 and 2. Writes
# <arm>/<det>.paint, .csum and <arm>/loud.json beside the cache (the full scan's ten loud 1/8-s windows; for arm E the
# event's span and its window's rank). Run: python3 -I runs/lbr/prep3.py
import os, json, hashlib
import numpy as np
from gwpy.timeseries import TimeSeries
OUT = os.environ.get('LBR3_CACHE', '/tmp/lbr3')
ARMS = {'U': ('/tmp/lbr', 1258000000, {'H1': '1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45',
                                        'L1': '80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc'}),
        'E': (OUT, 1126259206, {'H1': '0e19ea416893cb05718f7708b77627b0ef332a2678e3252014a3a8a1fbcf2716',
                                 'L1': '2ce6205a419cff3dd8ad977f374b01d0a7545b9815433cb034503fa15960a97b'})}
MERGER = 1126259462.42
for arm, (src, gps, sha) in ARMS.items():
    os.makedirs(os.path.join(OUT, arm), exist_ok=True); out = {}
    for det in ('H1', 'L1'):
        ts = TimeSeries.read(os.path.join(src, f'{det}-{gps}-512.hdf5'))
        s = hashlib.sha256(ts.value.tobytes()).hexdigest(); assert s == sha[det], f'{arm} {det} sha256 differs'
        sr = int(ts.sample_rate.value)
        if arm == 'U': w = np.asarray(ts.value[2 * sr: -2 * sr], dtype=np.float64); w = w - w.mean()
        else: w = np.asarray(ts.whiten(fftlength=4, overlap=2).value[2 * sr: -2 * sr], dtype=np.float64)
        q1, q3 = np.percentile(w, [25, 75]); w = w / (q3 - q1)
        e = w * w; e = e - e.mean(); c = np.concatenate([[0.0], np.cumsum(e)])
        e.astype('<f8').tofile(os.path.join(OUT, arm, f'{det}.paint')); c.astype('<f8').tofile(os.path.join(OUT, arm, f'{det}.csum'))
        W = sr // 8; nw = len(e) // W; m = e[: nw * W].reshape(nw, W).mean(axis=1); order = np.argsort(-m); top = order[:10]
        d = {'sha256': s, 'n': int(len(e)), 'fs': sr, 'T': len(e) / sr, 'windows': int(nw), 'start_gps': gps + 2,
             'loud': [{'rank': r + 1, 't0': float(k * W / sr), 't1': float((k + 1) * W / sr), 'mean': float(m[k])} for r, k in enumerate(top)],
             'paint_sha256': hashlib.sha256(e.astype('<f8').tobytes()).hexdigest(), 'max': float(e.max()), 'median_window': float(np.median(m))}
        if arm == 'E':
            tm = MERGER - (gps + 2); d['merger'] = tm; d['event'] = [tm - 0.2, tm + 0.05]
            k = int(tm * 8); d['event_window'] = {'t0': k / 8, 'mean': float(m[k]), 'rank': int(np.where(order == k)[0][0]) + 1}
        out[det] = d
        print(f"{arm} {det}: sha256 {s}; {len(e)} samples, T = {len(e) / sr:.3f} s; paint sha256 {d['paint_sha256']}")
        print(f"{arm} {det}: ten loud places: " + ', '.join(f"{x['t0']:.3f} s ({x['mean']:.3g})" for x in d['loud']) + f"; median window {d['median_window']:.3g}")
        if arm == 'E': print(f"E {det}: merger at {d['merger']:.3f} s; its window {d['event_window']['t0']:.3f} s holds {d['event_window']['mean']:.3g}, rank {d['event_window']['rank']} of {nw}")
    json.dump(out, open(os.path.join(OUT, arm, 'loud.json'), 'w'))
