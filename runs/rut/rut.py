"""RUT data part (plans/rut-plan.md): Geiger and Marsden's counts against the law in half-slopes, N ~ C (1+s^2)^2/s^4.
Usage: python3 rut.py gm1913.csv > rut.txt. The half-slope s of each angle is computed once from the writer's degrees (R1604)."""
import sys, numpy as np
rows = [l.split(',') for l in open(sys.argv[1]) if l[0] not in '#s']
def half_slope(deg):   # tan(phi/2): the paper's angles are a writer's, turned to a slope once
    return np.tan(np.radians(deg)/2)
kills = []
def judge(n, c, t):
    print(f"  {n}: {t} -> {'ok' if c else 'KILL'}");  kills.append(n) if not c else None
for foil, col in (('silver', 2), ('gold', 3)):
    for ser in ('1', '2'):
        R = [(float(r[1]), float(r[col])) for r in rows if r[0] == ser and r[col].strip()]
        a = np.array([x for x, _ in R]); N = np.array([y for _, y in R]); s = half_slope(a)
        q = N * s**4 / (1 + s**2)**2           # count over the law's shape
        print(f"\n{foil}, series {ser}:")
        for ai, si, Ni, qi in zip(a, s, N, q):
            print(f"  {ai:6.1f} deg  s {si:.4f}  N {Ni:9.1f}  N s^4/(1+s^2)^2 {qi:.4f}")
        j = (a >= 15) & (a <= 150)
        if ser == '2':
            C = np.median(q); print(f"  reported, not judged (its own scale): quotient / median {np.round(q/C, 3)}"); continue
        C = np.median(q[j]); r = q[j]/C
        judge('R1', np.all((r <= 1.5) & (r >= 1/1.5)), f"quotient / median over 15-150: {r.min():.3f} to {r.max():.3f}")
        lo, hi = a[j].argmin(), a[j].argmax(); sj, Nj = s[j], N[j]
        law = ((1 + sj[lo]**2)**2 * sj[hi]**4) / ((1 + sj[hi]**2)**2 * sj[lo]**4)
        obs = Nj[lo]/Nj[hi]
        judge('R2', 0.5 <= obs/law <= 2, f"N(15)/N(150) {obs:.0f} vs the law's {law:.0f} (ratio {obs/law:.3f})")
        slope = np.polyfit(np.log(sj), np.log(q[j]), 1)[0]
        judge('R3', -0.3 <= slope <= 0.3, f"slope of ln quotient on ln s {slope:+.3f}")
        # the counts past the corner and before it, the pi-free ratio, reported
        print(f"  free power of s in the tail (fit of ln N on ln s, s < 0.3): {np.polyfit(np.log(sj[sj<0.3]), np.log(Nj[sj<0.3]), 1)[0]:+.3f} (law: -4 at small s)")
print(f"\nkilled: {sorted(set(kills)) or 'none'}")
