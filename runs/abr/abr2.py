"""ABR run 2: the absorbing Brewster dip on a measured Ge wafer (stage 2).

Data (not committed): Solcore's examples/data/ge_ellipsometry_data.dat and the refractiveindex.info
Ge tables (Nunley 2016, Aspnes 1983, Jellison 1992). Usage:
  python3 -I runs/abr/abr2.py <ge_ellipsometry_data.dat> <dir with Nunley.yml, Aspnes.yml, Jellison.yml>
The place is where Re(rho) = 0 (cos Delta = 0), which no sign convention for Delta moves.
"""
import sys, re, numpy as np

def load_ellips(path):
    rows = []
    for line in open(path):
        p = line.split()
        if len(p) == 6 and re.match(r'^[0-9.]+$', p[0]):
            rows.append([float(x) for x in p])
    a = np.array(rows)
    out = {}
    for lam in np.unique(a[:, 0]):
        b = a[a[:, 0] == lam]
        b = b[np.argsort(b[:, 1])]
        if len(b) == 3:
            out[lam] = b
    return out

def load_nk(path):
    rows = [l.split() for l in open(path) if re.match(r'^\s+[0-9.]+(E[-+]?\d+)?\s', l)]
    a = np.array([[float(x) for x in r] for r in rows if len(r) == 3])
    a = a[np.argsort(a[:, 0])]
    lam_um, n, k = a.T
    def f(lam_nm):
        x = lam_nm / 1000.0
        if x < lam_um[0] or x > lam_um[-1]:
            return None
        return complex(np.interp(x, lam_um, n), np.interp(x, lam_um, k))
    return f

def rho(N, th):
    c, s = np.cos(th), np.sin(th)
    w = np.sqrt(N * N - s * s + 0j)
    if w.imag < 0: w = -w
    rp = (N * N * c - w) / (N * N * c + w)
    rs = (c - w) / (c + w)
    return rp / rs

def place_depth(thetas_deg, rhos):
    """Three-angle processing: Re(rho)=0 crossing (linear), tan Psi parabola vertex."""
    t = np.asarray(thetas_deg); re_ = np.real(rhos); tp = np.abs(rhos)
    cross = None
    for i in range(2):
        if re_[i] * re_[i + 1] <= 0 and re_[i] != re_[i + 1]:
            cross = t[i] + (t[i + 1] - t[i]) * re_[i] / (re_[i] - re_[i + 1])
    A = np.polyfit(t, tp, 2)
    vtx = val = None
    if A[0] > 0:
        v = -A[1] / (2 * A[0])
        if t[0] <= v <= t[-1]:
            vtx, val = v, np.polyval(A, v)
    return cross, vtx, val

def exact(N):
    """Continuous: Re(rho)=0 angle and min |rho| (angle, value)."""
    from scipy.optimize import brentq, minimize_scalar
    th = np.radians(np.linspace(60, 89.5, 3000))
    r = np.array([rho(N, x) for x in th])
    s = np.where(np.sign(r.real[:-1]) != np.sign(r.real[1:]))[0]
    cross = np.degrees(brentq(lambda x: rho(N, x).real, th[s[0]], th[s[0] + 1])) if len(s) else None
    i = np.argmin(np.abs(r))
    m = minimize_scalar(lambda x: abs(rho(N, x)), bounds=(th[max(i - 2, 0)], th[min(i + 2, len(th) - 1)]), method='bounded')
    return cross, np.degrees(m.x), abs(rho(N, m.x))

def leading(N):
    n, k = N.real, N.imag; kap = k / n
    slope = n + (n * n - 2) / (2 * n) * kap ** 2
    return np.degrees(np.arctan(slope)), (n * n + 1) / (2 * n * n) * kap

