#!/usr/bin/env python3
"""ZNO run 1, the exact part: the cycle's tick on a write that keeps (plans/zno-plan.md, Z1 to Z5).

A decay (or a turning pair) is the paint; each tick a K = 2 write keeps "not yet gone" with Born's weight,
the heat at one slope, and the kept end is home again. After n ticks the kept weight is P(h)^n, so the cycle
reads off the play a rate  rate(h) = -ln P(h) / h  that depends on its own tick h. (h is the tick, a time,
TCK's letter; never the unit relation.)

Fractions and integers where the plan says so; mpmath at 40 digits elsewhere; numpy only for the plain
quadrature the decomposition is checked against. The writer's trigonometric forms appear only as comparisons.

    python3 runs/zno/zno.py > runs/zno/run1.txt
"""
from fractions import Fraction as F
import math, random, sys, time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
KILLS = []
T0 = time.time()


def say(*a):
    print(*a)
    sys.stdout.flush()


def verdict(name, ok, note=""):
    say("  => %s: %s%s" % (name, "held" if ok else "KILLED", ("  (" + note + ")") if note else ""))
    if not ok:
        KILLS.append(name)


# ---------------------------------------------------------------------------------------------------------
# Z1. A turning pair: composition with no write, and a slot kept each tick.
# ---------------------------------------------------------------------------------------------------------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def z1():
    say("Z1. A turning pair. Fine tick slope 1/1024 (the Gaussian integer 1024 + i); a stretch of 1,024 fine ticks.")
    pw = [(1024, 1)]                      # pw[k] = (1024 + i)^(2^k), by squaring: the tick of 2^k fine ticks
    for k in range(10):
        pw.append(gmul(pw[-1], pw[-1]))
    a, b = pw[10]
    kept_nowrite = F(a * a, a * a + b * b)
    writer = mp.cos(1024 * mp.atan(mp.mpf(1) / 1024)) ** 2
    d = abs(mp.mpf(kept_nowrite.numerator) / kept_nowrite.denominator - writer)
    loss_nowrite = 1 - mp.mpf(kept_nowrite.numerator) / kept_nowrite.denominator
    say("  no write: slope after the stretch b/a with a, b integers of %d and %d bits" % (a.bit_length(), b.bit_length()))
    say("  no write: loss %s; against the writer's cos^2(1024 arctan(1/1024)): differs by %s" % (mp.nstr(loss_nowrite, 12), mp.nstr(d, 3)))
    L = []
    say("   k   fine ticks a tick   ticks   loss with a slot kept each tick   L_k / L_(k-1)")
    for k in range(11):
        a, b = pw[k]
        w = F(a * a, a * a + b * b)        # the heat at the tick's slope: 1/(1 + s^2)
        n = 2 ** (10 - k)
        Lk = 1 - w ** n
        L.append(Lk)
        ratio = "" if k == 0 else "%.6f" % float(Lk / L[k - 1])
        say("  %2d   %6d              %5d   %.10e                %s" % (k, 2 ** k, n, float(Lk), ratio))
    mono = all(L[k] < L[k + 1] for k in range(10))
    ratios_ok = all(1.95 <= float(L[k] / L[k - 1]) <= 2.05 for k in range(1, 5))
    L0_ok = abs(float(L[0]) - 9.761e-4) < 0.5e-7
    ok = d < mp.mpf(10) ** -40 and abs(loss_nowrite - mp.mpf("0.70807")) < 1e-4 and mono and ratios_ok and L0_ok
    verdict("Z1", ok, "no write exact to %s, loss %.5f; kept: smaller at every finer tick: %s; L0 = %.4e; ratios k = 1..4 in [1.95, 2.05]: %s"
            % (mp.nstr(d, 2), float(loss_nowrite), mono, float(L[0]), ratios_ok))
    say("  (kept at every fine tick the pair loses %.4e of home over the stretch; untouched it loses %.4f)" % (float(L[0]), float(loss_nowrite)))


