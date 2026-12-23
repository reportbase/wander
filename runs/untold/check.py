"""What a record cannot tell, counted. A vantage stands somewhere (3 numbers), has a frame, home, across, axis (3
numbers, and one bit for which way round), and reads two shares of each thing in front. Unknown: every thing's place and
every vantage's place and frame. What the shares leave free is the fall in rank of their table of rates. Seed 13."""
import numpy as np
rng = np.random.default_rng(13)
def turn(w):
    n = np.linalg.norm(w); 
    if n == 0: return np.eye(len(w))
    k = w/n; X = np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(n)*X+(1-np.cos(n))*X@X
def table(v, m, dim):
    """rates of every share with every unknown, by hand: share = (across . d)/(home . d), d = thing - place"""
    P = rng.normal(size=(m, dim)); P[:, 0] += 6; C = rng.normal(size=(v, dim)); rows = []
    for i in range(v):
        if dim == 3: R = turn(rng.normal(size=3)*.3)
        else: g = rng.normal()*.3; R = np.array([[np.cos(g), np.sin(g)], [-np.sin(g), np.cos(g)]])
        t = 3 if dim == 3 else 1
        for j in range(m):
            d = R@(P[j]-C[i]); assert d[0] > 0
            for q in range(1, dim):
                dd = np.zeros(dim); dd[q] = 1/d[0]; dd[0] = -d[q]/d[0]**2; g = dd@R
                r = np.zeros(v*(dim+t)+m*dim); o = i*(dim+t); r[o:o+dim] = -g
                r[o+dim:o+dim+t] = np.cross(d, dd) if dim == 3 else [d[0]*dd[1]-d[1]*dd[0]]
                r[v*(dim+t)+j*dim:v*(dim+t)+(j+1)*dim] = g; rows.append(r)
    A = np.array(rows); s = np.linalg.svd(A, compute_uv=False); k = int((s > 1e-9*s[0]).sum())
    gap = s[k-1]/s[k] if k < len(s) and s[k] > 0 else np.inf
    return A.shape[1]-k, gap
print('1. WHAT IS LEFT FREE (count of numbers), things m, vantages v')
for dim, name, least in ((3, 'in space', 7), (2, 'in the plane', 4)):
    for v in (1, 2, 3, 4):
        print(f'   {name}, v = {v}: ' + ', '.join(f'm = {m}: {table(v, m, dim)[0]}' for m in (4, 5, 6, 8, 12, 20)) + (f'   (1 vantage: {least} + (m - 1))' if v == 1 else ''))
print('   smallest gap between the last rate kept and the first lost:', f'{min(table(v, m, 3)[1] for v in (1,2,3) for m in (6, 8, 12)):.1e}')

print('2. THE SAME RECORD: the whole scene moved, turned, resized, or seen in a mirror with its frames')
def read(P, C, F, acts=20, K=2):
    """acts of one bit; across and axis change over every act, a quarter roll about home"""
    out = []
    for c, f in zip(C, F):
        x = (P-c)@f.T; x /= np.linalg.norm(x, axis=1)[:, None]; w = np.zeros(len(P), np.int64)
        for _ in range(acts):
            ph = np.arctan2(x[:, 1], x[:, 0]); q = np.floor(K*ph/np.pi+.5); r = np.hypot(x[:, 0], x[:, 1]); p2 = K*ph-q*np.pi
            w = w*K+(q.astype(int) % K); x = np.stack([r*np.cos(p2), x[:, 2], -r*np.sin(p2)], 1)
        out.append(w)
    return np.array(out)
P = rng.normal(size=(5000, 3)); P[:, 0] += 6; C = rng.normal(size=(3, 3)); F = np.array([turn(rng.normal(size=3)*.3) for _ in range(3)]); base = read(P, C, F)
Q = turn(rng.normal(size=3)); t = rng.normal(size=3)*50; M = np.diag([1, 1, -1.])
for nm, (p, c, f) in {'moved': (P+t, C+t, F), 'turned': (P@Q.T, C@Q.T, F@Q.T), 'resized, 1000 times': (P*1000, C*1000, F),
                      'in a mirror, frames and all': (P@M, C@M, F@M), 'only the frames turned': (P, C, F@Q.T), 'only the frames mirrored': (P, C, np.array([M@g for g in F])),
                      'one vantage moved, the rest not': (P, C+np.outer([1, 0, 0], [0, .5, 0]), F)}.items():
    print(f'   {nm}: records changed {np.mean(read(p, c, f) != base):.4f}')

print('3. HOW THE BITS ARE GROUPED: K = 4 once against K = 2 twice toward one place')
ph = np.arctan(np.abs(rng.standard_cauchy(1_000_000))); u = ph*2/np.pi
one = np.floor(4*u).astype(int); a = np.floor(2*u).astype(int); two = 2*a+np.floor(2*(2*u-a)).astype(int)
print('   the same slot every time:', bool((one == two).all()))
