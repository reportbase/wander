"""GCP's data (plans/gcp-plan.md): Harris's clusters (VizieR VII/202) and Vasiliev and Baumgardt's proper motions
(J/MNRAS/505/5978, Table A1) from the CfA mirror; for each kept cluster, Gaia DR3 joined to Bailer-Jones et al.'s
distances from the archive's TAP service, one cone out to the control's outer radius, a 3 mas/yr window about the
cluster's proper motion. Each cluster's rows are checked against the archive's COUNT of the same query, and fetched in
parts by random_index when large. Written to the folder given (outside the repository). No parallax is compared with
anything here."""
import sys, os, io, csv, math, time, hashlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

OUT = sys.argv[1]; os.makedirs(os.path.join(OUT, 'stars'), exist_ok=True)
VIZ = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'
TAP = 'https://gea.esac.esa.int/tap-server/tap/sync'
COLS = ('g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.pmra, g.pmdec, g.phot_g_mean_mag, '
        'g.nu_eff_used_in_astrometry, g.pseudocolour, g.ecl_lat, g.astrometric_params_solved, g.ruwe, '
        'g.ipd_frac_multi_peak, g.astrometric_excess_noise_sig, g.visibility_periods_used, '
        'd.r_med_geo, d.r_lo_geo, d.r_hi_geo')

def get(url, data=None, tries=5):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, data=data)
            with urllib.request.urlopen(req, timeout=600) as r: return r.read()
        except Exception as e:
            if t == tries - 1: raise
            time.sleep(10 * (t + 1))

def viz(src, cols):
    q = urllib.parse.urlencode({'-source': src, '-out.max': 'unlimited', '-out': ','.join(cols)})
    rows = [l for l in get(VIZ + q).decode().split('\n') if l and not l.startswith('#')]
    head = rows[0].split('\t'); body = [r.split('\t') for r in rows[3:]]   # name line, units line, dashes line
    return [dict(zip(head, [x.strip() for x in r])) for r in body if len(r) == len(head)]

def tap(q):
    d = urllib.parse.urlencode({'REQUEST': 'doQuery', 'LANG': 'ADQL', 'FORMAT': 'csv', 'QUERY': q}).encode()
    return get(TAP, d).decode()

def norm(n): return n.replace(' ', '').upper()

H = viz('VII/202', ['ID', 'Name', 'GLAT', 'Rsun', 'c', 'Rc', 'Rh'])
V = viz('J/MNRAS/505/5978/tablea1', ['Name', 'OName', 'RAJ2000', 'DEJ2000', 'pmRA', 'pmDE'])
vb = {}
for r in V:
    for k in (r['Name'], r['OName']):
        if k: vb[norm(k)] = r
print(f'Harris rows {len(H)}, Vasiliev-Baumgardt rows {len(V)}')
clusters, dropped = [], []
for r in H:
    name = r['ID']
    try:
        b, R, c, rc, rh = (float(r[k]) for k in ('GLAT', 'Rsun', 'c', 'Rc', 'Rh'))
    except ValueError:
        dropped.append((name, 'a Harris field missing')); continue
    v = vb.get(norm(name)) or vb.get(norm(r['Name'] or '-'))
    if v is None: dropped.append((name, 'not in Vasiliev-Baumgardt')); continue
    if abs(b) < 15: dropped.append((name, '|b| < 15')); continue
    rt = rc * 10**c
    if rt > 75: dropped.append((name, f'r_t {rt:.0f} arcmin > 75')); continue
    rin, rout = max(2*rh, 1.5), min(6*rh, rt)
    if rout <= rin: dropped.append((name, 'no member annulus')); continue
    c1, c2 = (1.5*rt, 2*rt) if 2*rt <= 90 else (75.0, 90.0)
    clusters.append(dict(name=name, ra=float(v['RAJ2000']), dec=float(v['DEJ2000']), pmra=float(v['pmRA']),
                         pmdec=float(v['pmDE']), b=b, Rsun=R, rh=rh, rt=rt, rin=rin, rout=rout, c1=c1, c2=c2))
print(f'clusters to fetch: {len(clusters)}; dropped before fetching: {len(dropped)}')
for d in dropped: print('   dropped', *d)
with open(os.path.join(OUT, 'clusters.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(clusters[0])); w.writeheader(); w.writerows(clusters)

def where(k):
    return (f"WHERE 1 = CONTAINS(POINT(g.ra, g.dec), CIRCLE({k['ra']}, {k['dec']}, {k['c2']/60:.6f})) "
            f"AND g.parallax IS NOT NULL AND SQRT(POWER(g.pmra - {k['pmra']}, 2) + POWER(g.pmdec - {k['pmdec']}, 2)) < 3")

def fetch(k):
    fn = os.path.join(OUT, 'stars', norm(k['name']) + '.csv')
    w = where(k)
    n = int(tap(f"SELECT COUNT(*) FROM gaiadr3.gaia_source AS g {w}").split('\n')[1])
    # each part is checked against its own COUNT and fetched again until it matches: a large reply through the proxy
    # can come back cut short with no error (NGC 104: 100,000 of 116,264 in two parts, then 110,249 in three)
    parts = max(1, math.ceil(n / 20000))
    rows, head = [], None
    for j in range(parts):
        extra = f" AND MOD(g.random_index, {parts}) = {j}" if parts > 1 else ''
        m = int(tap(f"SELECT COUNT(*) FROM gaiadr3.gaia_source AS g {w}{extra}").split('\n')[1]) if parts > 1 else n
        for attempt in range(4):
            txt = tap(f"SELECT {COLS} FROM gaiadr3.gaia_source AS g LEFT OUTER JOIN external.gaiaedr3_distance AS d "
                      f"ON g.source_id = d.source_id {w}{extra}")
            ls = [l for l in txt.split('\n') if l]
            if len(ls) - 1 == m: break
        head = ls[0]; rows += ls[1:]
    rows.sort()
    with open(fn, 'w') as f: f.write(head + '\n' + '\n'.join(rows) + '\n')
    return k['name'], n, len(rows), parts, hashlib.sha256(open(fn, 'rb').read()).hexdigest()

ONLY = os.environ.get('ONLY')  # refetch named clusters only (comma-separated), as for NGC 104's correction
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(fetch, [k for k in clusters if not ONLY or k['name'] in ONLY.split(',')]))
bad = 0
for name, n, got, parts, h in res:
    print(f'{name:10s} count {n:7d} fetched {got:7d} parts {parts} sha256 {h[:16]}' + ('' if n == got else '  CUT SHORT'))
    bad += n != got
tot = hashlib.sha256(''.join(r[4] for r in sorted(res)).encode()).hexdigest()
print(f'all {len(res)} clusters, {sum(r[2] for r in res)} rows, {bad} cut short; sha256 of the per-cluster hashes {tot}')
