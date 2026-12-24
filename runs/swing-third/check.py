"""Which pairs could a third join? The swing first. Known mechanics, worked again; nothing here is evidence for the stage."""
import sympy as sp, mpmath as mp
mp.mp.dps = 25
x, y, z, t, w = sp.symbols("x y z t omega", real=True)

print("1. A pair with mixture and the change of names already leaves room for a third (symbols)")
J = sp.Matrix([[0, -1], [1, 0]]); p, q, r, u = sp.symbols("p q r u", real=True)
M = sp.Matrix([[p, q], [r, u]])
print("   a step whose K-fold is the change of names J keeps J in place, M J = J M, so:", sp.solve(list(M*J - J*M), [r, u], dict=True)[0], ": M = p + r J")
for K in (2, 3, 5, 8):
    roots = [sp.exp(sp.I*(sp.pi/2 + 2*sp.pi*k)/K) for k in range(K)]
    first = [a for a in roots if 0 < sp.arg(a).evalf() <= sp.pi.evalf()/2]
    print(f"   K = {K}: (p + i r)^K = i has {K} answers, each of size 1; without passing a horizon the step is a turn by", sp.nsimplify(sp.arg(first[0])/(2*sp.pi)), "of a round")
c, s = sp.cos(t), sp.sin(t)
T = sp.Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]])
print("   beside a third, with its share left alone, the same step is a turn of three: T^T T = 1", sp.simplify(T.T*T) == sp.eye(3), ", det", sp.simplify(T.det()))

print()
print("2. The swing whose pull is in proportion: is there a thing with this very pair and a third?")
L = sp.Matrix([x, y, z]); W = sp.Matrix([0, 0, w])
print("   a spinning top or a magnet's pointing, turned about c: (rates of a, b, c) =", tuple(W.cross(L)), ": a and b are each the other's rate, as in the swing, and c stands beside them")
br = lambda f, g: sp.expand(L.dot(sp.Matrix([sp.diff(f, v) for v in L]).cross(sp.Matrix([sp.diff(g, v) for v in L]))))
print("   any of the three can be the one turned about: {a,b}, {b,c}, {c,a} =", br(x, y), br(y, z), br(z, x))
print("   but the swing itself has none: three amounts paired as height and rate leave one over, det of any 3 by 3 such pairing =", sp.Matrix([[0, p, q], [-p, 0, r], [-q, -r, 0]]).det())
print("   two swings side by side: height with its own rate pairs to 1, height with the other's height to 0, and motion keeps both numbers, so those two pairs are never alike")

print()
print("3. Swings whose pull grows as the n-th power of the height: height now, and height a quarter of a round on")
def swing(n):                                                # x'^2 = 1 - x^(n+1), any size: only the pace changes with size
    m = n + 1
    g = lambda v: 2/mp.sqrt(sum((1 - v*v)**i for i in range(m)))         # time per unit of v, x = 1 - v^2, smooth at both ends
    Q = mp.quad(g, [0, 1])
    def time(X): return Q - mp.quad(g, [0, mp.sqrt(1 - X)])
    def at(T): return mp.findroot(lambda X: time(X) - T, (mp.mpf(0), mp.mpf(1)), solver='anderson', tol=1e-30)
    return Q, at, time
for n in (1, 3, 5):
    Q, at, time = swing(n)
    ed = [at(Q*j/8)/at(Q*(8-j)/8) for j in (1, 2, 3)]
    # mixture: x(T + h) = A(h) x(T) + B(h) y(T) for one A, B at every T. A from T = Q (x=1,y=0), B from T = 0 (x=0,y=1): x(T+h) = x(Q-h) x(T) + x(h) y(T)
    worst = max(abs(at(Q*(i+2)/8) - (at(Q*6/8)*at(Q*i/8) + at(Q*2/8)*at(Q*(8-i)/8))) for i in (1, 2, 3, 4, 5))
    print(f"   n = {n}: K = 8 edges in time {', '.join(mp.nstr(e, 4) for e in ed)}, 1, ...; off mixture by up to {mp.nstr(worst, 3)}; nexus halves the quarter round, and a quarter round only changes the names")
Q, at, time = swing(3)
print("   n = 3 is the lemniscate's: quarter round", mp.nstr(Q, 8), "; x^2 + y^2 + x^2 y^2 =", mp.nstr((lambda a, b: a*a + b*b + a*a*b*b)(at(Q*.3), at(Q*.7)), 15))
add = lambda a, b: (a*mp.sqrt(1-b**4) + b*mp.sqrt(1-a**4))/(1 + a*a*b*b)
print("   its heights add by the paper's rule: x(.3Q) + x(.5Q) gives", mp.nstr(add(at(Q*.3), at(Q*.5)), 12), "and x(.8Q) is", mp.nstr(at(Q*.8), 12))
# time spent in the Cauchy's eight slots of x/y: at x = c y the height y has c^2 y^4 + (1 + c^2) y^2 = 1
def when(c): return time(c*mp.sqrt((mp.sqrt((1 + c*c)**2 + 4*c*c) - 1 - c*c)/(2*c*c)))
cut = [mp.mpf(0)] + [when(mp.tan(j*mp.pi/16)) for j in range(1, 5)]
print("   share of its time in the Cauchy's first four of eight slots:", ", ".join(mp.nstr((b-a)/Q, 5) for a, b in zip(cut, cut[1:])), "(even would be 0.125): the thing's paint, not the stage's")

print()
print("4. A real pendulum: between, by how wide it swings. The edge a quarter of the way, 0.41421 where the pull is in proportion")
for deg in (1, 10, 30, 90, 150, 179):
    k = mp.sin(mp.radians(deg)/2); m_ = k*k; Qk = mp.ellipk(m_)
    sn = lambda v: mp.ellipfun('sn', v, m=m_)
    print(f"   out to {deg:3} degrees: {mp.nstr(sn(Qk/4)/sn(3*Qk/4), 6)}")

print()
print("5. Two amplitudes, and a third level beside them (symbols): the chance that the pair's share is under s")
S, P, Rr = sp.symbols("s P R", positive=True)
two = sp.integrate(sp.exp(-P)*(1 - sp.exp(-S**2*P)), (P, 0, sp.oo))
three = sp.integrate(sp.integrate(sp.exp(-P)*(1 - sp.exp(-S**2*P)), (P, 0, sp.oo))*sp.exp(-Rr), (Rr, 0, sp.oo))
print("   two levels", sp.simplify(two), "; three levels", sp.simplify(three), "(states even over all, Born's weight on a plane, R1564)")
