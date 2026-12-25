"""WSC: sizing on made-up streams, before any data are opened (plans/wsc-plan.md). About half a minute on four cores."""
import math,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))      # found under python3 -I too, as runs/rw-map/checks.sh runs it
from machine import *
n=30000; M=1/300
def ar(z,a):
    v=np.zeros(len(z)); s=(1-a*a)**.5
    for t in range(1,len(z)): v[t]=a*v[t-1]+s*z[t]
    return v
def stream(nm,seed):
    r=np.random.default_rng(seed); z=r.standard_normal(n)
    if nm=="one size": return M*np.sign(z)
    if nm=="a bell": return M*z
    if nm=="falls off alike": return M*r.laplace(0,.5**.5,n)
    if nm[:5]=="rests": p=1-float(nm.split()[1])/100; return M*z*(r.random(n)<p)/p**.5
    if nm=="size changes at once": return np.repeat(10**r.uniform(-3,0,n//500+1),500)[:n]*z/50
    if nm=="size drifts": return M*z*np.exp(ar(r.standard_normal(n),.98))
    if nm=="moves told by the last": return M*ar(z,.9)
    if nm=="slow swings": t=np.arange(n); return np.diff(.05*np.sin(t/40+seed)+.03*np.sin(t/13)+1e-4*z,prepend=0)
    if nm=="about one place": return np.diff(.02*z,prepend=0)
    if nm=="bursts":
        g=np.ones(n)
        for s in r.integers(0,n,n//3000): L=min(1500,n-s); g[s:s+L]+=np.exp(-np.arange(L)/250)*10**r.uniform(1,3)
        v=np.zeros(n)
        for t in range(2,n): v[t]=1.7*v[t-1]-.8*v[t-2]+z[t]
        return 1e-5*v/v.std()*g
NM=["one size","a bell","falls off alike","rests 90","rests 99","size changes at once","size drifts","moves told by the last","slow swings","about one place","bursts"]
def job(a):
    nm,s=a; x=stream(nm,s).tolist(); o={}
    for ctx in (False,True) if s==1 else (False,):
        cv={k:[follow(x,k,p,ctx=ctx) for p in ps] for k,ps in CURVE.items()}; cv["held"]=[follow(x,"held",2.**-j,ctx=ctx) for j in range(3,22,2)]
        for f in (1.,.5): w=follow(x,"write",f,ctx=ctx); o[f,ctx]=(w,{(k,j):nearer(w,c,j) for k,c in cv.items() for j in (1,2,3)})
        o["mean",ctx]=[v for v,g in (nearer(y,cv["std"],1) for y in cv["mean"]) if not g]
    return a,o
def sp(v):
    "least and most of three, a mark where a curve does not reach these bits: <= at the most, >= at the least"
    g=[x[1] for x in v]; m="<=" if min(g)<0 else ">=" if max(g)>0 else "  "; x=[y[0] for y in v]; return f"{m}{min(x):+6.2f} {max(x):+6.2f}"
if __name__=="__main__":
    with ProcessPoolExecutor(4) as e: O=dict(e.map(job,[(nm,s) for nm in NM for s in (1,2,3)]))
    print("Worked: the price of a width that follows one step, 1/2 log2 of the steps' mean square less their mean log2: one size 0; even %.2f; a bell %.2f; falls off alike %.2f bits a read"%(math.log2(3**-.5)+1/math.log(2),(math.log(2)+.5772156649)/2/math.log(2),.5+.5772156649/math.log(2)))
    for fr in (.5,1.):
        print(f"\nPlaces {fr:g} as wide as the last step. How much nearer (+) or farther (-) than each other rule at the same bits, in bits a read; three made-up streams each, least and most\n{'':24s}         by the root mean square gap                              by the mean log gap\n{'':24s} bits  the standard      mean of steps     held, told        the standard      mean of steps")
        for nm in NM:
            r=[O[nm,s][fr,False] for s in (1,2,3)]; print(f"{nm:24s} {r[0][0][0]:.2f}  "+"   ".join(sp([x[1][k,j] for x in r]) for k,j in (("std",1),("mean",1),("held",1),("std",3),("mean",3))))
    print("\nPlaces 0.5 as wide, bits counted with the shares kept apart by the last place kept (first stream), by the root mean square gap: the standard, mean of steps, held")
    for nm in NM: w,g=O[nm,1][.5,True]; print(f"{nm:24s} {w[0]:.2f}  "+"   ".join(sp([g[k,1]])[:8] for k in ("std","mean","held")))
    print("\nThe mean of steps against the standard at the same bits, by the root mean square gap, wherever the two curves overlap: least and most")
    for nm in NM: v=sum((O[nm,s]["mean",False] for s in (1,2,3)),[]); print(f"{nm:24s} "+(f"{min(v):+.2f} {max(v):+.2f}" if v else "no overlap"))
