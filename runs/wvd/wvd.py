"""WVD: Iinuma et al. 2011's Fig. 2 read from its vectors, tested as the far reading 1/s (plans/wvd-plan.md).
python3 runs/wvd/wvd.py /path/to/figure2.eps"""
import re, sys, json, numpy as np
s = open(sys.argv[1], encoding='latin-1').read()
B = [tuple(map(float, t)) for t in re.findall(r'@rax (?:%Note: Object\n)?([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) @E', s)]
xt = [105.41, 171.37, 237.33, 303.41, 369.38, 435.34, 501.3]; xv = [-60, -40, -20, 0, 20, 40, 60]   # bottom ticks, labels
yt = [474.44, 516.34, 558.36, 600.26, 642.16, 684.18, 726.07]; yv = [-30, -20, -10, 0, 10, 20, 30]
ax, bx = np.polyfit(xt, xv, 1); ay, by = np.polyfit(yt, yv, 1)
resx = max(abs(np.polyval([ax, bx], xt) - xv)); resy = max(abs(np.polyval([ay, by], yt) - yv))
mk = [((a+c)/2, (b+d)/2) for a, b, c, d in B if 5.5 < c-a < 6.6 and 5.5 < d-b < 6.6]
mk = [m for m in mk if not (m[0] > 350 and m[1] > 685)]               # the legend's marker
pts = sorted((ax*x + bx, ay*y + by) for x, y in mk)
out = []
def say(*a):
    line = ' '.join(str(x) for x in a); print(line); out.append(line)
say(f'W1: {len(pts)} markers; tick fits worst residual {resx:.3f} deg, {resy:.3f} in A_w')
for p, a in pts: say(f'  phi {p:7.2f}  A_w {a:8.3f}  A_w*tan(phi) {a*np.tan(np.radians(p)):7.3f}')
far = [(p, a) for p, a in pts if abs(p) >= 4]
prod = np.array([a*np.tan(np.radians(p)) for p, a in far])
say(f'W2: |phi| >= 4: {len(far)} points, median A_w*tan(phi) {np.median(prod):.3f}, worst |.-1| {max(abs(prod-1)):.3f}',
    'ok' if abs(np.median(prod)-1) <= 0.10 and max(abs(prod-1)) <= 0.35 else 'KILLED')
pairs = []
for p, a in pts:
    for q, b in pts:
        if p > 0 and abs(q + p) < 0.6: pairs.append(abs(a + b)/abs(a))
say(f'W3: {len(pairs)} pairs, median |A(phi)+A(-phi)|/|A| {np.median(pairs) if pairs else float("nan"):.3f}',
    'ok' if pairs and np.median(pairs) < 0.15 else 'KILLED')
near = [(p, a) for p, a in pts if abs(p) < 4]
w4 = all(abs(a) < abs(1/np.tan(np.radians(p))) for p, a in near if abs(p) > 1e-6)
say(f'W4: {len(near)} points with |phi| < 4, all below |1/tan phi|: {w4}', 'ok' if w4 else 'KILLED')
json.dump([[round(p, 3), round(a, 4)] for p, a in pts], open('runs/wvd/iinuma-fig2.json', 'w'))
open('runs/wvd/run1.txt', 'w').write('\n'.join(out) + '\n')
