"""BLC run 12's data (plans/blc-plan.md, "Run 12's prediction", committed before this fetch): Gaia DR3 cones about OC 0450,
CWNU 1044, Alessi 24, Pozzo 1, Teutsch 35 and CWNU 1024 (G < 18, five-parameter solutions, radius 5 deg x plx_HR/7.361),
each strip checked against the archive's COUNT(*) as run 3's fetch, and Hunt & Reffert 2023's members of each, kept only
when their rows equal the table's N (fetch10.py's). Written to BLC_CACHE (default /tmp/blc-cache), outside the
repository. Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO (gea.esac.esa.int). Hunt & Reffert 2023, A&A 673, A114 (VizieR
J/A+A/673/A114, CfA mirror). Run: python3 -I runs/blc/fetch12.py"""
import urllib.parse, urllib.request, os, time, hashlib, math
C = os.environ.get("BLC_CACHE", "/tmp/blc-cache"); os.makedirs(C, exist_ok=True)
GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
CL = {"oc0450": ("OC_0450", 118.13779525, -42.43187045, 5 * 3.05137269 / 7.361),
      "cwnu1044": ("CWNU_1044", 129.93040715, -51.85904489, 5 * 2.70620318 / 7.361),
      "alessi24": ("Alessi_24", 260.97843601, -62.81755799, 5 * 2.04210128 / 7.361),
      "pozzo1": ("Pozzo_1", 122.37463462, -47.35367097, 5 * 2.84671819 / 7.361),
      "teutsch35": ("Teutsch_35", 294.08420856, 35.70828544, 5 * 2.00010824 / 7.361),
      "cwnu1024": ("CWNU_1024", 104.28551206, -27.39179106, 5 * 2.49549933 / 7.361)}
NHR = {"oc0450": 398, "cwnu1044": 377, "alessi24": 371, "pozzo1": 365, "teutsch35": 337, "cwnu1024": 336}   # the table's N
def get(url, data=None, tries=5):
    for attempt in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, data=data, headers={"User-Agent": "curl/8"}),
                                          timeout=900).read().decode()
        except Exception as e:
            print("retry", attempt + 1, e); time.sleep(10 * (attempt + 1))
    if tries < 5: return None                                   # a strip that times out is cut finer
    raise SystemExit("no answer")
def tap(q, tries=5):
    return get(GAIA, urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode(), tries)
def where(ra, de, r, lo, hi):
    return (f"phot_g_mean_mag < 18 AND pmra IS NOT NULL AND dec >= {lo:.6f} AND dec < {hi:.6f}"
            f" AND 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{de},{r:.6f}))")
def strip(ra, de, r, lo, hi, tries):
    """A strip's rows, checked against the server's own COUNT(*): on 16 Dec 2026 transfers through the session's proxy
    were cut short at multiples of 8,192 lines with no error (IC 2391's strips came back 8,193 lines each), so a strip is
    kept only when its rows equal the count, and asked again otherwise."""
    c = tap(f"SELECT COUNT(*) AS n FROM gaiadr3.gaia_source WHERE {where(ra, de, r, lo, hi)}", tries)
    if c is None: return None
    n = int(c.strip().split("\n")[1])
    for attempt in range(2 if tries < 5 else 6):          # short twice: the strip is cut finer, smaller answers come whole
        t = tap("SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag FROM gaiadr3.gaia_source"
                f" WHERE {where(ra, de, r, lo, hi)}", tries)
        if t is None: return None
        lines = [x for x in t.strip().split("\n") if x]
        if len(lines) - 1 == n and lines[-1].count(",") == 7: return lines
        print("  short", len(lines) - 1, "of", n, "asking again")
    if tries < 5: return None
    raise SystemExit("strip never came whole")
CHECK = os.environ.get("BLC_CHECK")     # count-check an existing cone file instead of fetching it
for key, (name, ra, de, r) in CL.items():
    f = f"{C}/{key}-gaia.csv"
    if not os.path.exists(f):
        # Each strip is kept as it comes, in a .part file with the edge reached, so a fetch stopped part way (HSC 2636's
        # cone twice ran past a two-hour limit on 17 Dec 2026) carries on from there; and a strip widens again, up to
        # half a degree, once the last came back under 8,000 rows, since a strip cut fine near the plane stays fine.
        parts, lo, step = [], de - r, 0.5
        pf = f + ".part"
        if os.path.exists(pf):
            for ln in open(pf):
                e, row = ln.rstrip("\n").split(" ", 1)
                if e == "edge": lo = float(row)
                else: parts.append([row])
            print(key, "resumed at", f"{lo:.6f}", "with", sum(map(len, parts)), "lines")
        while lo < de + r:
            hi = min(lo + step, de + r + 1e-9)
            lines = strip(ra, de, r, lo, hi, 2 if step > 0.05 else 5)
            if lines is None: step /= 2; continue                          # timed out (HTTP 408 on Coma's wide strips): cut finer
            n = len(lines) - 1
            if n >= 50000 and step > 0.05: step /= 2; continue                # cut finer
            print(key, f"{lo:.3f}", n, flush=True); kept = lines[1:] if parts else lines; parts.append(kept); lo = hi
            with open(pf, "a") as o: o.write("".join(f"row {x}\n" for x in kept) + f"edge {lo!r}\n")
            if n < 8000 and step < 0.5: step = min(0.5, step * 2)
        open(f, "w").write("\n".join(sum(parts, [])) + "\n")
        os.remove(pf)
    m = f"{C}/{key}-hr.tsv"
    # The member list is kept only when its rows equal the cluster table's N (17 Dec 2026: the IDIA mirror sent NGC 1039's
    # and Alessi 34's back empty and NGC 2451B's and Alessi 34's cut short, with no error), asked again.
    for attempt in range(8) if not os.path.exists(m) else []:
        # The CfA mirror sent whole lists where the IDIA one did not; a query by Name finds no row of NGC_1039 on any
        # mirror though a query by position finds them under that name, so a list is asked by Name and then by position
        # (10 deg about the centre), and kept by its Name column.
        host = "vizier.cfa.harvard.edu"
        by = f"&Name={name}" if attempt % 2 == 0 else f"&-c={ra}+{de:+}&-c.rd=10"   # by Name, else by position (Alessi 34
        t = get(f"https://{host}/viz-bin/asu-tsv?-source=J/A%2BA/673/A114/members&-out.max=unlimited"  # has 20 past 5 deg)
                f"{by}&-out=Name&-out=GaiaDR3&-out=Prob&-out=Plx") or ""
        keep = [ln.split("\t", 1)[1] for ln in t.split("\n") if "\t" in ln and ln.split("\t", 1)[0].strip() == name]
        rows = sum(1 for ln in keep if ln.split("\t")[0].strip().isdigit())
        t = "GaiaDR3\tProb\tPlx\n" + "\n".join(keep) + "\n"
        print(" ", key, "members", rows, "of", NHR[key], "from", host, flush=True)
        if rows == NHR[key]: open(m, "w").write(t); break
        time.sleep(15)
    else:
        if not os.path.exists(m): raise SystemExit(f"{key}: member list never came whole")
    for g in (f, m): print(os.path.basename(g), hashlib.sha256(open(g, "rb").read()).hexdigest())
