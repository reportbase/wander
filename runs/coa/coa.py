# COA run 1 (plans/coa-plan.md): an irregular outline from one standpoint and from several, on Natural Earth coastlines.
# Usage: python3 -I runs/coa/coa.py <dir holding ne_{110,50,10}m_land.geojson> [island ...]
import sys, json, math, time
import numpy as np
import shapely
from shapely.geometry import shape, Point, Polygon
from multiprocessing import Pool

ISLANDS = [("Great Britain", -1.5, 53), ("Iceland", -19, 65), ("Ireland", -8, 53.3), ("Madagascar", 46.8, -19),
           ("Sri Lanka", 80.7, 7.8), ("Tasmania", 146.5, -42), ("North Island", 175.5, -38.5),
           ("South Island", 170.5, -44), ("Hokkaido", 143, 43.3), ("Cuba", -79, 21.8), ("Hispaniola", -71, 19),
           ("Newfoundland", -56, 48.5), ("Sumatra", 102, 0), ("Borneo", 114, 1), ("Sicily", 14, 37.5),
           ("New Guinea", 143, -6)]
SCALES = [110, 50, 10]
M, G, CAP = 800, 24, 60

def polys(geom):
    return list(geom.geoms) if geom.geom_type == "MultiPolygon" else [geom]

def find(feats, lon, lat):
    p = Point(lon, lat)
    for g in feats:
        for q in polys(g):
            if q.contains(p):
                return q
    return None

def project(q):
    c = q.centroid
    k = math.cos(math.radians(c.y)) * 111.32
    xy = np.asarray(q.exterior.coords)
    return Polygon(np.c_[(xy[:, 0] - c.x) * k, (xy[:, 1] - c.y) * 110.57])

def analyse(args):
    name, scale, poly = args
    t0 = time.time()
    ring = poly.exterior
    L = ring.length
    samp = np.array([ring.interpolate(i * L / M).coords[0] for i in range(M)])
    minx, miny, maxx, maxy = poly.bounds
    diam = math.hypot(maxx - minx, maxy - miny)
    grown = poly.buffer(1e-6 * diam)
    shapely.prepare(grown)
    gx = np.linspace(minx, maxx, G + 2)[1:-1]
    gy = np.linspace(miny, maxy, G + 2)[1:-1]
    grid = np.array([(x, y) for x in gx for y in gy])
    grid = grid[shapely.contains_xy(poly, grid[:, 0], grid[:, 1])]
    cand = np.vstack([grid, samp])
    nc = len(cand)
    vis = np.zeros((nc, M), bool)
    for i, p in enumerate(cand):
        lines = shapely.linestrings(np.stack([np.repeat(p[None], M, 0), samp], 1))
        v = shapely.covers(grown, lines)
        vis[i] = v
    # seen by length: samples equally spaced, so share of samples
    share = vis.mean(1)
    best = int(share.argmax())
    # greedy to see
    seen = np.zeros(M, bool); chosen = []
    while seen.mean() < 0.99 and len(chosen) < CAP:
        gain = (vis & ~seen).sum(1); j = int(gain.argmax())
        if gain[j] == 0: break
        chosen.append(j); seen |= vis[j]
    g_see = len(chosen)
    # greedy to place: from the seeing set's first pivot. A sample is placed by a pair (a, j) both seeing it with
    # |sin| of the rays' crossing >= 1/2 (an angle in [30, 150] degrees).
    u = samp[None, :, :] - cand[:, None, :]
    u /= np.maximum(np.hypot(u[..., 0], u[..., 1]), 1e-300)[..., None]
    def pairs_with(a):
        s = np.abs(u[a, :, 0][None] * u[:, :, 1] - u[a, :, 1][None] * u[:, :, 0])
        return vis[a][None] & vis & (s >= 0.5)
    P = np.zeros((nc, M), bool); placed = np.zeros(M, bool); pl = [chosen[0]]
    P |= pairs_with(chosen[0])
    while placed.mean() < 0.99 and len(pl) < CAP:
        gain = (P & ~placed).sum(1); gain[pl] = -1; j = int(gain.argmax())
        if gain[j] <= 0: break
        pl.append(j); placed |= P[j]; P |= pairs_with(j)
    g_place = len(pl)
    # run ahead from each coast sample (candidates offset by len(grid))
    off = len(grid); step = L / M; runs = []
    for k in range(M):
        r = vis[off + k]; n = 0
        while n < M - 1 and r[(k + 1 + n) % M]: n += 1
        runs.append(n * step)
    return dict(name=name, scale=scale, area=poly.area, perim=L, ncoords=len(ring.coords), ncand=nc,
                best_share=float(share[best]), g_see=g_see, see99=float(seen.mean()), g_place=g_place,
                place99=float(placed.mean()), run_med=float(np.median(runs)), secs=round(time.time() - t0, 1))

def chain_check(poly):
    xy = np.asarray(poly.exterior.coords)[:-1]
    z = xy[:, 0] + 1j * xy[:, 1]
    a = np.roll(z, -1) - z  # links
    reads = np.roll(a, -1) / a  # z_k = a_{k+1}/a_k
    links = [a[0]]
    for r in reads[:-1]:
        links.append(links[-1] * r)
    gap = abs(sum(links)) / np.abs(a).sum()
    return float(gap), len(a)

if __name__ == "__main__":
    d = sys.argv[1]; only = sys.argv[2:]
    feats = {s: [shape(f["geometry"]) for f in json.load(open(f"{d}/ne_{s}m_land.geojson"))["features"]] for s in SCALES}
    jobs, drops = [], []
    for name, lon, lat in ISLANDS:
        if only and name not in only: continue
        qs = {s: find(feats[s], lon, lat) for s in SCALES}
        if any(q is None for q in qs.values()):
            drops.append((name, "missing at " + ",".join(str(s) for s in SCALES if qs[s] is None))); continue
        ps = {s: project(qs[s]) for s in SCALES}
        ar = [ps[s].area for s in SCALES]
        if max(ar) / min(ar) > 1.3:
            drops.append((name, "areas " + ", ".join(f"{a:.0f}" for a in ar) + " km2 (joined land?)")); continue
        for s in SCALES: jobs.append((name, s, ps[s]))
        if s == 10:
            g, n = chain_check(ps[10]); print(f"C1 {name}: {n} links, closure gap {g:.2e} of perimeter", flush=True)
    for n, why in drops: print("dropped", n, ":", why, flush=True)
    with Pool(4) as p:
        res = p.map(analyse, jobs)
    json.dump(res, open("runs/coa/coa1.json", "w"), indent=1)
    for r in res:
        print(f"{r['name']:14s} 1:{r['scale']:<3d}m coords {r['ncoords']:6d} best {r['best_share']:.3f} see {r['g_see']:2d}"
              f" ({r['see99']:.3f}) place {r['g_place']:2d} ({r['place99']:.3f}) run {r['run_med']:8.1f} km  {r['secs']}s")
