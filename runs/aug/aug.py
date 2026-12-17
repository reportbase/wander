"""AUG run 1: the Auger dipole in right ascension, by Rayleigh's sums (the DHV's route) and by two bits an event
(the SHV's route). Plan: plans/aug-plan.md. Data: /tmp/auger/data/dataSummarySD1500.csv (Auger Open Data, release 3,
CC BY-SA 4.0, sha256 in the plan); run as  python -I runs/aug/aug.py /tmp/auger/data/dataSummarySD1500.csv"""
import sys, csv, hashlib, math
import numpy as np

path = sys.argv[1]
sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
rows = list(csv.DictReader(open(path)))
seen, ra, en = set(), [], []
for r in rows:
    if r['id'] in seen: continue
    seen.add(r['id'])
    try:
        th, e, a = float(r['sd_theta']), float(r['sd_energy']), float(r['sd_ra'])
    except ValueError:
        continue
    if th < 60: ra.append(a % 360.0); en.append(e)
ra, en = np.array(ra), np.array(en)
print(f'file sha256 {sha}\nrows {len(rows)}, distinct ids {len(seen)}, theta<60 with energy and RA {len(ra)}')

def rayleigh(a):
    t = np.radians(a); N = len(a)
    x, y = 2*np.cos(t).mean(), 2*np.sin(t).mean()
    return x, y

def bits(a):
    # one bit per axis from intervals of the written angle alone: no trigonometric call
    N = len(a)
    cpos = (a < 90) | (a > 270); cneg = (a > 90) & (a < 270)
    spos = (a > 0) & (a < 180); sneg = a > 180
    u = (cpos.sum() - cneg.sum())/N; v = (spos.sum() - sneg.sum())/N
    return math.pi/2*u, math.pi/2*v, u, v

def amp(x, y): return math.hypot(x, y)
def ph(x, y): return math.degrees(math.atan2(y, x)) % 360
def wrap(d): return (d + 180) % 360 - 180

def kslot(a, K):
    n = np.bincount(np.floor(a/360*K).astype(int) % K, minlength=K); N = n.sum()
    c = 2*np.pi*(np.arange(K) + 0.5)/K; f = math.sin(math.pi/K)/(math.pi/K)
    return 2*(n*np.cos(c)).sum()/N/f, 2*(n*np.sin(c)).sum()/N/f

rng = np.random.default_rng(20261217)
verdict = {}
for name, lo, hi in [('4-8 EeV', 4, 8), ('>=8 EeV', 8, 1e9)]:
    a = ra[(en >= lo) & (en < hi)]; N = len(a)
    x, y = rayleigh(a); bx, by, u, v = bits(a)
    r, rb = amp(x, y), amp(bx, by)
    print(f'\n== {name}: N = {N}, median E {np.median(en[(en>=lo)&(en<hi)]):.2f} EeV')
    print(f'  Rayleigh: a {x:+.4f} b {y:+.4f} r {r:.4f} phase {ph(x,y):6.1f}  p {math.exp(-N*r*r/4):.2e}  sigma sqrt(2/N) {math.sqrt(2/N):.4f}')
    print(f'  bits:     u {u:+.4f} v {v:+.4f} -> a {bx:+.4f} b {by:+.4f} r {rb:.4f} phase {ph(bx,by):6.1f}  p {math.exp(-N*(u*u+v*v)/2):.2e}')
    B = np.empty((2000, 6))
    for i in range(2000):
        s = a[rng.integers(0, N, N)]
        X, Y = rayleigh(s); BX, BY, _, _ = bits(s)
        B[i] = X, Y, BX, BY, amp(BX, BY) - amp(X, Y), wrap(ph(BX, BY) - ph(X, Y))
    sd = B.std(axis=0)
    ratio = (B[:, 0].var()/B[:, 2].var(), B[:, 1].var()/B[:, 3].var())
    ra_r = np.hypot(B[:, 0], B[:, 1]); rb_r = np.hypot(B[:, 2], B[:, 3])
    print(f'  bootstrap: sd Rayleigh a,b {sd[0]:.4f} {sd[1]:.4f}; bits a,b {sd[2]:.4f} {sd[3]:.4f}')
    print(f'  bootstrap r: Rayleigh 16-84% [{np.percentile(ra_r,16):.4f}, {np.percentile(ra_r,84):.4f}]  bits [{np.percentile(rb_r,16):.4f}, {np.percentile(rb_r,84):.4f}]')
    print(f'  variance ratio Rayleigh/bits: a {ratio[0]:.3f}  b {ratio[1]:.3f}   (8/pi^2 = {8/math.pi**2:.3f})')
    dr, dp = rb - r, wrap(ph(bx, by) - ph(x, y))
    print(f'  difference bits - Rayleigh: r {dr:+.4f} (sd {sd[4]:.4f}, {abs(dr)/sd[4]:.2f} sd); phase {dp:+.1f} deg (sd {sd[5]:.1f}, {abs(dp)/sd[5]:.2f} sd)')
    for K in (4, 8, 16, 64):
        kx, ky = kslot(a, K); print(f'  K = {K:2d} slots: r {amp(kx,ky):.4f} phase {ph(kx,ky):6.1f}')
    ok1 = abs(dr) <= 2*sd[4] and (rb < 2*sd[2] and r < 2*sd[0] or abs(dp) <= 2*sd[5])
    phase_tested = not (rb < 2*sd[2] and r < 2*sd[0])
    verdict.setdefault('A1', []).append((name, ok1, phase_tested))
    sig = math.sqrt(2/N)
    if lo == 8:
        verdict['A2'] = all(0.76 <= q <= 0.86 for q in ratio)
        okr = abs(r - 0.047) <= 3*sig; sph = math.degrees(sig/0.047); okp = abs(wrap(ph(x, y) - 100)) <= 3*sph
        print(f'  A3 band: r 0.047 +- {3*sig:.4f}; phase 100 +- {3*sph:.1f}')
        verdict['A3'] = okr and okp
    else:
        print(f'  A4 bound: r < {0.005 + 3*sig:.4f}')
        verdict['A4'] = r < 0.005 + 3*sig
print('\n== verdicts')
for n, ok, pt in verdict['A1']: print(f'  A1 {n}: {"holds" if ok else "KILLED"} (phase tested: {pt})')
for k in ('A2', 'A3', 'A4'): print(f'  {k}: {"holds" if verdict[k] else "KILLED"}')
