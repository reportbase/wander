"""BLC run 3, checked after: why HR members are absent from the cones. Each absent source_id is asked of the Gaia archive and
set against the query's two cuts (the radius, G < 18). Run: python3 -I runs/blc/blc3_missing.py"""
import pandas, numpy as np, urllib.parse, urllib.request, io, math
CL={"ic2602":(160.97308272,-64.39323626,5*6.60033095/7.361),"ic2391":(130.26015116,-53.04169916,5*6.62159912/7.361),"ngc2516":(119.52149869,-60.79290454,5*2.42715498/7.361),"com":(186.01719879,26.42267478,5*11.70934406/7.361)}
def hr(k):
    t=open(f"/tmp/blc-cache/{k}-hr.tsv").read().split("\n")
    rows=[l.split("\t") for l in t if l and not l.startswith("#")]
    rows=[r for r in rows if r[0].strip().isdigit()]
    return np.array([int(r[0]) for r in rows]), np.array([float(r[1]) for r in rows])
for k,(ra,de,r) in CL.items():
    ids,p=hr(k)
    g=pandas.read_csv(f"/tmp/blc-cache/{k}-gaia.csv",usecols=["source_id"])
    miss=ids[~np.isin(ids,g.source_id.values)]
    q=("SELECT source_id,ra,dec,phot_g_mean_mag,pmra FROM gaiadr3.gaia_source WHERE source_id IN ("+",".join(map(str,miss))+")")
    d=urllib.parse.urlencode({"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q}).encode()
    t=pandas.read_csv(io.StringIO(urllib.request.urlopen(urllib.request.Request("https://gea.esac.esa.int/tap-server/tap/sync",data=d,headers={"User-Agent":"curl/8"}),timeout=600).read().decode()))
    c=math.radians
    sep=np.degrees(np.arccos(np.clip(np.sin(c(de))*np.sin(np.radians(t.dec))+np.cos(c(de))*np.cos(np.radians(t.dec))*np.cos(np.radians(t.ra-ra)),-1,1)))
    out=sep>r; faint=t.phot_g_mean_mag>=18; nopm=t.pmra.isna()
    pm=dict(zip(ids,p)); hp=np.array([pm[s]>0.5 for s in t.source_id])
    print(k,"HR",len(ids),"missing",len(miss),"returned",len(t),"| outside cone",int(out.sum()),"| G>=18 inside",int((~out&faint).sum()),"| no pm inside bright",int((~out&~faint&nopm).sum()),"| other",int((~out&~faint&~nopm).sum()),"| missing with p>0.5",int(hp.sum()),"of which outside",int((hp&out).sum()))
