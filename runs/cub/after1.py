"""CUB after run 1 (R1599, worked out after): U's slot 87 is high at every X. It is r = |sigma1/sigma2| just below 2.
On the planes c = 0 (a + b theta, norm a^3 + 2b^3) and b = 0 (a + c theta^2, norm a^3 + 4c^3), r^2 = (1+x)^2/(1-x+x^2)
with x = b theta/a or c theta^2/a, whose largest value is 4, at x = 1: those generators all have r <= 2 and crowd at
its edge, U = 2 log 2 / (3 log eps). This counts them in the slot and takes them out."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cub
from multiprocessing import Pool
if __name__ == '__main__':
    cmax = int(1.3 * cub.P3) + 3; cs = list(range(-cmax, cmax + 1))
    with Pool(4) as pool: got = pool.map(cub.enum, [cs[i::16] for i in range(16)])
    A = np.array(sum((g[0] for g in got), []), float); B = np.array(sum((g[1] for g in got), []), float)
    Cc = np.array(sum((g[2] for g in got), []), float)
    P = A**3 + 2*B**3 + 4*Cc**3 - 6*A*B*Cc
    T = cub.T; W3 = cub.W3
    s1 = A + B*T + Cc*T*T; z = A + B*T*W3 + Cc*T*T*W3*W3
    U = np.log(s1*s1/np.abs(z)**2)/(3*math.log(cub.EPS)); slot = np.floor(256*U).astype(int)
    print(f'r = 2 sits at U = {2*math.log(2)/(3*math.log(cub.EPS)):.6f}, slot {256*2*math.log(2)/(3*math.log(cub.EPS)):.2f}')
    plane = (B == 0) | (Cc == 0)
    print(f'largest U on the planes: {U[plane].max():.6f}')
    for X in (1e5, 1e6, 1e7, 1e8):
        s = P <= X; n = int(s.sum()); e = n/256
        c = np.bincount(slot[s], minlength=256); cp = np.bincount(slot[s & plane], minlength=256)
        co = c - cp; eo = (n - int((s & plane).sum()))/256
        print(f'X={X:.0e}: {int((s&plane).sum())} on the planes ({(s&plane).sum()/n:.4%}); slot 87: {c[87]} (z {(c[87]-e)/math.sqrt(e):.2f}), '
              f'{cp[87]} of them on the planes; without them z {(co[87]-eo)/math.sqrt(eo):.2f}, largest |z| {np.max(np.abs(co-eo))/math.sqrt(eo):.2f}')