# ---------------------------------------------------------------------------------------------------------
# Z2. An amount added each tick: the leapfrog on x'' = -x.
# ---------------------------------------------------------------------------------------------------------
def z2():
    say("\nZ2. An amount added each tick: the leapfrog on x'' = -x from (1, 0), in fractions, to T = 1.")
    target = (mp.cos(1), -mp.sin(1))
    dist, inv_ok, th_ok = [], True, True
    say("   k   tick h      ticks   invariant kept exactly   distance from (cos 1, -sin 1)   ratio to next finer   (theta_h/h - 1)/(h^2/24)")
    rows = []
    for k in range(7):
        h = F(2 ** k, 1024)
        n = 1024 // 2 ** k
        x, v = F(1), F(0)
        inv0 = x * x * (1 - h * h / 4) + v * v
        for _ in range(n):
            v = v - h / 2 * x
            x = x + h * v
            v = v - h / 2 * x
        inv1 = x * x * (1 - h * h / 4) + v * v
        same = inv0 == inv1
        inv_ok = inv_ok and same
        xm, vm = mp.mpf(x.numerator) / x.denominator, mp.mpf(v.numerator) / v.denominator
        dd = mp.sqrt((xm - target[0]) ** 2 + (vm - target[1]) ** 2)
        hm = mp.mpf(h.numerator) / h.denominator
        th = mp.acos(1 - hm * hm / 2)
        q = (th / hm - 1) / (hm * hm / 24)
        if k <= 4:
            th_ok = th_ok and abs(q - 1) < 0.01
        dist.append(dd)
        rows.append((k, h, n, same, dd, q))
    for i, (k, h, n, same, dd, q) in enumerate(rows):
        r = "" if i == 0 else "%.5f" % float(dd / dist[i - 1])
        say("  %2d   %-9s  %5d   %-5s                    %s               %-8s              %.6f" % (k, str(h), n, same, mp.nstr(dd, 8), r, float(q)))
    ratios_ok = all(3.95 <= float(dist[k] / dist[k - 1]) <= 4.05 for k in range(1, 5))
    verdict("Z2", inv_ok and ratios_ok and th_ok, "invariant exact: %s; error by 4 a halving (k = 1..4): %s; h^2/24 within 1%%: %s" % (inv_ok, ratios_ok, th_ok))


# ---------------------------------------------------------------------------------------------------------
# Z3. The Cauchy map in energy: the tick does not matter.
# ---------------------------------------------------------------------------------------------------------
def z3():
    say("\nZ3. The Cauchy map in energy (half-width 1/2, so Gamma = 1), its transform by direct quadrature.")
    g = mp.mpf(1) / 2
    worst = mp.mpf(0)
    say("   tick h (lifetimes)   P(h) by quadrature          rate(h)/Gamma - 1")
    for h in ("0.001", "0.01", "0.1", "1", "10", "30"):
        hm = mp.mpf(h)
        f = lambda E: (g / mp.pi) / (E * E + g * g) * mp.cos(E * hm)
        a = 2 * mp.quadosc(f, [0, mp.inf], omega=hm)
        P = a * a
        dev = -mp.log(P) / hm - 1
        worst = max(worst, abs(dev))
        say("   %-8s             %s   %s" % (h, mp.nstr(P, 20), mp.nstr(dev, 3)))
    verdict("Z3", worst < mp.mpf(10) ** -10, "largest |rate/Gamma - 1| = %s" % mp.nstr(worst, 3))