def main(dat, tdir):
    E = load_ellips(dat)
    tables = {nm: load_nk(f"{tdir}/{nm}.yml") for nm in ("Nunley", "Aspnes", "Jellison")}
    print("lam  kappa  | meas: cross  vtx   tanPsi_min | exact: cross pB  |rho|min | 3pt-pred: cross vtx min | "
          "lead: pB min | kappa_hat")
    scored = []
    for lam, b in E.items():
        N = tables["Nunley"](lam)
        if N is None: continue
        th = b[:, 1]; r = np.tan(np.radians(b[:, 2])) * np.exp(1j * np.radians(b[:, 3]))
        mc, mv, mval = place_depth(th, r)
        ec, epb, emin = exact(N)
        pc, pv, pval = place_depth(th, [rho(N, np.radians(x)) for x in th])
        lpb, lmin = leading(N)
        kap = N.imag / N.real
        khat = None
        if mval is not None and mc is not None:
            nh = np.tan(np.radians(mc))
            khat = mval * 2 * nh * nh / (nh * nh + 1)
        f = lambda x, d=2: '  -   ' if x is None else f"{x:.{d}f}"
        if lam % 50 == 0:
            print(f"{lam:5.0f} {kap:.4f} | {f(mc)} {f(mv)} {f(mval,4)} | {f(ec)} {f(epb)} {f(emin,4)} | "
                  f"{f(pc)} {f(pv)} {f(pval,4)} | {f(lpb)} {f(lmin,4)} | {f(khat,4)}")
        if 0.01 <= kap <= 0.3 and mc is not None and 75 <= mc <= 79:
            scored.append(dict(lam=lam, kap=kap, mc=mc, mv=mv, mval=mval, ec=ec, epb=epb, emin=emin,
                               pc=pc, pv=pv, pval=pval, lpb=lpb, lmin=lmin, khat=khat, N=N))
    print(f"\nscored wavelengths: {len(scored)}  ({scored[0]['lam']:.0f}-{scored[-1]['lam']:.0f} nm)" if scored else "none scored")
    def report(name, vals, tol, rel=False):
        v = [x for x in vals if x is not None]
        bad = [x for x in v if abs(x) > tol]
        verdict = "KILLED" if len(bad) > 0.1 * len(v) else "not killed"
        print(f"{name}: n={len(v)}, failing {len(bad)} ({100*len(bad)/max(len(v),1):.0f}%), median {np.median(v):+.3f}, "
              f"worst {max(v, key=abs):+.3f}  -> {verdict}")
    report("B1 crossing, meas - exact (deg, tol 0.5)", [s['mc'] - s['ec'] for s in scored], 0.5)
    report("B1 tanPsi vertex, meas - exact pB of min|rho| (deg)", [None if s['mv'] is None else s['mv'] - s['epb'] for s in scored], 0.5)
    report("B2 depth, meas/exact - 1 (tol 0.30)", [None if s['mval'] is None else s['mval'] / s['emin'] - 1 for s in scored], 0.30)
    report("B3 kappa_hat/kappa - 1 (tol 0.30)", [None if s['khat'] is None else s['khat'] / s['kap'] - 1 for s in scored], 0.30)
    print("B4 (no data): leading vs exact over scored:",
          f"place worst {max(abs(s['lpb']-s['epb']) for s in scored):.3f} deg,",
          f"depth worst {max(abs(s['lmin']/s['emin']-1) for s in scored)*100:.1f}%")
    print("processing check: 3-pt on predicted vs exact: crossing worst",
          f"{max(abs(s['pc']-s['ec']) for s in scored if s['pc'] is not None):.3f} deg;",
          "depth worst", f"{max(abs(s['pval']/s['emin']-1) for s in scored if s['pval'] is not None)*100:.1f}%")
    print("\nchecks with the other tables (crossing meas - exact, deg; depth ratio):")
    for nm in ("Aspnes", "Jellison"):
        d, q = [], []
        for s in scored:
            N2 = tables[nm](s['lam'])
            if N2 is None: continue
            ec2, _, em2 = exact(N2)
            d.append(s['mc'] - ec2)
            if s['mval'] is not None: q.append(s['mval'] / em2)
        if d: print(f"  {nm}: n={len(d)}, crossing median {np.median(d):+.3f} worst {max(d,key=abs):+.3f}; depth ratio median {np.median(q):.3f}")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
