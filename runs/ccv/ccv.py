"""CCV: contested constants, each next measurement predicted from those published before it.

Three constants whose measurements disagree beyond their stated errors: Newton's G (CODATA 2022's input
table, arXiv 2409.03787, Table of G values), the proton charge radius (PDG S016CR) and the neutron mean
life (PDG S017T). For each measurement with at least six measurements of strictly earlier year, three
intervals are built from the earlier ones alone:
  order : [x_(k), x_(n+1-k)], k the largest with (n+1-2k)/(n+1) >= 0.6827 (Wilks 1941; nominal exact
          for exchangeable draws, no sigma, no mean)
  wmean : w +- sqrt(sw^2 + s_i^2), the weighted mean's prediction interval, nominal 0.6827
  birge : the same with sw scaled by S = max(1, sqrt(chi2/(n-1))) (PDG's scale factor), nominal 0.6827
and each is scored on whether it holds the next measurement.
  python3 -I ccv.py sim   -> the R1668 null bands (reads n and sigmas only, no central value)
  python3 -I ccv.py run   -> the scores
"""
import sys, re, sqlite3, math, hashlib, random
import numpy as np

TEX = '/tmp/ccv-cache/arx/x/submission.tex'
TEX_SHA = None  # filled in the plan
NOMW = 0.682689492137

def pdg_rows(pid):
    import pdg
    p = pdg.connect().database_url.replace('sqlite:///', '')
    c = sqlite3.connect(p)
    rows = c.execute("""select r.publication_year, v.value, v.error_positive, v.error_negative
      from pdgmeasurement m join pdgmeasurement_values v on v.pdgmeasurement_id=m.id
      join pdgreference r on r.id=m.pdgreference_id
      where m.pdgid=? and v.column_name='VALUE' and v.value is not null
        and v.limit_type is null and v.error_positive>0 and v.error_negative>0
      order by r.publication_year, m.sort""", (pid,)).fetchall()
    return [(int(y), float(x), 0.5 * (ep + en)) for y, x, ep, en in rows]

def g_rows():
    t = open(TEX).read().splitlines()
    i0 = next(i for i, l in enumerate(t) if 'NIST-82' in l and '&' in l)
    out = []
    for l in t[i0:i0 + 80]:
        if '&' not in l: continue
        m = re.search(r'-\s*(\d\d)\s*&.*?\$\s*([\d.\\, ]+)\((\d+)\)\s*\$', l)
        if not m: continue
        yy = int(m.group(1)); y = 1900 + yy if yy > 50 else 2000 + yy
        s = m.group(2).replace('\\,', '').replace(' ', '')
        dec = len(s.split('.')[1])
        out.append((y, float(s), int(m.group(3)) * 10.0 ** -dec))
    assert len(out) == 16, len(out)
    return sorted(out, key=lambda r: r[0])

def data():
    return {'G': g_rows(), 'rp': pdg_rows('S016CR'), 'taun': pdg_rows('S017T')}

def kof(n):
    k = 1
    while (n + 1 - 2 * (k + 1)) / (n + 1) >= NOMW: k += 1
    return k

def trials(rows):
    """(index of next, indices of earlier) for each next with >= 6 strictly earlier."""
    out = []
    for i, (y, _, _) in enumerate(rows):
        e = [j for j, r in enumerate(rows) if r[0] < y]
        if len(e) >= 6: out.append((i, e))
    return out

def score(x, s, tr):
    """x, s arrays; tr trials. Returns list of (order_hit, nominal, wmean_hit, birge_hit, widths)."""
    res = []
    for i, e in tr:
        xe = np.sort(x[e]); n = len(e); k = kof(n)
        lo, hi = xe[k - 1], xe[n - k]
        nom = (n + 1 - 2 * k) / (n + 1)
        w = 1 / s[e] ** 2; m = (w * x[e]).sum() / w.sum(); sw = w.sum() ** -0.5
        chi2 = (w * (x[e] - m) ** 2).sum(); S = max(1.0, math.sqrt(chi2 / (n - 1)))
        hw = math.hypot(sw, s[i]); hb = math.hypot(S * sw, s[i])
        res.append((lo <= x[i] <= hi, nom, abs(x[i] - m) <= hw, abs(x[i] - m) <= hb,
                    hi - lo, 2 * hw, 2 * hb))
    return res

def pooled(D):
    allr = [r for name in D for r in score(*D[name])]
    a = np.array([[r[0], r[1], r[2], r[3]] for r in allr], float)
    return a[:, 0].mean(), a[:, 1].mean(), a[:, 2].mean(), a[:, 3].mean(), len(a)

def prep(rows):
    x = np.array([r[1] for r in rows]); s = np.array([r[2] for r in rows])
    return x, s, trials(rows)

def sim(nsim=20000, seed=1668):
    rng = np.random.default_rng(seed)
    D = {k: prep(v) for k, v in data().items()}
    print('layout:', {k: (len(D[k][0]), len(D[k][2])) for k in D})
    o, w, b = [], [], []
    for _ in range(nsim):
        # one null: every measurement honest, x ~ N(0, s) about one true value; exchangeable for the order
        # interval needs equal laws, so the order interval's null draws x ~ N(0,1) iid (its coverage is
        # law-free under exchangeability)
        Dg = {k: (rng.normal(0, D[k][1]), D[k][1], D[k][2]) for k in D}
        Do = {k: (rng.normal(0, 1, len(D[k][0])), D[k][1], D[k][2]) for k in D}
        po = pooled(Do); pg = pooled(Dg)
        o.append(po[0]); w.append(pg[2]); b.append(pg[3])
    q = lambda v: np.quantile(v, [0.025, 0.5, 0.975])
    print('order coverage under exchangeable null, nominal mean %.4f:' % pooled(Do)[1], q(o))
    print('wmean coverage under honest Gaussian null:', q(w))
    print('birge coverage under honest Gaussian null:', q(b))
    print('trials pooled:', pooled(Dg)[4])

def run():
    D = {k: prep(v) for k, v in data().items()}
    for k in D:
        r = score(*D[k]); a = np.array([x[:4] for x in r], float)
        wd = np.array([x[4:] for x in r])
        print('%-5s trials %2d  order %.3f (nominal %.3f)  wmean %.3f  birge %.3f  '
              'median widths order/wmean %.2f order/birge %.2f' % (k, len(a), a[:, 0].mean(), a[:, 1].mean(),
              a[:, 2].mean(), a[:, 3].mean(), np.median(wd[:, 0] / wd[:, 1]), np.median(wd[:, 0] / wd[:, 2])))
    o, nom, w, b, n = pooled(D)
    print('pooled trials %d  order %.4f (nominal %.4f)  wmean %.4f  birge %.4f' % (n, o, nom, w, b))

if __name__ == '__main__':
    print('tex sha256', hashlib.sha256(open(TEX, 'rb').read()).hexdigest())
    {'sim': sim, 'run': run}[sys.argv[1]]()
