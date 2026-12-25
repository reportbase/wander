"""SWB, how nearly right home has to be for keeping to pay (plans/swb-plan.md, "Run 3, run"): worked out, no data in it.
    python3 -I runs/swb/home_off.py
A swing that never dies down, its pace known exactly, read with home off by a part of its width to a side.  Seconds."""
import sys, math, os
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, swb
class S:
    def __init__(s,e): d=2*math.asin(e)/math.pi; s.c=np.array([k+(d/2 if k%2 else -d/2) for k in range(40)]); s.D=np.diff(s.c)
    def past(s,t,i,m): return (1 if s.where(t)[0]%2==0 else -1)*(1 if i%2==0 else -1)*(1-2*(m%2))>0
    def where(s,t): i=int(np.searchsorted(s.c,t,'right'))-1; return i,(t-s.c[i])/s.D[i]
rng=np.random.default_rng(1)
for n in (6,8):
    swb.READS=n; print(n,'reads, a steady swing and a right pace; home off by hundredths of the width: kept, beforehand')
    for e in (0,1,2,3,4,5,5.5,6,7,8,10,14,21):
        s=S(e/100); out=[]
        for f in (swb.kept,swb.beforehand):
            r=[]
            for i in (12,13):
                for u in rng.random(3000):
                    t=s.c[i]+u*s.D[i]; g=f(s,t,1.0); r.append((u,g[0] if isinstance(g,tuple) else g))
            out.append(swb.sums(r)[0])
        print(f'  {e:4}  {out[0]:5.1f} {out[1]:5.1f}')
