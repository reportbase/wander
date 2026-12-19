"""ERA run 1, the exact part (plans/era-plan.md): X1 to X5 in fractions.

    python3 runs/era/era.py > runs/era/run1.txt

A pair on two ways, a and b, in equal parts; a third party whose two states stand either side of their midline at the
half-slope tφ; a later K = 2 read of the third party at a pivot at slope τ from the midline; in X5 a fourth party that
meets the third. Every state is a vector or a matrix of fractions, left unnormalised so that no root is taken; a read
is a contraction with the pivot's own vector; a share, a contrast and a lean are ratios of the entries. No root and no
transcendental call until the last table, which is reported only and says so.
"""
import itertools
import math
import random
from fractions import Fraction as F

KILLS = []


def say(*a):
    print(*a)


def verdict(name, bad, n, note=""):
    say("  => %s: %s (%d of %d cases not equal as fractions)%s" % (name, "held" if not bad else "KILLED", bad, n,
                                                                ("  " + note) if note else ""))
    if bad:
        KILLS.append(name)


# ---------------------------------------------------------------------------------------------- the states

def joint(ma, mb):
    """The pair on a and b in equal parts, the third party in ma on a and mb on b: one vector, (a·M, a·M⊥, b·M,
    b·M⊥)."""
    return [ma[0], ma[1], mb[0], mb[1]]


def outer(x):
    return [[p * q for q in x] for p in x]


def add(A, B, wa=1, wb=1):
    return [[wa * p + wb * q for p, q in zip(ra, rb)] for ra, rb in zip(A, B)]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def pure(tphi):
    return outer(joint((F(1), tphi), (F(1), -tphi)))


def mixed(tphi, s):
    """The third party of purity s: the state above in the share (1 + s)/2, the one square to it in (1 − s)/2, both
    turned the same way by the plate."""
    other = outer(joint((tphi, F(-1)), (tphi, F(1))))
    return add(pure(tphi), other, (1 + s) / 2, (1 - s) / 2)


def met(tphi, us):
    """A fourth party meets the third on its corner slots, M + M⊥ and M − M⊥, once for each u in us: its two states
    (1, u) and (1, −u), their overlap (1 − u²)/(1 + u²). Every meeting is carried as its own party and then left
    unread: the sum over what each might hold."""
    rho = [[F(0)] * 4 for _ in range(4)]
    for bits in itertools.product((0, 1), repeat=len(us)):
        fp = fm = F(1)
        for b, u in zip(bits, us):
            if b:
                fp *= u
                fm *= -u
        vec = []
        for al, be in ((F(1), tphi), (F(1), -tphi)):
            kp, km = (al + be) / 2 * fp, (al - be) / 2 * fm
            vec += [kp + km, kp - km]
        rho = add(rho, outer(vec))
    return rho


def unsorted(rho):
    """The pair with the third party not read: its contrast."""
    ab = rho[0][2] + rho[1][3]
    return 2 * ab / trace(rho)


def read(rho, tau):
    """The K = 2 read of the third party at the pivot at slope tau: its two slots (1, tau) and (tau, −1). For each,
    the share, the half's signed contrast and its signed lean; None where the share is nothing."""
    out = []
    for r in ((F(1), tau), (tau, F(-1))):
        def el(i, j):
            return sum(r[m] * rho[2 * i + m][2 * j + n] * r[n] for m in (0, 1) for n in (0, 1))
        aa, bb, ab = el(0, 0), el(1, 1), el(0, 1)
        tr = aa + bb
        share = tr / (trace(rho) * (1 + tau * tau))
        out.append(None if tr == 0 else (share, 2 * ab / tr, (aa - bb) / tr))
    return out


def pair_of(t):
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def box(x, y):
    return None if 1 + x * y == 0 else (x + y) / (1 + x * y)


def E_and_K(hv):
    E = sum(p * abs(V) for p, V, P in hv)
    K = sum(p * abs(P) for p, V, P in hv)
    return E, K


# -------------------------------------------------------------------------------------------------- the cases

rnd = random.Random(19122026)


def frac(top):
    q = rnd.randint(1, 12)
    return F(rnd.randint(0, top * q), q)