# ---------------------------------------------------------------------------------------------------------
# Z4. A threshold and a cutoff.
# ---------------------------------------------------------------------------------------------------------
class Model:
    def __init__(self, name, p, E0, L):
        self.name, self.p, self.E0, self.L = name, mp.mpf(p), mp.mpf(E0), mp.mpf(L)
        self.g = mp.mpf(1) / 2
        self.pts = sorted(set([mp.mpf(0)] + [self.E0 * mp.mpf(x) for x in ("0.25", "0.5", "0.8")]
                              + [self.E0 + mp.mpf(x) for x in (-20, -8, -3, -1, 0, 1, 3, 8, 20)]
                              + [self.E0 * 2, self.E0 * 4, self.L / 2, self.L, 3 * self.L, 8 * self.L, 20 * self.L, 60 * self.L, 120 * self.L]))
        self.pts = [x for x in self.pts if x >= 0]
        raw = lambda E: E ** self.p * mp.e ** (-E / self.L) / ((E - self.E0) ** 2 + self.g ** 2)
        self.N = mp.quad(raw, self.pts)
        self.rho = lambda E: raw(E) / self.N
        m1 = mp.quad(lambda E: E * self.rho(E), self.pts)
        m2 = mp.quad(lambda E: E * E * self.rho(E), self.pts)
        self.dE2 = m2 - m1 * m1
        E1 = self.E0 - 1j * self.g
        self.Z = (mp.pi / self.g) * (E1 ** self.p * mp.e ** (-E1 / self.L)) / self.N
        self.c0 = 1 / (self.N * (self.E0 ** 2 + self.g ** 2))
        self.lnZ2 = 2 * mp.log(abs(self.Z))

    def pole(self, t):
        return self.Z * mp.e ** (-1j * self.E0 * t - self.g * t)

    def back(self, t):
        """b(t) = -i * integral over y of rho(-iy) e^(-yt): the fall down the negative imaginary axis."""
        p, L, E0, g, N = self.p, self.L, self.E0, self.g, self.N
        ph = mp.e ** (-1j * mp.pi * p / 2)
        f = lambda y: (y ** p) * ph * mp.e ** (1j * y / L) / (N * ((-1j * y - E0) ** 2 + g * g)) * mp.e ** (-y * t)
        ymax = 90 / t
        pts = set([mp.mpf(0), ymax] + [mp.mpf(x) / t for x in ("0.05", "0.3", "1", "3", "8", "20", "45")])
        for x in (E0 / 4, E0, 4 * E0):
            if x < ymax:
                pts.add(x)
        k = 1
        while k * mp.pi * L < ymax and k < 300:        # the cutoff's slow turn along the axis
            pts.add(k * mp.pi * L)
            k += 1
        return -1j * mp.quad(f, sorted(pts))

    def a_direct(self, t):
        """the real-axis integral itself, for ticks short enough that it does not turn much"""
        return mp.quad(lambda E: self.rho(E) * mp.e ** (-1j * E * t), self.pts)

    def a(self, t):
        t = mp.mpf(t)
        if t * self.L <= 2:
            return self.a_direct(t)
        return self.pole(t) + self.back(t)

    def rate(self, h):
        h = mp.mpf(h)
        return -mp.log(abs(self.a(h)) ** 2) / h

    def a_plain(self, t):
        """plain trapezoid on the real axis in float64, the check on the decomposition"""
        p, E0, L, g = float(self.p), float(self.E0), float(self.L), 0.5
        top, step, acc, chunk = 45.0 * L, 0.004, 0j, 4_000_000
        n = int(top / step)
        norm = 0.0
        for s in range(0, n, chunk):
            E = (np.arange(s, min(s + chunk, n) + 1)) * step
            w = E ** p * np.exp(-E / L) / ((E - E0) ** 2 + g * g)
            acc += np.trapezoid(w * np.exp(-1j * E * t), dx=step)
            norm += np.trapezoid(w, dx=step)
        return acc / norm


