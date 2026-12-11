# The stars behind sky-browse.html (11 Dec 2026; Tom: "do the sky around a star"): Gaia DR3 from ESA's archive TAP
# (gea.esac.esa.int), in four layers about Alcyone in the Pleiades, each deeper over a smaller cone, so the file holds
# the near field deep and the far field bright, the cull in the data:
#   the whole sky to G < 7; within 12 deg, 7 <= G < 11; within 3 deg, 11 <= G < 14; within 0.75 deg, 14 <= G < 17.
# Columns: ra, dec (deg, ICRS, epoch 2016.0), G (mag), BP - RP (mag, blank where Gaia has none).
# Gaia data: ESA/Gaia/DPAC, licence CC BY-SA 3.0 IGO. Run: python3 -I fetch.py  (writes res/sky-stars.tsv, which the site serves; runs/ is kept off it)
import urllib.parse, urllib.request, hashlib, os, time
T = 'https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY='
F0 = (56.871, 24.105)
layers = [
    ('phot_g_mean_mag < 7', None),
    ('phot_g_mean_mag >= 7 AND phot_g_mean_mag < 11', 12),
    ('phot_g_mean_mag >= 11 AND phot_g_mean_mag < 14', 3),
    ('phot_g_mean_mag >= 14 AND phot_g_mean_mag < 17', 0.75),
]
rows = []
for cond, r in layers:
    where = cond + ('' if r is None else f' AND 1=CONTAINS(POINT(ra,dec),CIRCLE({F0[0]},{F0[1]},{r}))')
    q = f'SELECT ra, dec, phot_g_mean_mag, bp_rp FROM gaiadr3.gaia_source WHERE {where}'
    for attempt in range(5):                     # the archive answers 503 now and then; try again
        try:
            req = urllib.request.Request(T + urllib.parse.quote(q), headers={'User-Agent': 'curl/8'})
            txt = urllib.request.urlopen(req, timeout=600).read().decode(); break
        except Exception as e:
            print('retry', attempt + 1, e); time.sleep(10 * (attempt + 1))
    else: raise SystemExit('the archive did not answer')
    lines = txt.strip().split('\n')[1:]
    for ln in lines:
        ra, de, g, c = ln.split(',')
        rows.append(f'{float(ra):.5f}\t{float(de):.5f}\t{float(g):.2f}\t{"" if c == "" else f"{float(c):.2f}"}')
    print(cond, r, len(lines))
here = os.path.dirname(os.path.abspath(__file__))
body = '# Gaia DR3 (ESA/Gaia/DPAC, CC BY-SA 3.0 IGO): ra dec G bp_rp; layers about Alcyone, see fetch.py\n' + '\n'.join(rows) + '\n'
open(os.path.join(here, '..', '..', 'res', 'sky-stars.tsv'), 'w').write(body)
print('stars', len(rows), 'bytes', len(body.encode()), 'sha256', hashlib.sha256(body.encode()).hexdigest())