def cases(n, third, special):
    out = list(special)
    seen = set(out)
    while len(out) < n:
        c = (frac(1), frac(4), third())
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def main():
    say("ERA run 1, the exact part: X1 to X5 in fractions (plans/era-plan.md)")

    # ------------------------------------------------------------------------------------------------ X1 to X3
    special = [(F(1, 3), F(0), None), (F(1, 2), F(1), None), (F(1), F(1, 2), None), (F(0), F(2), None),
               (F(1, 2), F(2), None), (F(2, 3), F(3, 2), None), (F(1), F(0), None), (F(0), F(0), None)]
    C = cases(400, lambda: None, special)
    b1 = b1w = b1c = b2 = b3 = on_arc = n2 = 0
    arc_ok = 0
    for tphi, tau, _ in C:
        h, D = pair_of(tphi)
        c, w = pair_of(tau)
        hv = read(pure(tphi), tau)
        t = tphi * tau
        # X1, the first half
        p, V, P = hv[0]
        if not (V == (1 - t * t) / (1 + t * t) and P == 2 * t / (1 + t * t) and V * V + P * P == 1
                and P * (1 - t * t) == V * 2 * t):
            b1 += 1
        # X1, the second half, as the plan words it (tau for 1/tau, V's sign turned) and as tau for −1/tau
        if hv[1] is not None and tau != 0:
            n2 += 1
            p2, V2, P2 = hv[1]
            t2 = tphi / tau
            if not (V2 == -(1 - t2 * t2) / (1 + t2 * t2) and P2 == 2 * t2 / (1 + t2 * t2)):
                b1w += 1
            t3 = -tphi / tau
            if not (V2 == (1 - t3 * t3) / (1 + t3 * t3) and P2 == 2 * t3 / (1 + t3 * t3) and V2 * V2 + P2 * P2 == 1
                    and P2 * (1 - t3 * t3) == V2 * 2 * t3):
                b1c += 1
        # X2
        ok = hv[0][0] == (1 + c * h) / 2
        ok &= hv[0][1] == box(h, c)
        if hv[1] is not None:
            ok &= hv[1][0] == (1 - c * h) / 2 and hv[1][1] == box(h, -c)
        else:
            ok &= (1 - c * h) / 2 == 0
        ok &= sum(q[0] * q[1] for q in hv if q) == h == unsorted(pure(tphi))
        b2 += 0 if ok else 1
        # X3
        E, K = E_and_K([q for q in hv if q])
        ok = K == D * w and E == max(abs(c), h)
        if abs(c) >= h:
            ok &= E * E + K * K == 1 - h * h * w * w
        if abs(c) <= h:
            ok &= E * E + K * K == 1 - D * D * c * c
        b3 += 0 if ok else 1
        if E * E + K * K == 1:
            if 0 < h < 1 and tau != 0 and tau != 1:
                on_arc += 1
            else:
                arc_ok += 1
    n = len(C)
    say("\nX1 to X3: %d pairs (tφ, τ), tφ from 0 to 1, τ from 0 to 4, denominators to 12; τ = 0 in %d, τ = 1 in %d, "
        "h = 0 in %d, h = 1 in %d" % (n, sum(1 for c_ in C if c_[1] == 0), sum(1 for c_ in C if c_[1] == 1),
                                    sum(1 for c_ in C if c_[0] == 1), sum(1 for c_ in C if c_[0] == 0)))
    say("  X1, the first half: V = (1 − t²)/(1 + t²), P = 2t/(1 + t²), V² + P² = 1, P/V = t ⊕ t (t = tφ·τ): %d of %d "
        "not equal" % (b1, n))
    say("  X1, the second half as the plan words it (τ for 1/τ and V's sign turned): %d of %d not equal" % (b1w, n2))
    say("  X1, the second half as the first at the pivot −1/τ (V unturned, the lean's sign turned), on the arc, "
        "P/V = t′ ⊕ t′ with t′ = −tφ/τ: %d of %d not equal" % (b1c, n2))
    say("  => X1: %s  (the first half held in every case; the second half's sign as worded did not, in %d of %d)"
        % ("held" if not (b1 + b1w) else "KILLED", b1w, n2))
    if b1 + b1w:
        KILLS.append("X1")
    verdict("X2", b2, n)
    say("  X3: on the arc in %d cases, every one with τ = 0, τ = 1, h = 0 or h = 1; with 0 < h < 1 and τ neither: %d"
        % (arc_ok, on_arc))
    verdict("X3", b3 + on_arc, n)

    # ------------------------------------------------------------------------------------------------------ X4
    special = [(F(1, 3), F(0), F(0)), (F(1, 3), F(0), F(1, 2)), (F(1, 3), F(0), F(1)), (F(1, 2), F(1), F(0)),
               (F(1, 2), F(1), F(1)), (F(2, 3), F(1, 2), F(0)), (F(1), F(2), F(1, 3)), (F(0), F(3), F(1, 2))]
    # pivots at which a half's contrast is nothing: c = −s·h, with s a fraction no more than 1
    for tphi, tau in ((F(1, 3), F(2)), (F(1, 2), F(3, 2)), (F(1, 4), F(5, 4)), (F(2, 3), F(11, 10))):
        special.append((tphi, tau, -pair_of(tau)[0] / pair_of(tphi)[0]))
    C = cases(400, lambda: frac(1), special)
    b4 = short = nothing = mid = 0
    for tphi, tau, s in C:
        h, D = pair_of(tphi)
        c, w = pair_of(tau)
        rho = mixed(tphi, s)
        Vu = unsorted(rho)
        ok = Vu == s * h and Vu * Vu + (s * D) ** 2 == s * s
        hv = read(rho, tau)
        ok &= hv[0] is not None and hv[0][0] == (1 + c * Vu) / 2
        if hv[0] is not None and 1 + Vu * c != 0:
            ok &= hv[0][1] == box(Vu, c)
        if hv[1] is not None:
            ok &= hv[1][0] == (1 - c * Vu) / 2 and hv[1][1] == box(Vu, -c)
        else:
            ok &= (1 - c * Vu) / 2 == 0
        E, K = E_and_K([q for q in hv if q])
        ok &= K == s * D * w and E == max(abs(c), Vu)
        ok &= sum(q[0] * q[1] for q in hv if q) == Vu
        # the most told by a read at a pivot: at the corner pivot
        ok &= E_and_K([q for q in read(rho, F(1)) if q])[1] == s * D
        b4 += 0 if ok else 1
        if tau == 0:
            mid += 1
            if any(q is not None and abs(q[1]) != 1 for q in hv):
                short += 1
        if c == -Vu and Vu != 0:
            nothing += 1
            if hv[0][1] != 0:
                b4 += 1
    say("\nX4: %d triples (tφ, τ, s); s = 0 in %d, s = 1 in %d; at the midline %d, a half short of full contrast "
        "there in %d; c = −V_u in %d, the half's contrast nothing in each"
        % (len(C), sum(1 for c_ in C if c_[2] == 0), sum(1 for c_ in C if c_[2] == 1), mid, short, nothing))
    say("  (the most that can be told is checked among reads at a pivot: K = s·D·w, greatest at the corner pivot; "
        "no wider class of reads is tried)")
    verdict("X4", b4 + short, len(C))

    # ------------------------------------------------------------------------------------------------------ X5
    special = [(F(1, 3), F(0), F(0)), (F(1, 3), F(0), F(1, 2)), (F(1, 3), F(0), F(1)), (F(1, 2), F(1), F(1, 3)),
               (F(1, 2), F(1, 3), F(1, 2)), (F(1, 5), F(1, 4), F(1, 2)), (F(1, 5), F(3), F(2, 3)),
               (F(1), F(1, 2), F(1, 2)), (F(0), F(2), F(1, 3))]
    C = cases(400, lambda: frac(1), special)

    def x5(tphi, tau, us):
        h, D = pair_of(tphi)
        c, w = pair_of(tau)
        G = F(1)
        for u in us:
            G *= pair_of(u)[0]
        rho = met(tphi, us)
        hv = read(rho, tau)
        ok = unsorted(rho) == h
        ok &= hv[0] is not None and hv[0][0] == (1 + h * G * c) / 2 and hv[0][1] == box(h, G * c)
        if hv[1] is not None:
            ok &= hv[1][0] == (1 - h * G * c) / 2 and hv[1][1] == box(h, -G * c)
        else:
            ok &= (1 - h * G * c) / 2 == 0
        E, K = E_and_K([q for q in hv if q])
        ok &= K == D * w and E == max(G * abs(c), h)
        inside = None
        if tau == 0:
            ok &= all(q is None or q[2] == 0 for q in hv)
            inside = all(q is None or q[1] ** 2 + q[2] ** 2 < 1 for q in hv)
        over = G <= h and E > h
        return ok, over, G, h, inside

    b5 = over5 = low = midn = midin = 0
    for tphi, tau, u in C:
        ok, over, G, h, inside = x5(tphi, tau, [u])
        b5 += 0 if ok else 1
        over5 += 1 if over else 0
        low += 1 if G <= h else 0
        if inside is not None and G < 1 and 0 < h < 1:
            midn += 1
            midin += 1 if inside else 0
    say("\nX5, one meeting: %d triples (tφ, τ, u), the fourth party's states (1, ±u), G = (1 − u²)/(1 + u²); G = 0 in "
        "%d, G = 1 in %d; G ≤ h in %d, a pivot giving back more than h among them: %d; at the midline with G < 1 and "
        "0 < h < 1, both halves inside the arc in %d of %d"
        % (len(C), sum(1 for c_ in C if c_[2] == 1), sum(1 for c_ in C if c_[2] == 0), low, over5, midin, midn))
    verdict("X5, one meeting", b5 + over5 + (midn - midin), len(C))
    bn = overn = tot = 0
    rows = []
    for n in range(1, 7):
        bad = 0
        for tphi, tau, u in C[:40]:
            ok, over, G, h, _ = x5(tphi, tau, [u] * n)
            bad += 0 if ok else 1
            overn += 1 if over else 0
            tot += 1
        bn += bad
        rows.append("n = %d: %d of 40" % (n, bad))
    say("X5, n separate meetings, each carried as its own party (2ⁿ terms), G = gⁿ: not equal at " + "; ".join(rows))
    verdict("X5, n meetings", bn + overn, tot)
    # the count of meetings after which nothing is given back, found by multiplying
    say("  the first n at which gⁿ ≤ h, found by multiplying g (no logarithm):")
    for h, g in ((F(4, 5), F(15, 17)), (F(3, 5), F(15, 17)), (F(3, 5), F(4, 5)), (F(5, 13), F(4, 5)),
                 (F(4, 5), F(3, 5)), (F(5, 13), F(3, 5))):
        n, G = 0, F(1)
        while G > h:
            G *= g
            n += 1
        say("    h = %s, g = %s: n = %d (gⁿ = %.4f; the writer's ln h/ln g = %.3f)"
            % (h, g, n, float(G), math.log(h) / math.log(g)))

    # ------------------------------------------------------------------------------------------ reported only
    say("\nReported only, in floats; the logarithm is the writer's. One later read at a pivot: what it tells of the "
        "way (K), what it gives back (E), E² + K², and the bits it holds about the way.")
    say("  tφ     h      D      τ      K       E       E² + K²   bits")

    def H2(p):
        return 0.0 if p <= 0 or p >= 1 else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))

    for tphi in (F(1, 3), F(1, 2), F(2, 3), F(1)):
        h, D = pair_of(tphi)
        for tau in sorted({F(0), F(1, 4), F(1, 2), tphi, F(1)}):
            hv = [q for q in read(pure(tphi), tau) if q]
            E, K = E_and_K(hv)
            bits = 1 - sum(float(p) * H2((1 + float(P)) / 2) for p, V, P in hv)
            say("  %-5s  %.3f  %.3f  %-5s  %.4f  %.4f  %.4f    %.4f" % (tphi, h, D, tau, K, E, E * E + K * K, bits))

    say("\nKilled: %s" % (", ".join(KILLS) if KILLS else "none"))


if __name__ == '__main__':
    main()
