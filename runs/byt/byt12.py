"""BYT run 12: how much of Boulder's step is its storm (plans/byt-plan.md, run 12 plan)

Run 10's data and treatment (run 6's stretch and fill, then run 10's rule against local bursts), at Boulder and
Fredericksburg, read by run 11's 'centre' cycle (run 2's cycle with the pivot set on the read value at each step deeper)
at one act in 1, 2, 3, 5, 10, 20 and 30 seconds, twice: on the field as it is ('with'), and on the field with its storm
days taken out and the two sides joined where they meet ('without'; Boulder 10 and 11 May 2024, Fredericksburg 10
October 2024). Printed for each: the mean depth over the second half (run 11's halves, by date), over the part of it
before the storm and over the part after, their slopes a tenth of the rate, and with the storm the lowest depth after
it and the days to be back at 9 and at 10. The law's least cost is the cycle's fastest climb back from 7 (Boulder) or 8
(Fredericksburg), worked in the plan. <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked against
runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt12.py <dir>
"""
import sys, os, math, hashlib, datetime as dt, numpy as np
root = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
SHA = {l.split()[1]: l.split()[0] for l in open(os.path.join(here, 'obs5.sha256'))}
Jf = lambda K: 1 - (math.sin(math.pi / (2 * K)) / (math.pi / (2 * K))) ** 2
DAY = 86400; NDAYS = 366
LAST = {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
KS = (1, 2, 3, 5, 10, 20, 30); lg = np.log10([1 / k for k in KS])
STORM = {'BOU': (dt.date(2024, 5, 10), 2), 'FRD': (dt.date(2024, 10, 10), 1)}  # first day out, days out
RUN11 = {'BOU': (10.056, 9.876, 9.724, 9.493, 9.005, 8.765, 8.553), 'FRD': (10.247, 10.034, 10.008, 9.863, 9.519, 8.891, 9.145)}

def load(s):  # as runs/byt/byt11.py
    F = []
    for m in range(1, 13):
        for h in ('abc' if LAST[m] == 31 else 'ab'):
            name = f'{s}/2024-{m:02d}-{h}.txt'; raw = open(os.path.join(root, 'obs-' + name), 'rb').read()
            assert hashlib.sha256(raw).hexdigest() == SHA[name], name
            lines = raw.decode().splitlines(); hd = [l for l in lines if l.startswith('DATE')][0].split()
            col = hd.index(s + 'F'); F += [float(l.split()[col]) for l in lines if l.startswith('2024')]
    F = np.array(F); assert F.size == NDAYS * DAY, (s, F.size); bad = F > 99990
    odd = ~bad & (np.abs(F - np.median(F[~bad])) > 1000); bad = bad | odd
    e = np.diff(np.r_[0, bad.astype(int), 0]); b0 = np.nonzero(e == 1)[0]; e0 = np.nonzero(e == -1)[0]
    cut = [x for i in np.nonzero(e0 - b0 > DAY)[0] for x in (b0[i], e0[i])]; cut = [0] + cut + [F.size]
    a, z = max(((cut[k], cut[k + 1]) for k in range(0, len(cut), 2)), key=lambda q: q[1] - q[0])
    F = F[a:z].copy(); bad = bad[a:z]; idx = np.nonzero(bad)[0]; good = np.nonzero(~bad)[0]
    for i in idx: F[i] = F[i - 1] if i else F[good[0]]
    return F, a

def rule(F):  # run 10's rule, as runs/byt/byt11.py
    J = np.nonzero(np.abs(np.diff(F)) > 20)[0] + 1; bad = np.zeros(F.size, bool); cl = []
    for i in J:
        if cl and i - cl[-1][1] < 300: cl[-1][1] = i
        else: cl.append([i, i])
    for a, b in cl: bad[max(a - 300, 0):b + 301] = True
    G = F.copy()
    for i in np.nonzero(bad)[0]: G[i] = G[i - 1] if i else G[np.nonzero(~bad)[0][0]]
    return G

def cycle(u):  # run 11's 'centre' cycle; depth each act
    N = u.size; n = 0; p = 0.5; d = 0.0; dep = np.zeros(N, np.int8)
    for t in range(N):
        x = float(u[t]); n2 = 2.0 ** n
        s2 = math.floor(((x - p) % 1) * 2 * n2); hold = (s2 == 0) or (s2 == 2 * n2 - 1); jn = Jf(n2); dep[t] = n
        if hold:
            d += jn / (1 - jn)
            if round(d) > n: p = x; n += 1
        else:
            d = max(d - 1, 0.0); n -= 1
    return dep

S = {}
for s in ('BOU', 'FRD'):
    F, a = load(s); G = rule(F); m = np.median(F); u = 2 / np.pi * np.arctan(G / m); N = u.size; h = N // 2
    t0 = dt.datetime(2024, 1, 1) + dt.timedelta(seconds=int(a)); day, nd = STORM[s]
    c0 = int((dt.datetime.combine(day, dt.time()) - t0).total_seconds()); c1 = c0 + nd * DAY
    S[(s, 'with')] = u; S[(s, 'without')] = np.r_[u[:c0], u[c1:] - (u[c1] - u[c0 - 1])]; S[s] = (N, h, c0, c1)

def job(a):
    s, name, k = a; return a, cycle(S[(s, name)][::k])

if __name__ == '__main__':
    import multiprocessing as mp
    jobs = sorted([(s, name, k) for s in ('BOU', 'FRD') for name in ('with', 'without') for k in KS], key=lambda a: a[2])
    with mp.get_context('fork').Pool(4) as pool: R = dict(pool.imap_unordered(job, jobs))
    Z = {}
    for s in ('BOU', 'FRD'):
        N, h, c0, c1 = S[s]; w = c1 - c0
        print(f"{s}: second half {h} acts on, storm acts {c0} to {c1}; before it {(c0 - h) / DAY:.2f} days, after it {(N - c1) / DAY:.2f}")
        for name in ('with', 'without'):
            M = {'half': [], 'before': [], 'after': []}
            for k in KS:
                L = N if name == 'with' else N - w; dep = np.repeat(R[(s, name, k)], k)[:L].astype(float)
                M['half'].append(dep[h:].mean()); M['before'].append(dep[h:c0].mean())
                M['after'].append(dep[c1:].mean() if name == 'with' else dep[c0:].mean())
                if name == 'with':
                    after = dep[c0:]; lo = int(after.min()); i = int(np.argmin(after))
                    back = [np.nonzero(after[i:] >= q)[0] for q in (9, 10)]
                    Z[(s, k, 'low')] = (lo, (i / DAY), [float(b[0]) / DAY if b.size else None for b in back])
            for part in ('half', 'before', 'after'):
                sl = float(np.polyfit(lg, M[part], 1)[0]); Z[(s, name, part)] = (M[part], sl)
                print(f"   {name:7s} {part:6s} " + ', '.join(f"1/{k} {v:.3f}" for k, v in zip(KS, M[part])) + f"; slope {sl:.3f}")
        for k in KS:
            lo, at, back = Z[(s, k, 'low')]
            print(f"   with, 1/{k}: lowest after the storm's start {lo}, {at:.2f} days in; back at 9 after {back[0] if back[0] is None else round(back[0], 2)}"
                  f" days, at 10 after {back[1] if back[1] is None else round(back[1], 2)} days")
        cost = [x - y for x, y in zip(Z[(s, 'without', 'after')][0], Z[(s, 'with', 'after')][0])]
        print(f"   storm's cost after it (without - with): " + ', '.join(f"1/{k} {v:+.3f}" for k, v in zip(KS, cost))
              + f"; slope added after it {Z[(s, 'with', 'after')][1] - Z[(s, 'without', 'after')][1]:+.3f},"
              f" over the half {Z[(s, 'with', 'half')][1] - Z[(s, 'without', 'half')][1]:+.3f}")
    same = all(abs(v - r) <= 0.0005 for s in ('BOU', 'FRD') for v, r in zip(Z[(s, 'with', 'half')][0], RUN11[s]))
    before = all(np.array_equal(np.repeat(R[(s, 'with', k)], k)[S[s][1]:S[s][2]], np.repeat(R[(s, 'without', k)], k)[S[s][1]:S[s][2]])
                 for s in ('BOU', 'FRD') for k in KS)
    print('with as run 11:', same, '; before the storm the same both ways:', before)
    B = {'B1': 0.072 <= Z[('BOU', 'with', 'after')][1] - Z[('BOU', 'without', 'after')][1] <= 0.180,
         'B2': 0.958 <= Z[('BOU', 'without', 'half')][1] <= 1.027}
    print(' '.join(f"{k} {'held' if v else 'killed'}" for k, v in B.items()))