def z4():
    say("\nZ4. A Cauchy map given a threshold and a cutoff: rho(E) = E^p e^(-E/L) / (N ((E - E0)^2 + 1/4)) on E > 0; time in lifetimes.")
    sets = [("A", "0.5", 100, 1000), ("B", "1.5", 100, 1000), ("C", "0.5", 10, 100), ("D", "0.5", 1000, 10000), ("S", "0.5", 30, 300)]
    tL_pred = {"A": 38.0, "B": 55.5, "C": 25.0, "D": 50.0}
    edge_guess = {"C": 3.5, "A": 0.35, "D": 0.035}
    M = {}
    for name, p, E0, L in sets:
        M[name] = Model(name, p, E0, L)
        m = M[name]
        say("  set %s: p = %s, E0 = %s, L = %s:  spread dE = %s,  |Z| = %s,  ln|Z|^2 = %s,  c0 = %s"
            % (name, p, E0, L, mp.nstr(mp.sqrt(m.dE2), 8), mp.nstr(abs(m.Z), 12), mp.nstr(m.lnZ2, 8), mp.nstr(m.c0, 6)))

    # the decomposition against plain quadrature
    say("\n  The decomposition (pole + fall down the axis) against plain quadrature of the real-axis integral:")
    dec_ok = True
    for name in ("A", "B", "C", "D", "S"):
        m = M[name]
        for t in (0.3, 1.0):
            a1 = m.pole(mp.mpf(t)) + m.back(mp.mpf(t))
            a2 = m.a_plain(t)
            d = abs(complex(a1) - a2)
            dec_ok = dec_ok and d < 1e-6
            say("   set %s  t = %.1f:  |difference| = %.2e" % (name, t, d))
    declared = {"0.0001": 0.01478, "0.001": 0.14417, "0.01": 0.63969, "0.1": 0.86906, "1": 0.98851, "3": 0.99613, "10": 0.99886, "20": 0.99885}
    s_ok = True
    say("  set S against the rates declared in the plan:")
    for h, want in declared.items():
        got = float(M["S"].rate(h))
        good = abs(got - want) < 5e-4 * max(want, 0.1) + 5e-6
        s_ok = s_ok and good
        say("   tick %-7s rate %.5f   declared %.5f   %s" % (h, got, want, "" if good else "<-- differs"))
    verdict("Z4 decomposition", dec_ok and s_ok, "against plain quadrature to 1e-6: %s; S's declared rates to four figures: %s" % (dec_ok, s_ok))

    # short ticks
    say("\n  Short ticks: rate(h) / (h dE^2) at h = 0.01 / L")
    short_ok = True
    for name in ("A", "B", "C", "D"):
        m = M[name]
        h = mp.mpf("0.01") / m.L
        q = m.rate(h) / (h * m.dE2)
        short_ok = short_ok and abs(q - 1) < 1e-3
        say("   set %s  h = %s:  %s" % (name, mp.nstr(h, 4), mp.nstr(q, 10)))
    verdict("Z4 short ticks", short_ok, "within 0.1% of 1 on A to D")

    # the plateau
    say("\n  The plateau: (Gamma - rate(h)) h against ln|Z|^2 from the formula")
    plat_ok, pos_ok = True, True
    for name in ("A", "B", "D", "C", "S"):
        m = M[name]
        pos_ok = pos_ok and m.lnZ2 > 0
        for h in (1, 3, 10):
            c = (1 - m.rate(h)) * h
            q = c / m.lnZ2
            if name in ("A", "B", "D"):
                plat_ok = plat_ok and abs(q - 1) < 0.02
            say("   set %s  h = %-3d: (1 - rate) h = %s   / ln|Z|^2 = %s%s" % (name, h, mp.nstr(c, 8), mp.nstr(q, 8), "" if name in ("A", "B", "D") else "   (reported)"))
    verdict("Z4 plateau", plat_ok and pos_ok, "within 2%% on A, B, D at h = 1, 3, 10: %s; ln|Z|^2 positive on every set: %s" % (plat_ok, pos_ok))

    # long ticks
    say("\n  Long ticks: the crossover t_L (the last time the pole's size exceeds the background's), and the fall past it")
    long_ok = True
    tL = {}
    for name in ("A", "B", "C", "D"):
        m = M[name]
        f = lambda t: abs(m.pole(mp.mpf(t))) - abs(m.back(mp.mpf(t)))
        t, last = 5.0, None
        while t <= 120.0:
            if f(t) > 0:
                last = t
            t += 0.5
        lo, hi = last, last + 0.5
        for _ in range(40):
            mid = (lo + hi) / 2
            if f(mid) > 0:
                lo = mid
            else:
                hi = mid
        tL[name] = lo
        ts = mp.mpf(lo) + 20
        P = abs(m.a(ts)) ** 2
        want = (m.c0 * mp.gamma(m.p + 1)) ** 2
        q = P * ts ** (2 * (m.p + 1)) / want
        e = mp.mpf("0.01")
        slope = (mp.log(abs(m.a(ts * (1 + e))) ** 2) - mp.log(abs(m.a(ts * (1 - e))) ** 2)) / (mp.log(1 + e) - mp.log(1 - e))
        want_slope = -2 * (m.p + 1)
        good = abs(lo - tL_pred[name]) <= 2 and abs(q - 1) < 0.05 and abs(slope - want_slope) < 0.05
        long_ok = long_ok and good
        say("   set %s: t_L = %.3f (predicted %.1f);  at t_L + 20: P t^(2(p+1)) / (c0 Gamma(p+1))^2 = %s;  slope of ln P in ln t = %s (predicted %s)%s"
            % (name, lo, tL_pred[name], mp.nstr(q, 8), mp.nstr(slope, 7), mp.nstr(want_slope, 3), "" if good else "   <-- outside"))
    verdict("Z4 long ticks", long_ok, "t_L within 2 of the predicted; the power law's size within 5% and its slope within 0.05")

    # the window
    say("\n  The window: the ticks at which rate(h) is within 1% of Gamma.")
    say("  Near the top the pole and the background beat at E0, so two upper edges are given: the last tick up to which")
    say("  every phase of the beat is within 1% (the solid window), and the last tick at which any phase is.")
    win_ok, edges = True, {}
    for name in ("C", "A", "D", "B"):
        m = M[name]
        # lower edge: scan up from the Zeno side until within 1% and staying so
        hs = [mp.mpf(10) ** (mp.mpf(i) / 40) for i in range(-160, 41)]        # 1e-4 .. 10
        within = [abs(m.rate(h) - 1) <= mp.mpf("0.01") for h in hs]
        lower = None
        for i in range(len(hs)):
            if all(within[i:]):
                lower = hs[i]
                break
        if lower is not None and lower > hs[0]:
            lo, hi = lower / mp.mpf(10) ** (mp.mpf(1) / 40), lower
            for _ in range(30):
                mid = mp.sqrt(lo * hi)
                if abs(m.rate(mid) - 1) <= mp.mpf("0.01"):
                    hi = mid
                else:
                    lo = mid
            lower = hi
        # upper edges, from the sizes of the pole and the background (worst and best phase of the beat)
        def dev(t, sign):
            pz, bz = abs(m.pole(mp.mpf(t))), abs(m.back(mp.mpf(t)))
            P = (pz + sign * bz) ** 2
            return abs(-mp.log(P) / t - 1)
        def none_phase(t):          # the nearest any phase comes to Gamma at tick t
            pz, bz = abs(m.pole(mp.mpf(t))), abs(m.back(mp.mpf(t)))
            lo_r, hi_r = -mp.log((pz + bz) ** 2) / t, (-mp.log((pz - bz) ** 2) / t if pz != bz else mp.inf)
            if lo_r <= 1 <= hi_r:
                return mp.mpf(0)
            return min(abs(lo_r - 1), abs(hi_r - 1))
        t, solid, anyp = 10.0, None, None
        while t <= tL[name] + 15:
            if dev(t, -1) <= 0.01 and dev(t, +1) <= 0.01:
                solid = t
            if none_phase(t) <= 0.01:
                anyp = t
            t += 0.05
        edges[name] = (lower, solid, anyp)
        say("   set %s: lower edge %s lifetimes (100 ln|Z|^2 = %s, ratio %s);  upper edge: solid %.2f, any phase %.2f;  t_L = %.2f"
            % (name, mp.nstr(lower, 6), mp.nstr(100 * m.lnZ2, 6), mp.nstr(lower / (100 * m.lnZ2), 5), solid, anyp, tL[name]))
    up_ok = all(abs(edges[n][1] - tL[n]) <= 3 for n in ("C", "A", "D", "B"))
    up_any = all(abs(edges[n][2] - tL[n]) <= 3 for n in ("C", "A", "D", "B"))
    widen = edges["C"][0] > edges["A"][0] > edges["D"][0] and edges["C"][1] < edges["A"][1] < edges["D"][1]
    say("   upper edge within 3 lifetimes of t_L: by the solid window %s; by any phase %s" % (up_ok, up_any))
    say("   along C, A, D the lower edge falls and the upper rises: %s" % widen)
    say("   lower edge over 100 ln|Z|^2 (no band was declared for it): " + ", ".join("%s %s" % (n, mp.nstr(edges[n][0] / (100 * M[n].lnZ2), 5)) for n in ("C", "A", "D", "B")))
    verdict("Z4 window", up_ok and widen, "the solid window's upper edge within 3 of t_L: %s; widening along C, A, D: %s" % (up_ok, widen))
    guess_ok = all(edge_guess[n] / 1.5 <= float(edges[n][0]) <= edge_guess[n] * 1.5 for n in ("C", "A", "D"))
    say("   the guess for the lower edges (3.5, 0.35, 0.035 lifetimes, within a factor 1.5): " + ", ".join("%s %.4f" % (n, float(edges[n][0])) for n in ("C", "A", "D")))
    verdict("Z4g (the guess, killed alone)", guess_ok)

    # reported: does the rate exceed Gamma anywhere (the anti-Zeno effect)?
    say("\n  Reported, not a kill: the largest rate(h)/Gamma below the crossover, on a grid of ticks from 1e-5 to t_L - 5")
    for name in ("A", "B", "C", "D"):
        m = M[name]
        best, where = mp.mpf(0), None
        for i in range(-200, 1):
            h = (tL[name] - 5) * mp.mpf(10) ** (mp.mpf(i) / 30)
            r = m.rate(h)
            if r > best:
                best, where = r, h
        say("   set %s: largest rate/Gamma = %s at h = %s lifetimes  (%s)" % (name, mp.nstr(best, 10), mp.nstr(where, 5), "exceeds Gamma" if best > 1 else "never exceeds Gamma"))

    say("\n  The cycle's rate over Gamma against its tick (lifetimes):")
    grid = ["1e-6", "1e-5", "1e-4", "1e-3", "0.01", "0.03", "0.1", "0.3", "1", "3", "10", "20", "30", "40", "50", "60", "80", "100"]
    say("   tick      " + "".join("%-12s" % ("set " + n) for n in ("A", "B", "C", "D")))
    for h in grid:
        say("   %-8s  " % h + "".join("%-12s" % mp.nstr(M[n].rate(h), 6) for n in ("A", "B", "C", "D")))


