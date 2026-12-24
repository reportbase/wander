"""UTS: how much of the acts' spacing a record gives back. Synthetic streams, true times known; plan plans/uts-plan.md.
A round is once round the read's ring, a quarter turn of the drawn pair. Slots are told by the handover's signs (no angle in the read);
cos and sin are used only to make the paint."""
import numpy as np
N, SEEDS, KS, RHO, WALK = 20000, 5, (2, 8, 64, 256), (5**.5-1)/2, 0.02
WAYS = ('even', 'jittered', 'quickening', 'bursts')
def gaps(way, rng):
    if way == 'even': g = np.ones(N)
    if way == 'jittered': g = rng.lognormal(0, .5, N)
    if way == 'quickening': g = np.linspace(1.5, .5, N)
    if way == 'bursts': g = np.tile(np.r_[np.full(9, .1), 9.1], N//10)
    return g/g.mean()
paint = lambda place: np.exp(1j*np.pi/2*(place % 1))                     # the pair a + ib for a place on the ring, in rounds
def home(z):                                                             # turned back by quarter turns until a > 0, b >= 0
    for _ in range(3): z = np.where((z.real > 0) & (z.imag >= 0), z, z*-1j)
    return z
def slot(z, K):                                                          # which of K = 2^n even slots: one sign a handover
    j = np.zeros(z.shape, int); z = home(z)
    for _ in range(int(np.log2(K))):
        far = z.imag >= z.real; j = 2*j+far; z = z*z; z = np.where(far, z*-1j, z)
    return j
def middle_edge(K):                                                      # the K near edges as pairs, built by halving (roots only)
    e = [1+0j]; step = 1j
    for _ in range(int(np.log2(K))): step = (step+1)/abs(step+1)
    for _ in range(K-1): e.append(e[-1]*step)
    return np.array(e)
def cycle(places, K):
    """places: (streams, acts). Each act read about the kept slot's near edge. Returns the moves in slots, whole rounds left out."""
    E = middle_edge(K); at = np.zeros(len(places), int); out = np.empty(places.shape, int); z = paint(places)
    for i in range(places.shape[1]):
        # the pivot half a hair inside the edge: a thing exactly on an edge goes up
        j = slot(z[:, i]*np.conj(E[at])*(1+1e-13j), K); out[:, i] = j; at = (at+j) % K
    return out
rms = lambda x: np.sqrt(np.mean(np.square(x)))
G = {w: np.array([gaps(w, np.random.default_rng(100+s)) for s in range(SEEDS)]) for w in WAYS}
start = np.random.default_rng(7).random((SEEDS, 1))
ok = dict.fromkeys(('U1', 'U2', 'U3', 'U4', 'U5', 'U6'), True)
def need(u, c):
    if not c: ok[u] = False
    return '' if c else ' <-'

print('CONTROL, true by construction: the record alone, the paint nothing to do with time')
P = np.random.default_rng(1).random((SEEDS, N)); r = cycle(P, 8)
print(f'   four spacings, one record: {all((cycle(P, 8) == r).all() for w in WAYS)}; the moves against the gaps, greatest |correlation| '
      f'{max(abs(np.corrcoef(r[s], G[w][s])[0, 1]) for w in WAYS[1:] for s in range(SEEDS)):.3f} (chance alone about {2.5/N**.5:.3f})')

print('U1 to U4: A SECOND THING THAT TURNS STEADILY. errors in rounds, times K; in brackets what was worked out first')
off = 0
for w in WAYS:
    g = RHO*G[w]; T = start+np.cumsum(g, 1); prev = np.c_[start, T[:, :-1]]
    for K in KS:
        m = cycle(T, K); whole = np.floor(T*K).astype(np.int64); before = np.floor(prev*K).astype(np.int64)
        first = (whole[:, :1]) % K == m[:, :1]                                  # the first act opens at home
        true = np.diff(whole, axis=1); off += (true % K != m[:, 1:]).sum()+(~first).sum()
        rounds = true//K                                                       # crossings of the join since the last act, counted
        told = rounds*K+m[:, 1:]; gK = g[:, 1:]*K
        e = told-gK; f = gK % 1; p = np.sqrt(np.mean(f*(1-f)))
        place = np.cumsum(np.c_[whole[:, :1], told], 1)+.5-T*K; pt = 12**-.5
        n = N//10; a, z = rms(place[:, :n]), rms(place[:, -n:])
        lost = np.mean(gK-m[:, 1:] > K-1); pl = np.mean(np.clip(gK-K+1, 0, 1))
        # the clock: its tick 1/K of a round, its pace fast by one part in 1,000, started by itself
        c = np.floor((T-start)*K*1.001+.37); cg = np.diff(c, axis=1); W = (T[:, -1:]-T[:, :1])*K
        s1, s2 = rms(told/told.sum(1, keepdims=True)-gK/W), rms(cg/cg.sum(1, keepdims=True)-gK/W); amt = np.mean(cg.sum(1, keepdims=True)/W)-1
        q = np.sqrt(np.mean((gK*1.001 % 1)*(1-gK*1.001 % 1)))
        flag = need('U2', abs(rms(e)/p-1) < .03 and abs(rms(place)/pt-1) < .03 and z/a < 1.05)+need('U3', abs(lost-pl) < .01)+need('U4', abs(s2/s1-1) < .03 and abs(amt-.001) < 2e-4)
        print(f'   {w:<10} K {K:>3}: a gap {rms(e):.4f} ({p:.4f}), an act\'s time {rms(place):.4f} ({pt:.4f}), last tenth/first {z/a:.3f} | rounds not counted, lost {lost:.4f} ({pl:.4f}) | clock/second {s2/s1:.4f}, by the same rule {q/p:.4f}, its amount off {amt*1000:.3f} in 1,000{flag}')
need('U1', off <= 16*SEEDS*N/1e4); print(f'   U1: acts whose slot by signs is not the true slot: {off} of {16*SEEDS*N}')

print('U5: EVEN ACTS, A SECOND THING THAT SLOWS TO HALF, A THIRD THAT IS STEADY')
u = np.arange(N)/N; slow = start+RHO*np.cumsum(np.ones(N)*(1-u/2)); steady = start+RHO*np.arange(1, N+1)
for K in KS:
    def told(T):
        d = np.diff(np.floor(T*K).astype(np.int64), axis=1); m = cycle(T, K)[:, 1:]; assert (d % K == m).mean() > .999
        return d//K*K+m
    A, B = told(slow), told(steady); r = A[:, -100:].sum(1)/A[:, :100].sum(1); a = A[:, :100].sum(1)/B[:, :100].sum(1); b = A[:, -100:].sum(1)/B[:, -100:].sum(1)
    c = need('U5', K < 8 or (abs(r-.5).max() < .02 and abs(a-1).max() < .02 and abs(b-.5).max() < .02))
    print(f'   K {K:>3}: the last hundred gaps to the first, as told {r.mean():.4f} (true 1); second to third, first hundred {a.mean():.4f}, last hundred {b.mean():.4f}{c}')

print('U6: A THING THAT WANDERS, THE LAW PUT IN. the time 100 acts took, its error as a share')
for w in WAYS:
    g = G[w]; rng = np.random.default_rng(55); T = 5+start+np.cumsum(WALK*np.sqrt(g)*rng.standard_normal(g.shape), 1)
    K = 256; m = cycle(T, K)[:, 1:]; m = (m+K//2) % K-K//2; q = (m/K)**2-1/(6*K*K)
    q = q[:, :N-100].reshape(SEEDS, -1, 100); t = g[:, 1:N-99].reshape(SEEDS, -1, 100)
    e = q.sum(2)/WALK**2/t.sum(2)-1; p = np.sqrt(np.mean(2*(t**2).sum(2)/t.sum(2)**2))
    c = '' if w == 'bursts' else need('U6', abs(rms(e)/p-1) < .12)
    print(f'   {w:<10}: {rms(e):.4f} ({p:.4f}); lean {e.mean():+.4f}; one gap alone {rms(q/WALK**2/t-1):.3f}{c}')
print('verdict:', ', '.join(f'{k} {"held" if v else "KILLED"}' for k, v in ok.items()))
