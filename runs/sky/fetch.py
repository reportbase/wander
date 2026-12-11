# The stars behind sky-browse.html (11 Dec 2026; Tom: "do the sky around a star"): Gaia DR3 from ESA's archive TAP
# (gea.esac.esa.int), in four layers about Alcyone in the Pleiades: the whole sky to G < 9 (Tom, the same day, after
# "it runs out of stars when I pan": "yes, do magnitude 9"; it was G < 7), fetched in strips of 10 deg of dec since the
# sync service stops at 50,000 rows; then deeper over smaller cones about the star:
#   within 12 deg, 9 <= G < 11; within 3 deg, 11 <= G < 14; within 0.75 deg, 14 <= G < 17.
# Written as res/sky-stars.bin (the site serves res/; runs/ is kept off it), 10 bytes a star, little-endian, faintest
# first: int32 ra x 1e5, int32 dec x 1e5 (deg, ICRS, epoch 2016.0), uint8 G x 10, int8 BP - RP x 20 (clamped to
# +-127; -128 where Gaia has none).
# Gaia data: ESA/Gaia/DPAC, licence CC BY-SA 3.0 IGO. Run: python3 -I fetch.py
import urllib.parse, urllib.request, hashlib, os, time, struct
T = 'https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY='
F0 = (56.871, 24.105)
layers = [
    ('phot_g_mean_mag < 9 AND dec >= -90 AND dec < -80', None),
    ('phot_g_mean_mag < 9 AND dec >= -80 AND dec < -70', None),
    ('phot_g_mean_mag < 9 AND dec >= -70 AND dec < -60', None),
    ('phot_g_mean_mag < 9 AND dec >= -60 AND dec < -50', None),
    ('phot_g_mean_mag < 9 AND dec >= -50 AND dec < -40', None),
    ('phot_g_mean_mag < 9 AND dec >= -40 AND dec < -30', None),
    ('phot_g_mean_mag < 9 AND dec >= -30 AND dec < -20', None),
    ('phot_g_mean_mag < 9 AND dec >= -20 AND dec < -10', None),
    ('phot_g_mean_mag < 9 AND dec >= -10 AND dec < 0', None),
    ('phot_g_mean_mag < 9 AND dec >= 0 AND dec < 10', None),
    ('phot_g_mean_mag < 9 AND dec >= 10 AND dec < 20', None),
    ('phot_g_mean_mag < 9 AND dec >= 20 AND dec < 30', None),
    ('phot_g_mean_mag < 9 AND dec >= 30 AND dec < 40', None),
    ('phot_g_mean_mag < 9 AND dec >= 40 AND dec < 50', None),
    ('phot_g_mean_mag < 9 AND dec >= 50 AND dec < 60', None),
    ('phot_g_mean_mag < 9 AND dec >= 60 AND dec < 70', None),
    ('phot_g_mean_mag < 9 AND dec >= 70 AND dec < 80', None),
    ('phot_g_mean_mag < 9 AND dec >= 80 AND dec <= 90', None),
    ('phot_g_mean_mag >= 9 AND phot_g_mean_mag < 11', 12),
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
    if len(lines) >= 50000: raise SystemExit('the sync service stops at 50000 rows: cut the layer finer')
    for ln in lines:
        ra, de, g, c = ln.split(',')
        rows.append((float(ra), float(de), float(g), None if c == '' else float(c)))
    print(cond, r, len(lines))
rows.sort(key=lambda r: -r[2])                    # faintest first: a bright star is drawn over the faint
def pack(ra, de, g, c):
    cc = -128 if c is None else max(-127, min(127, round(c * 20)))
    return struct.pack('<iiBb', round(ra * 1e5), round(de * 1e5), min(255, round(g * 10)), cc)
body = b''.join(pack(*r) for r in rows)
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, '..', '..', 'res', 'sky-stars.bin'), 'wb').write(body)
print('stars', len(rows), 'bytes', len(body), 'sha256', hashlib.sha256(body).hexdigest())