# ---------------------------------------------------------------------------------------------------------
# Z5. The least tick.
# ---------------------------------------------------------------------------------------------------------
def z5():
    say("\nZ5. The least tick: no state reaches its horizon sooner than (pi/2) / E (units with hbar = 1).")
    rng = random.Random(20261218)
    bad1 = bad2 = 0
    closest = 1.0
    for _ in range(1000):
        n = rng.randint(2, 12)
        E = np.array([0.0] + [rng.uniform(0, 10) for _ in range(n - 1)])
        w = np.array([rng.expovariate(1.0) for _ in range(n)])
        w /= w.sum()
        Em = float((w * E).sum())
        sd = float(np.sqrt((w * E * E).sum() - Em * Em))
        t = np.linspace(0, 20, 2001)[1:]
        a = (w[None, :] * np.exp(-1j * np.outer(t, E))).sum(axis=1)
        bad1 += int(np.sum(a.real < 1 - (2 / np.pi) * (Em * t + np.abs(a.imag)) - 1e-12))
        tmax = (np.pi / 2) / max(Em, sd)
        tt = np.linspace(0, tmax, 2001)[1:-1]
        aa = np.abs((w[None, :] * np.exp(-1j * np.outer(tt, E))).sum(axis=1))
        bad2 += int(np.sum(aa <= 1e-12))
        closest = min(closest, float(aa.min()))
    say("  1,000 seeded spectra: violations of Re a(t) >= 1 - (2/pi)(E t + |Im a(t)|): %d;  zeros of |a| below (pi/2)/max(E, spread): %d  (smallest |a| met: %.4f)" % (bad1, bad2, closest))
    dE = mp.mpf(3)
    t = mp.pi / dE
    a = (1 + mp.e ** (-1j * dE * t)) / 2
    Em = dE / 2
    say("  the pair in equal parts, gap 3: |a| at t = (pi/2)/E is %s;  at half that time the kept weight is %s (the corner, a fair bit)"
        % (mp.nstr(abs(a), 3), mp.nstr(abs((1 + mp.e ** (-1j * dE * t / 2)) / 2) ** 2, 30)))
    verdict("Z5", bad1 == 0 and bad2 == 0 and abs(a) < mp.mpf(10) ** -30 and abs(t - (mp.pi / 2) / Em) < mp.mpf(10) ** -35)


if __name__ == "__main__":
    say("ZNO run 1, exact part (plans/zno-plan.md). mpmath %s, %d digits.\n" % (mp.__version__, mp.mp.dps))
    z1()
    z2()
    z3()
    z4()
    z5()
    say("\nKilled: %s." % (", ".join(KILLS) if KILLS else "none"))
    say("(%.0f s)" % (time.time() - T0))
