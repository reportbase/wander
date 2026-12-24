"""RTM run 4: why the moved pivot's gain exceeds what depth gives (plans/rtm-plan.md; predictions committed first, 5dcaeee).
Run 3's cycles and streams. Over the held acts the error ratio G splits exactly: G = F * R_w * (rho_P/rho_V) * C * M, with F the
held shares, R_w the held slots' widths, rho the rms e/w, C how e/w and the width vary together, M the misses; and
R_w = 2^(V - P) * S_P/S_V, S = sqrt(E[4^-n]) * 2^E[n] the depth's swing (held acts).
Run: python3 -I runs/rtm/rtm4.py <zip> | diff - runs/rtm/run4.txt  (several minutes)."""
import sys, io, zipfile, hashlib
import numpy as np
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
KEYS = ['A', 'H', 'Mi', 'Nh', 'Q', 'Sn', 'Sn2', 'Rr', 'sh', 'run', 'mx']

def factors(s):
    Eq = s['Q'] / s['Nh']; En = s['Sn'] / s['Nh']; Er2 = s['Rr'] / s['Nh']; Ewr = s['H'] / s['Nh']  # w^2 (e/w)^2 = e^2
    return dict(Nh=s['Nh'] / s['A'], Eq=Eq, En=En, rho=np.sqrt(Er2), C=np.sqrt(Ewr / (Eq * Er2)), M=(s['H'] + s['Mi']) / s['H'],
                S=np.sqrt(Eq) * 2 ** En, sd=np.sqrt(s['Sn2'] / s['Nh'] - En ** 2), err=np.sqrt((s['H'] + s['Mi']) / s['A']),
                sh=s['sh'] / s['A'], mx=s['mx'])

def table(fp, fv, lab, labs):
    print(f"{'':9s} |  G      2^(V-P)  S_P    S_V    S_P/S_V | F      rho_P/V  C_P/V   M_P/V  | product/G | depth sd P  V"
          f"   | share shallow P  V   | longest shallow P  V")
    out = []
    for k, l in enumerate(labs):
        g = lambda f, x: f[x][k] if np.ndim(f[x]) else f[x]
        G = g(fp, 'err') / g(fv, 'err'); dv = 2 ** (g(fv, 'En') - g(fp, 'En')); sr = g(fp, 'S') / g(fv, 'S')
        F = np.sqrt(g(fp, 'Nh') / g(fv, 'Nh')); rr = g(fp, 'rho') / g(fv, 'rho'); cr = g(fp, 'C') / g(fv, 'C')
        mr = np.sqrt(g(fp, 'M') / g(fv, 'M')); prod = F * dv * sr * rr * cr * mr
        print(f"{l:<9s} | {G:.3f}  {dv:.3f}    {g(fp, 'S'):.3f}  {g(fv, 'S'):.3f}  {sr:.3f}   | {F:.3f}  {rr:.3f}    {cr:.3f}   {mr:.3f}"
              f"  | {prod / G:.6f}  | {g(fp, 'sd'):.3f}  {g(fv, 'sd'):.3f} | {g(fp, 'sh'):.4f}  {g(fv, 'sh'):.4f}"
              f"      | {int(g(fp, 'mx')):9d}  {int(g(fv, 'mx')):9d}")
        out.append((G, dv, sr, g(fp, 'sh'), g(fv, 'sh')))
    return out

