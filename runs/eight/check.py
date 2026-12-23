"""The seven numbers and the bit: what the dual vantage's figure uses, and which of them the world can contradict.
Every scene here is made by hand; no data. Seed 14."""
import numpy as np
rng = np.random.default_rng(14)
def turn(w):
    n = np.linalg.norm(w); k = w/n; X = np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    return np.eye(3)+np.sin(n)*X+(1-np.cos(n))*X@X
Q = turn(np.array([.7, -1.1, .4])); T = np.array([30., -20., 50.]); M = np.diag([1, 1, -1.]); L = 3.
MOVES = {'moved': (np.eye(3), T, 1), 'turned': (Q, 0*T, 1), 'resized x3': (np.eye(3), 0*T, L), 'in a mirror': (M, 0*T, 1)}
print('1. WHAT DOES EACH MOVE DO TO ONE SPHERE HELD WHOLE (centre, radius)')
# rates of (centre, radius) with the seven small moves about a general point
c, r = np.array([1., 2., 3.]), 2.; G = []
for i in range(3): G.append(np.r_[np.eye(3)[i], 0])
for i in range(3): G.append(np.r_[np.cross(np.eye(3)[i], c), 0])
G.append(np.r_[c, r]); G = np.array(G); k = np.linalg.matrix_rank(G)
print(f'   of seven small moves, {k} change it (its place 3, its radius 1); {7-k} leave it as it was (the turns about its centre), and so does the mirror through its centre')
print('2. WHAT THE FIGURE GIVES, UNDER EACH MOVE (factor; 1 = unchanged)')
P = rng.normal(size=(8, 3))
def gives(P):
    g = P.mean(0); d = np.linalg.norm(P[:, None]-P[None], axis=2); X = P-g
    R = np.sqrt((X**2).sum(1).mean())
    return {'mean distance': d.sum()/56, 'radius about its centre': R, 'area of the sphere': 4*np.pi*R**2, 'volume of the sphere': 4/3*np.pi*R**3,
            'volume of four things, unsigned': abs(np.linalg.det(P[1:4]-P[0])), 'the same, signed': np.linalg.det(P[1:4]-P[0])}
b = gives(P); print('   '+' '*34+''.join(f'{m:>13}' for m in MOVES))
for q in b: print(f'   {q:<34}'+''.join(f'{gives(P@A.T*s+t)[q]/b[q]:>13.6g}' for A, t, s in MOVES.values()))
print("3. CAN THE WORLD TELL? three bodies run on, the moved scene beside the first; the largest gap between their shares")
m0 = np.array([1., 1.2, .8]); X0 = np.array([[1., 0, .1], [-.6, .8, 0], [-.4, -.9, -.2]])*2; V0 = np.array([[0, .5, .1], [-.45, -.25, 0], [.4, -.2, -.05]])
def run(X, V, m, law, n=6000, h=.0015, keep=20):
    """many scenes at once, (scene, body, 3); the pull 1/r^2; 'length' adds a push fading over one unit; 'handed' a push square to the
    approach, one way round, with no length in it. Returns the three sides as shares, along the way"""
    def a(X, V):
        d = X[:, None]-X[:, :, None]; w = V[:, None]-V[:, :, None]; r = np.sqrt((d**2).sum(3)+np.eye(3)); u = m[:, None, :]*(1-np.eye(3))
        f = u/r**3
        if law == 'length': f = f-2*u*np.exp(-r)/r
        A = (f[..., None]*d).sum(2)
        if law == 'handed': A = A+((u/r**4)[..., None]*np.cross(w, d)).sum(2)
        return A
    out = []
    for i in range(n+1):
        if i % keep == 0:
            s = np.stack([np.linalg.norm(X[:, p]-X[:, q], axis=1) for p, q in ((0, 1), (1, 2), (2, 0))], 1); out.append(s/s.sum(1)[:, None])
        k1, l1 = V, a(X, V); k2, l2 = V+h/2*l1, a(X+h/2*k1, V+h/2*l1); k3, l3 = V+h/2*l2, a(X+h/2*k2, V+h/2*l2); k4, l4 = V+h*l3, a(X+h*k3, V+h*l3)
        X = X+h/6*(k1+2*k2+2*k3+k4); V = V+h/6*(l1+2*l2+2*l3+l4)
    return np.array(out).swapaxes(0, 1)
print('   '+' '*34+''.join(f'{m:>13}' for m in MOVES))
mv = [(np.eye(3), 0*T, 1)]+list(MOVES.values())
for law, nm in (('pull', 'a pull alone'), ('length', 'with a push that has a length'), ('handed', 'with a handed push')):
    S = run(np.array([X0@A.T*s+t for A, t, s in mv]), np.array([V0@A.T*s for A, t, s in mv]), np.array([m0*s**3 for A, t, s in mv]), law)
    print(f'   {nm:<34}'+''.join(f'{np.abs(S[k]-S[0]).max():>13.1e}' for k in range(1, 5)))
# left at rest: three unequal bodies in a line, a pull 1/r^2 and a push 1/r^3, whose ratio is a length, put where they balance
def f(r, push=1): return 1/r**2-push/r**3
def bis(g, a, b):
    for _ in range(200):
        c = (a+b)/2; a, b = (c, b) if (g(a) > 0) == (g(c) > 0) else (a, c)
    return a
m = np.array([1., 2., 1.5]); at = lambda R, w: bis(lambda r: f(r)+w/m[1]*f(R), .3, 1.)          # each end balanced by the middle
R = bis(lambda R: at(R, m[2])+at(R, m[0])-R, 1.05, 3.); x0 = np.array([0, at(R, m[2]), R])
def line(x, m, push, n=4000, h=.001):
    def a(x): return np.array([sum(m[j]*np.sign(x[j]-x[i])*f(abs(x[j]-x[i]), push) for j in range(3) if j != i) for i in range(3)])
    v = 0*x; big = 0; q0 = (x[1]-x[0])/(x[2]-x[0])
    for _ in range(n):
        v = v+h/2*a(x); x = x+h*v; v = v+h/2*a(x); big = max(big, abs((x[1]-x[0])/(x[2]-x[0])-q0))
    return big
print(f'   balanced at rest, places {np.round(x0, 4)}: its share moves by {line(x0, m, 1):.1e}')
print(f'   the same three resized x3, the same stuff:       by {line(x0*3, m*27, 1):.1e}')
print(f'   resized x3 and the law\'s own length with it:     by {line(x0*3, m*27, 3):.1e}')
