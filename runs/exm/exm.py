# EXM run 1: the plan's rule on the masses (masses.csv), scored against the latest solution.
import sys, math
from statistics import median
import design as D

def run(path, cut, label):
    D.CUT = cut
    P = D.build(path, with_mass=True)
    xs = [[q['x'] for q in p['old']] for p in P]; Ts = [p['T']['x'] for p in P]
    s = D.stats(P, xs, Ts)
    print(f"{label}: N {s['N']}  E1 {s['E1']:.3f}  E2 {s['E2']:.3f}  E3 {s['E3']:.3f} on {s['E3n']}  E4 {s['E4']:.3f}  nominal {s['cnom']:.3f}")
    return P, xs, Ts

P, xs, Ts = run(sys.argv[1], None, 'all')
zw, zm, near, cov2, cov3 = [], [], {}, 0, 0
for p, x, T in zip(P, xs, Ts):
    sv = [q['s'] for q in p['old']]
    w = sum(a / b ** 2 for a, b in zip(x, sv)) / sum(1 / b ** 2 for b in sv)
    sc = math.hypot(p['sw'], p['T']['s'])
    zw.append(abs(w - T) / sc); zm.append(abs(median(x) - T) / sc)
    g = min(len(x), 5); near.setdefault(g, []).append(abs(w - T) < abs(median(x) - T))
q = lambda v, f: sorted(v)[int(f * (len(v) - 1))]
print(f"z_w median {q(zw,.5):.2f} p90 {q(zw,.9):.2f};  z_m median {q(zm,.5):.2f} p90 {q(zm,.9):.2f}")
print(f"z_w<=2 {sum(z<=2 for z in zw)/len(zw):.3f}  z_w<=3 {sum(z<=3 for z in zw)/len(zw):.3f}")
for g in sorted(near): print(f"E1 with n={'5+' if g==5 else g}: {sum(near[g])}/{len(near[g])} = {sum(near[g])/len(near[g]):.3f}")
run(sys.argv[1], 1, 'sigma_T <= sigma_w'); run(sys.argv[1], 2, 'sigma_T <= 2 sigma_w')
