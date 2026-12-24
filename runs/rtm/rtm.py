"""RTM: the two routes on a moving stream (plans/rtm-plan.md; predictions committed first, 60cc5d8).
MBY's cycle twice on the same streams: P, the paint moved (slots on the stage's grid, an address; a dropped bit keeps
the parent), and V, the pivot moved (the kept slot centred on a pivot moved to the kept half's middle; a dropped bit
doubles the slot about the pivot). Same reads, same credit, same steps. Six drifts, five seeds; 4,000,000 acts, the
last 2,000,000 settled. Run: python3 -I runs/rtm/rtm.py | diff - runs/rtm/run1.txt  (several minutes)."""
import numpy as np
ACTS = 4000000; CH = 20000; SEEDS = 5
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
SIGS = [1e-2, 1e-3, 1e-4, 1e-5, 6.23e-6, 1e-6]
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
sig = np.repeat(np.array(SIGS), SEEDS); R = sig.size
rng = np.random.default_rng(1)
u = rng.uniform(0, 1, R); half = ACTS // 2
circ = lambda x: (x + 0.5) % 1 - 0.5
st = {}
for r in 'PV':
    st[r] = dict(n=np.zeros(R, np.int64), b=np.zeros(R, np.int64), p=np.full(R, 0.5), d=np.zeros(R),
                 sn=np.zeros(R), last=np.full(R, -10 ** 9), nm=np.zeros(R), nb=np.zeros(R), agree=0,
                 hg=np.zeros(R), hh=np.zeros(R))
for c0 in range(0, ACTS, CH):
    dr = rng.standard_normal((CH, R)) * sig
    for i in range(CH):
        t = c0 + i; u = (u + dr[i]) % 1
        for r in 'PV':
            s = st[r]; n = s['n']; n2 = 2.0 ** n; w = 1 / n2
            mid = (s['b'] + 0.5) / n2 if r == 'P' else s['p']
            s2 = np.floor(((u - mid) % 1) * 2 * n2)                       # the read one bit finer about the middle
            hold = (s2 == 0) | (s2 == 2 * n2 - 1)
            truth = (np.floor(u * n2) == s['b']) if r == 'P' else (np.abs(circ(u - s['p'])) < w / 2)
            truth = truth | (n == 0)
            s['agree'] += int(np.sum(hold == truth))
            jn = J(n2)
            if t >= half:
                s['sn'] += n; m = ~hold
                s['nm'] += m; s['nb'] += m & (t - s['last'] <= 3)
                if r == 'V':
                    s['hh'] += hold; s['hg'] += hold & (np.floor(s['p'] * n2) == np.floor(u * n2))
            s['last'] = np.where(~hold, t, s['last'])
            s['d'] = np.where(hold, s['d'] + jn / (1 - jn), np.maximum(s['d'] - 1, 0.0))
            add = hold & (np.rint(s['d']) > n); drop = ~hold
            if r == 'P':
                bit = np.floor(u * 2 * n2).astype(np.int64) & 1
                s['b'] = np.where(add, 2 * s['b'] + bit, np.where(drop, s['b'] // 2, s['b']))
            else:
                side = np.where(circ(u - s['p']) >= 0, 1.0, -1.0)
                s['p'] = np.where(add, (s['p'] + side * w / 4) % 1, s['p'])
            s['n'] = n + add - drop
rs = lambda x: x.reshape(len(SIGS), SEEDS)
print("RTM: the two routes on a moving stream; P the paint moved (an address), V the pivot moved (a record of moves)")
print("sigma     n*     | P mean depth (seeds)                   mean  | V mean depth (seeds)                   mean  | V - P")
D = {}
for r in 'PV': D[r] = rs(st[r]['sn'] / half)
for k, s in enumerate(SIGS):
    print(f"{s:<9.2e} {nstar(s):5.2f}  | " + " ".join(f"{x:5.3f}" for x in D['P'][k]) + f"  {D['P'][k].mean():5.3f} | "
          + " ".join(f"{x:5.3f}" for x in D['V'][k]) + f"  {D['V'][k].mean():5.3f} | {D['V'][k].mean() - D['P'][k].mean():+.3f}")
B = {r: rs(st[r]['nb']).sum(1) / rs(st[r]['nm']).sum(1) for r in 'PV'}
M = {r: rs(st[r]['nm']).sum(1) for r in 'PV'}
print("\nshare of misses within 3 acts of the last miss (settled half; misses counted)")
for k, s in enumerate(SIGS):
    print(f"{s:<9.2e} P {B['P'][k]:.3f} ({int(M['P'][k])})   V {B['V'][k]:.3f} ({int(M['V'][k])})")
G = rs(st['V']['hg']).sum(1) / rs(st['V']['hh']).sum(1)
print("\nV's record of moves read on the grid, floor(p 2^n), the stream's address there, share of V's held acts:")
print("  " + "  ".join(f"{s:.2e}: {g:.3f}" for s, g in zip(SIGS, G)))
for r in 'PV': print(f"count against the truth, {r}: {st[r]['agree']} of {ACTS * R} acts agree")
v = {'R1': all(-0.5 <= D[r][k].mean() - nstar(s) <= 0.25 for r in 'PV' for k, s in enumerate(SIGS)),
     'R2': all(D['V'][k].mean() > D['P'][k].mean() for k in range(len(SIGS))),
     'R3': all(B['V'][k] < B['P'][k] for k in range(len(SIGS))),
     'R4': all(st[r]['agree'] == ACTS * R for r in 'PV')}
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
