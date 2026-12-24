"""RTM run 3: what each write tells of the place (plans/rtm-plan.md; predictions committed first, 1ce347b).
Runs 1 and 2's cycles on the same streams; e is the circular distance from the write's middle (P (b + 1/2)/2^n, V the
pivot) to the stream at each act, before its update. Model always; the Jena wind if the zip is given.
Run: python3 -I runs/rtm/rtm3.py <zip> | diff - runs/rtm/run3.txt  (several minutes)."""
import sys, io, zipfile, hashlib
import numpy as np
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
LO, HI = np.sqrt(0.25 - 2 / np.pi ** 2), np.sqrt(1 / 12)
# the model, as run 1
ACTS = 4000000; CH = 20000; SEEDS = 5
SIGS = [1e-2, 1e-3, 1e-4, 1e-5, 6.23e-6, 1e-6]
sig = np.repeat(np.array(SIGS), SEEDS); R = sig.size
rng = np.random.default_rng(1)
u = rng.uniform(0, 1, R); half = ACTS // 2
st = {r: dict(n=np.zeros(R, np.int64), b=np.zeros(R, np.int64), p=np.full(R, 0.5), d=np.zeros(R), sn=np.zeros(R),
              se=np.zeros(R), sem=np.zeros(R), srh=np.zeros(R), nh=np.zeros(R)) for r in 'PV'}
for c0 in range(0, ACTS, CH):
    dr = rng.standard_normal((CH, R)) * sig
    for i in range(CH):
        t = c0 + i; u = (u + dr[i]) % 1
        for r in 'PV':
            s = st[r]; n = s['n']; n2 = 2.0 ** n; w = 1 / n2
            mid = (s['b'] + 0.5) / n2 if r == 'P' else s['p']
            s2 = np.floor(((u - mid) % 1) * 2 * n2)
            hold = (s2 == 0) | (s2 == 2 * n2 - 1)
            jn = J(n2)
            if t >= half:
                e2 = circ(u - mid) ** 2
                s['sn'] += n; s['se'] += e2; s['sem'] += np.where(hold, 0.0, e2)
                s['srh'] += np.where(hold, e2 / w ** 2, 0.0); s['nh'] += hold
            s['d'] = np.where(hold, s['d'] + jn / (1 - jn), np.maximum(s['d'] - 1, 0.0))
            add = hold & (np.rint(s['d']) > n); drop = ~hold
            if r == 'P':
                bit = np.floor(u * 2 * n2).astype(np.int64) & 1
                s['b'] = np.where(add, 2 * s['b'] + bit, np.where(drop, s['b'] // 2, s['b']))
            else:
                side = np.where(circ(u - s['p']) >= 0, 1.0, -1.0)
                s['p'] = np.where(add, (s['p'] + side * w / 4) % 1, s['p'])
            s['n'] = n + add - drop
G = lambda x: x.reshape(len(SIGS), SEEDS).sum(1)
M = {}
for r in 'PV':
    s = st[r]; M[r] = dict(rms=np.sqrt(G(s['se']) / (half * SEEDS)), dep=G(s['sn']) / (half * SEEDS),
                          miss=G(s['sem']) / G(s['se']), rh=np.sqrt(G(s['srh']) / G(s['nh'])))
print("RTM run 3: what each write tells of the place (e, the write's middle to the stream; settled half)")
print(f"in-slot bounds for V's held acts, rms e/w: settled shape {LO:.4f}, even spread {HI:.4f}")
print("\nthe model")
print("sigma     | P rms e    V rms e    P/V    2^(V-P) | P rms e/w held  V rms e/w held | share of sq. error on misses P  V"
      " | rms e * 2^depth P  V")
for k, s in enumerate(SIGS):
    p, v = M['P'], M['V']
    print(f"{s:<9.2e} | {p['rms'][k]:.3e}  {v['rms'][k]:.3e}  {p['rms'][k] / v['rms'][k]:.3f}  {2 ** (v['dep'][k] - p['dep'][k]):.3f}  |"
          f" {p['rh'][k]:.4f}          {v['rh'][k]:.4f}         | {p['miss'][k]:.3f}  {v['miss'][k]:.3f}"
          f"                    | {p['rms'][k] * 2 ** p['dep'][k]:.3f}  {v['rms'][k] * 2 ** v['dep'][k]:.3f}")
V = {'W1': all(M['V']['rms'] < M['P']['rms']), 'W2': all((M['V']['rh'] >= LO) & (M['V']['rh'] <= HI)),
     'W4': all(M['P']['miss'] > M['V']['miss'])}
if len(sys.argv) > 1:
    raw = open(sys.argv[1], 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
    lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
    iwd = [h.strip('"') for h in lines[0].split(',')].index('wd (deg)')
    U = (np.array([float(l.split(',')[iwd]) for l in lines[1:]]) / 360) % 1
    def cycle(x, route):
        N = x.size; burn = N // 10; n = 0; b = 0; p = 0.5; d = 0.0; se = sem = srh = sn = 0.0; nh = 0
        for t in range(N):
            y = x[t]; n2 = 2.0 ** n; w = 1 / n2
            mid = (b + 0.5) / n2 if route == 'P' else p
            s2 = np.floor(((y - mid) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = J(n2)
            if t >= burn:
                e2 = circ(y - mid) ** 2; se += e2; sn += n
                if hold: srh += e2 / w ** 2; nh += 1
                else: sem += e2
            if hold:
                d += jn / (1 - jn)
                if np.rint(d) > n:
                    if route == 'P': b = 2 * b + (int(np.floor(y * 2 * n2)) & 1)
                    else: p = (p + (w / 4 if circ(y - p) >= 0 else -w / 4)) % 1
                    n += 1
            else:
                d = max(d - 1, 0.0); n -= 1
                if route == 'P': b //= 2
        m = N - burn
        return dict(rms=np.sqrt(se / m), dep=sn / m, miss=sem / se, rh=np.sqrt(srh / nh))
    print("\nthe Jena wind's direction")
    print("cadence | P rms e    V rms e    P/V    2^(V-P) | P rms e/w held  V rms e/w held | share of sq. error on misses P  V"
          " | rms e in degrees P  V")
    ok = True
    for c in (1, 2, 4, 8):
        p, v = cycle(U[::c], 'P'), cycle(U[::c], 'V'); ok &= v['rms'] < p['rms']
        print(f"{c:7d} | {p['rms']:.3e}  {v['rms']:.3e}  {p['rms'] / v['rms']:.3f}  {2 ** (v['dep'] - p['dep']):.3f}  |"
              f" {p['rh']:.4f}          {v['rh']:.4f}         | {p['miss']:.3f}  {v['miss']:.3f}"
              f"                    | {360 * p['rms']:.1f}  {360 * v['rms']:.1f}")
    V['W3'] = ok
print("verdict: " + ", ".join(f"{k} {'held' if V[k] else 'killed'}" for k in sorted(V)))
