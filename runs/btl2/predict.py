"""BTL run 2 plan: the predictions, from the turn's weight alone (Y = ln s, density 1/(pi cosh y)). Theory only: no
data, no simulation. Output quoted in plans/btl2-plan.md."""
import mpmath as mp
mp.mp.dps = 25
f = lambda y: 1 / (mp.pi * mp.cosh(y))
F = lambda y: 2 / mp.pi * mp.atan(mp.e ** y)
SIG, TAU = mp.mpf('0.2'), mp.pi / (2 * (4 * mp.mpf('0.04') / mp.pi))
LN10 = mp.log(10)
print(f"tau = {mp.nstr(TAU, 6)} (run 1's); recovery threshold sigma = 0.2; jumps 1, 5, 10 decades")
def table(K, kind):
    edges = [-mp.inf] + [mp.log(mp.tan(j * mp.pi / (2 * K))) for j in range(1, K)] + [mp.inf]
    q, P = [], []
    for a, b in zip(edges, edges[1:]):
        p = F(b) - F(a); P.append(p)
        g = (lambda y: mp.tanh(y)) if kind == 'score' else (lambda y: y)
        q.append(mp.quad(lambda y: g(y) * f(y), [a, 0, b] if a < 0 < b else [a, b]) / p)
    return edges, P, q
def drift(edges, q, e):   # E[q(slot of Y - e)]
    return sum(qj * (F(b + e) - F(a + e)) for qj, a, b in zip(q, edges, edges[1:]))
def stats(K, kind):
    edges, P, q = table(K, kind)
    v = sum(p * x * x for p, x in zip(P, q))
    b = -mp.diff(lambda e: drift(edges, q, e), 0)
    gam = 1 / (TAU * b)
    var = gam * v / (2 * b)
    rec = [mp.quad(lambda e: 1 / (-gam * drift(edges, q, e)), [SIG, d * LN10]) for d in (1, 5, 10)]
    return dict(P=P, q=q, b=b, v=v, gam=gam, rms=mp.sqrt(var), outer=gam * q[-1], rec=rec, I=v if kind == 'score' else None)
logf_rms = mp.sqrt(mp.pi ** 2 / (8 * TAU))
print(f"log filter: steady RMS {mp.nstr(logf_rms, 5)}; recovery tau ln(D/sigma): " +
      ", ".join(mp.nstr(TAU * mp.log(d * LN10 / SIG), 4) for d in (1, 5, 10)))
print(f"rational score (full score, K -> inf): steady RMS {mp.nstr(mp.sqrt(1 / TAU), 5)} (ratio {mp.nstr(mp.sqrt(8) / mp.pi, 4)})")
for kind in ('score', 'log'):
    for K in (2, 4, 8, 16):
        s = stats(K, kind)
        extra = f"; Fisher share 2*I_K = {mp.nstr(2 * s['I'], 5)} against sinc^2(pi/2K) = {mp.nstr(mp.sinc(mp.pi / (2 * K)) ** 2, 5)}" if kind == 'score' else ""
        print(f"{kind:5s} table K = {K:2d}: steady RMS {mp.nstr(s['rms'], 5)} (over log filter {mp.nstr(s['rms'] / logf_rms, 4)}); "
              f"outer step {mp.nstr(s['outer'], 4)} a cycle; recovery " + ", ".join(mp.nstr(r, 4) for r in s['rec']) + extra)
        print(f"      table q_j (ln-steps per unit gain): " + ", ".join(mp.nstr(x, 4) for x in s['q']) + f"; gain {mp.nstr(s['gam'], 5)}")