def step(s, r, u, t, settled, thr):
    n = s['n']; n2 = 2.0 ** n; w = 1 / n2
    mid = (s['b'] + 0.5) / n2 if r == 'P' else s['p']
    s2 = np.floor(((u - mid) % 1) * 2 * n2); hold = (s2 == 0) | (s2 == 2 * n2 - 1); jn = J(n2)
    if settled:
        e2 = circ(u - mid) ** 2; q = w * w
        s['A'] += 1; s['H'] += np.where(hold, e2, 0.0); s['Mi'] += np.where(hold, 0.0, e2); s['Nh'] += hold
        s['Q'] += np.where(hold, q, 0.0); s['Sn'] += np.where(hold, n, 0); s['Sn2'] += np.where(hold, n * n, 0)
        s['Rr'] += np.where(hold, e2 / q, 0.0)
        low = n <= thr; s['sh'] += low; s['run'] = np.where(low, s['run'] + 1, 0); s['mx'] = np.maximum(s['mx'], s['run'])
    s['d'] = np.where(hold, s['d'] + jn / (1 - jn), np.maximum(s['d'] - 1, 0.0))
    add = hold & (np.rint(s['d']) > n); drop = ~hold
    if r == 'P':
        bit = np.floor(u * 2 * n2).astype(np.int64) & 1
        s['b'] = np.where(add, 2 * s['b'] + bit, np.where(drop, s['b'] // 2, s['b']))
    else:
        side = np.where(circ(u - s['p']) >= 0, 1.0, -1.0)
        s['p'] = np.where(add, (s['p'] + side * w / 4) % 1, s['p'])
    s['n'] = n + add - drop

def new(R):
    s = {k: np.zeros(R) for k in KEYS}; s.update(n=np.zeros(R, np.int64), b=np.zeros(R, np.int64), p=np.full(R, 0.5), d=np.zeros(R))
    return s

print("RTM run 4: why the moved pivot's gain exceeds what depth gives (held acts; settled half; 'shallow' is n <= rint(n*) - 2)")
ACTS = 4000000; CH = 20000; SEEDS = 5
SIGS = [1e-2, 1e-3, 1e-4, 1e-5, 6.23e-6, 1e-6]
sig = np.repeat(np.array(SIGS), SEEDS); R = sig.size; thr = np.rint(nstar(sig)) - 2
rng = np.random.default_rng(1); u = rng.uniform(0, 1, R); half = ACTS // 2
st = {r: new(R) for r in 'PV'}
for c0 in range(0, ACTS, CH):
    dr = rng.standard_normal((CH, R)) * sig
    for i in range(CH):
        t = c0 + i; u = (u + dr[i]) % 1
        for r in 'PV': step(st[r], r, u, t, t >= half, thr)
G5 = lambda x: x.reshape(len(SIGS), SEEDS).sum(1)
agg = {r: {k: G5(st[r][k]) for k in KEYS if k not in ('mx', 'run')} for r in 'PV'}
for r in 'PV': agg[r]['mx'] = st[r]['mx'].reshape(len(SIGS), SEEDS).max(1)
fm = {r: factors(agg[r]) for r in 'PV'}
print("\nthe model")
om = table(fm['P'], fm['V'], 'sigma', [f"{s:.2e}" for s in SIGS])
print("T2, the swings' share of the excess over depth, log2(S_P/S_V) / (log2 G - log2 2^(V-P)), at least 0.5: "
      + ", ".join(f"{np.log2(o[2]) / (np.log2(o[0]) - np.log2(o[1])):.4f}" for o in om))
V = {'T1': all(o[2] > 1 for o in om), 'T2': all(np.log2(o[2]) >= 0.5 * (np.log2(o[0]) - np.log2(o[1])) for o in om),
     'T4': all(o[3] > o[4] for o in om)}
if len(sys.argv) > 1:
    raw = open(sys.argv[1], 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == '63d757501e92284a7de7cdbef0337f03b24e13ead7ac2b5b8c86a18d8e38ba5b'
    lines = zipfile.ZipFile(io.BytesIO(raw)).read('jena_climate_2009_2016.csv').decode().splitlines()
    iwd = [h.strip('"') for h in lines[0].split(',')].index('wd (deg)')
    U = (np.array([float(l.split(',')[iwd]) for l in lines[1:]]) / 360) % 1
    print("\nthe Jena wind's direction ('shallow' is no bits)")
    rows = []
    for c in (1, 2, 4, 8):
        x = U[::c]; burn = x.size // 10; sw = {r: new(1) for r in 'PV'}
        for t in range(x.size):
            for r in 'PV': step(sw[r], r, np.array([x[t]]), t, t >= burn, np.array([0.0]))
        rows.append({r: factors({k: sw[r][k][0] for k in KEYS}) for r in 'PV'})
    fw = {r: {k: np.array([f[r][k] for f in rows]) for k in rows[0][r]} for r in 'PV'}
    ow = table(fw['P'], fw['V'], 'cadence', ['1', '2', '4', '8'])
    least = min(o[2] for o in om)
    print(f"the model's least S_P/S_V: {least:.3f}")
    V['T3'] = all(o[2] < least for o in ow)
print("verdict: " + ", ".join(f"{k} {'held' if V[k] else 'killed'}" for k in sorted(V)))
