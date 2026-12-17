# EXM's design and its bands (R1668): reads only the errors, dates and references
# (design.csv, no mass value), builds the sample by the plan's rule and simulates
# whole samples of its size under the declared errors taken as honest Gaussians.
import csv, sys, math, random, re
from collections import defaultdict
from statistics import median

def ref_key(s):
    m = re.search(r'refstr=([^ >]+)', s)
    return m.group(1) if m else s

CUT = None   # set by the caller: None keeps every planet

def build(path, with_mass=False):
    rows = defaultdict(lambda: defaultdict(list))
    for r in csv.DictReader(open(path)):
        e1, e2 = abs(float(r['pl_bmassjerr1'])), abs(float(r['pl_bmassjerr2']))
        if e1 <= 0 or e2 <= 0 or not r['pl_pubdate']:
            continue
        rec = {'s': (e1 + e2) / 2, 'date': r['pl_pubdate'], 'dflt': r['default_flag'] == '1'}
        if with_mass:
            rec['x'] = float(r['pl_bmassj'])
        rows[r['pl_name']][ref_key(r['pl_refname'])].append(rec)
    planets = []
    for name, refs in rows.items():
        sols = []
        for ref, rs in refs.items():
            d = [q for q in rs if q['dflt']]
            sols.append(min(d or rs, key=lambda q: q['s']))
        if len(sols) < 4:
            continue
        sols.sort(key=lambda q: q['date'])
        if sols[-1]['date'] == sols[-2]['date']:
            continue                      # the latest is not one solution: left out
        old, T = sols[:-1], sols[-1]
        sw = sum(1 / q['s'] ** 2 for q in old) ** -0.5
        if CUT is not None and T["s"] > CUT * sw:
            continue                      # today's value must be at least as precise as the older mean
        planets.append({'name': name, 'old': old, 'T': T, 'sw': sw})
    return planets

def kbest(n):
    best = None
    for k in range(1, n // 2 + 1):
        c = 1 - 2 * sum(math.comb(n, j) for j in range(k)) / 2 ** n
        if c >= 0.6827:
            best = (k, c)
    return best

def stats(planets, xs, Ts):
    near = cov = 0; big = bignear = 0; mcov = 0; cnom = []
    for p, x, T in zip(planets, xs, Ts):
        s = [q['s'] for q in p['old']]
        w = sum(xi / si ** 2 for xi, si in zip(x, s)) / sum(1 / si ** 2 for si in s)
        m = median(x)
        sc = math.hypot(p['sw'], p['T']['s'])
        zw = abs(w - T) / sc
        near += abs(w - T) < abs(m - T)
        cov += zw <= 1
        if zw > 3:
            big += 1; bignear += abs(m - T) < abs(w - T)
        k, c = kbest(len(x)); o = sorted(x)
        mcov += o[k - 1] <= T <= o[len(x) - k]; cnom.append(c)
    N = len(planets)
    return {'N': N, 'E1': near / N, 'E2': cov / N, 'E3n': big,
            'E3': bignear / big if big else float('nan'), 'E4': mcov / N, 'cnom': sum(cnom) / N}

if __name__ == '__main__':
    P = build(sys.argv[1])
    print('planets', len(P), 'older solutions', sum(len(p['old']) for p in P))
    from collections import Counter
    print('n older', sorted(Counter(len(p['old']) for p in P).items()))
    rng = random.Random(20261217); sims = []
    for it in range(2000):
        xs = [[rng.gauss(0, q['s']) for q in p['old']] for p in P]
        Ts = [rng.gauss(0, p['T']['s']) for p in P]
        sims.append(stats(P, xs, Ts))
    for key in ['E1', 'E2', 'E4', 'E3n', 'cnom']:
        v = sorted(s[key] for s in sims)
        print(f"{key}: mean {sum(v)/len(v):.4f}  2.5% {v[49]:.4f}  97.5% {v[1950]:.4f}")
    e3 = [s['E3'] for s in sims if s['E3n'] > 0]
    print('E3 (where any z_w>3):', len(e3), 'samples, mean', round(sum(e3) / len(e3), 4) if e3 else None)
