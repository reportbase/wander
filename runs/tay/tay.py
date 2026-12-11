# TAY run 1: Taylor's Trinity yield read in levels (plans/tay-plan.md, T1-T4).
# Data: Taylor 1950 II, Table 1 (t in ms, R in m), checked row by row against the paper's scan.
import math, statistics as st, sys
rows = [tuple(map(float, l.split())) for l in open(sys.argv[1]) if l.strip()]
t = [r[0]*1e-3 for r in rows]; R = [r[1] for r in rows]
def slope(xs, ys):
    mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
    return sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
early = [i for i in range(len(t)) if t[i] <= 15e-3]
lt = [math.log(t[i]) for i in early]; lR = [math.log(R[i]) for i in early]
a = slope(lt, lR)
print(f"T1: frames to 15 ms: {len(early)}; slope of ln R on ln t = {a:.4f} (prediction 0.40 +/- 0.02)")
all_ = list(range(len(t)))
print(f"    all {len(t)} frames: slope {slope([math.log(x) for x in t], [math.log(x) for x in R]):.4f}")
# T2: ratios only; rescale R by k, exponent unchanged, energy x k^5
for k in (1.0, 1/3.0, 1000.0):
    print(f"T2: R x {k:g}: slope {slope(lt, [math.log(k*R[i]) for i in early]):.12f}")
rho, S = 1.25, 1.033
kt = 4.184e12
E = [rho*R[i]**5/(S**5*t[i]**2) for i in range(len(t))]
Ee = [E[i] for i in early]
med, mean = st.median(Ee), st.mean(Ee)
print(f"T3: rho = {rho} kg/m^3, S(1.4) = {S}: per-frame E over frames to 15 ms: median {med/kt:.2f} kt, mean {mean/kt:.2f} kt")
print(f"    against 21 kt: {100*(med/kt/21-1):+.1f}%; against Taylor's 16.8 kt (his ton 4.25e9 J: {med/4.25e12:.2f} kt): {100*(med/kt/16.8-1):+.1f}%")
print(f"    against 24.8 kt (Selby et al. 2021): {100*(med/kt/24.8-1):+.1f}%")
print(f"T4: early frames, median vs mean: {100*(mean/med-1):+.2f}%")
print(f"    all frames: median {st.median(E)/kt:.2f} kt, mean {st.mean(E)/kt:.2f} kt, mean/median {100*(st.mean(E)/st.median(E)-1):+.2f}%")
print("    per frame (t ms, R m, E kt):")
for i in range(len(t)): print(f"      {t[i]*1e3:6.2f} {R[i]:6.1f} {E[i]/kt:7.2f}")
# After the run, not a prediction: the slope without the first frame (0.10 ms), which T1's fit leans on.
e2 = early[1:]
print(f"after the run: slope over frames 0.24-15 ms: {slope([math.log(t[i]) for i in e2], [math.log(R[i]) for i in e2]):.4f}")
