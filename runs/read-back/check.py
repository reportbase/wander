"""Draw it, and read it back (read-back.html): what two vantages, each the other's home, leave of points in the plane, and what can
be had back from it.  Exact mathematics on points drawn at random; no evidence about the world.  Seed 25.
Run: python3 -W ignore -I runs/read-back/check.py   (a second or two)"""
import numpy as np
rng = np.random.default_rng(25)

def frame(V, W, way=1):
    u = W - V; L = np.hypot(*u); u = u/L; return V, W, L, u, way*np.array([-u[1], u[0]])
def shares(P, F):
    """each vantage's pair for every point: toward the other one, and to the side both call across"""
    V, W, L, u, w = F; return np.stack([(P-V)@u, (P-V)@w], 1), np.stack([-(P-W)@u, (P-W)@w], 1)
def read(P, F, K):
    return np.stack([np.floor((np.arctan2(s[:, 1], s[:, 0]) % np.pi)/(np.pi/(2*K))).astype(int) for s in shares(P, F)], 1)
def back(k, K):
    """where the middles of two kept places cross, in lengths between the two; none where they never do"""
    a, b = ((k + .5)*np.pi/(2*K)).T; s = np.sin(a+b); told = k.sum(1) + 1 != 2*K
    with np.errstate(all="ignore"): return np.stack([np.cos(a)*np.sin(b)/s, np.sin(a)*np.sin(b)/s], 1), told
V, W = np.array([0., 0.]), np.array([1., 0.])
P = np.stack([rng.uniform(-.6, 1.6, 4000), rng.uniform(.25, 1.8, 4000)], 1)          # the sheet, in lengths between the two

print("1. What the shares leave free: every place unknown, the two vantages' with them")
def left(m):
    x = np.concatenate([V, W, P[:m].ravel()]); f = lambda x: np.concatenate([np.arctan2(s[:, 1], s[:, 0]) for s in shares(x[4:].reshape(-1, 2), frame(x[:2], x[2:4]))])
    J = np.array([(f(x + 1e-6*e) - f(x - 1e-6*e))/2e-6 for e in np.eye(len(x))]).T; s = np.linalg.svd(J, compute_uv=False); return len(x) - int((s > 1e-7*s[0]).sum())
print("   points " + ", ".join(f"{m}: {left(m)}" for m in (1, 2, 5, 20, 60)) + "   (place two, turn one, size one)")

print("2. How many of the places kept change, K = 256")
base = read(P, frame(V, W), 256); t = 2.1; R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); M = np.diag([1., -1.])
for name, f, way in (("moved", lambda x: x + [7.3, -4.1], 1), ("turned", lambda x: x@R.T, 1), ("made 1000 times larger", lambda x: 1000*x, 1), ("in a mirror, the two and their way round with it", lambda x: x@M, -1)):
    print(f"   {name}: {np.mean(read(f(P), frame(f(V), f(W), way), 256) != base):.4f}")
for name, v, w in (("the two alone, turned by 5 degrees about their middle", None, None), ("one of the two alone, a tenth of the length to the side", V, W + [0, .1])):
    if v is None: a = np.radians(5); d = .5*np.array([np.cos(a), np.sin(a)]); v, w = np.array([.5, 0]) - d, np.array([.5, 0]) + d
    print(f"   {name}: {np.mean(read(P, frame(v, w), 256) != base):.4f}")

print("3. How near it comes back, the length between the two being 1")
for K in (4, 8, 16, 64, 256):
    q, told = back(read(P, frame(V, W), K), K); d = np.hypot(*(q-P)[told].T); print(f"   K = {K:3}: off by {np.median(d):.4f} in the middle case, {np.quantile(d, .95):.4f} at 95 in 100; never crossing {np.mean(~told):.4f}")

print("4. Every distance against the same one read back, K = 256: the one factor, and how far any is from it")
q, told = back(read(P, frame(V, W), 256), 256); i, j = rng.integers(0, 4000, (2, 20000)); true = np.hypot(*(P[i]-P[j]).T); got = np.hypot(*(q[i]-q[j]).T); far = true > .3
for length in (1, .7, 1.5): r = length*got[far]/true[far]; print(f"   the length given as {length} of what it is: factor {np.median(r):.4f}, 95 in 100 within {np.quantile(abs(r/length - 1), .95):.4f} of it")
