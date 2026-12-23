"""J and the count of facings (23 Dec 2026, Tom: "J and aggregates", after R1807). Two checks:
1. Fixing the next read: a record of the n - 1 reads from one home, each read at Kr, puts the next read (toward the even
   place across, at K = 8) in its own slot; the Kr needed for a given miss rate levels off at a few times K, whatever
   n: reads that share one home average their lumping and do not pile it up as composed parts do (R1804).
2. Telling the count: how much more often a record a facing short misses the next read (a fresh place across each
   thing) than a complete one; the K needed to tell them apart by a level grows as sqrt(n - 1), the level setting
   only the constant: one facing among n is 1/n of a read, and it stands above J only while n*J stays below a level.
Run: python3 -I runs/facings-write/aggregate.py | diff - runs/facings-write/aggregate.txt  (a few minutes)."""
import numpy as np
rng=np.random.default_rng(9); pi=np.pi; D=200000
print("1. fixing the next read from a complete record")
slot=lambda r,K: np.floor((np.arctan(r)+pi/2)/(pi/(2*K))).astype(int)
def mid(r,K):
    j=np.clip(slot(r,K),0,2*K-1); return np.tan(-pi/2+(j+.5)*pi/(2*K))
K=8
for target in (0.2,0.1):
  print(f'Kr needed for the record to put the next read (K={K}) in its own slot all but {target:.0%} of the time')
  ms=(2,4,8,16,32,64,128); need=[]
  for m in ms:
    X=rng.standard_normal((m+1,D)); r=X[1:]/X[0]; true=r.sum(0)/np.sqrt(m)
    miss=lambda Kr: (slot(mid(r,Kr).sum(0)/np.sqrt(m),K)!=slot(true,K)).mean()
    lo,hi=K,K
    while miss(hi)>target: lo,hi=hi,hi*2
    while hi-lo>1:
      c=(lo+hi)//2
      if miss(c)>target: lo=c
      else: hi=c
    need.append(hi); print(f'   n-1={m:3d}  Kr={hi:5d}  Kr/K={hi/K:6.2f}  Kr/(K sqrt(n-1))={hi/K/np.sqrt(m):.2f}')
  a=np.polyfit(np.log(ms),np.log(need),1)[0]; print(f'   Kr grows as (n-1)^{a:.2f}')

print("2. telling the count: a complete record against one a facing short")
slot=lambda r,K: np.floor((np.arctan(r)+pi/2)/(pi/(2*K))).astype(int)
def mid(r,K):
    j=np.clip(slot(r,K),0,2*K-1); return np.tan(-pi/2+(j+.5)*pi/(2*K))
def sep(m,K,seed):
    rng=np.random.default_rng(seed)
    X=rng.standard_normal((m+1,D)); r=X[1:]/X[0]
    u=np.abs(rng.standard_normal((m,D))); u/=np.linalg.norm(u,axis=0)
    true=(u*r).sum(0); q=mid(r,4*K); full=(u*q).sum(0); short=(u[:-1]*q[:-1]).sum(0)
    return (slot(short,K)!=slot(true,K)).mean()-(slot(full,K)!=slot(true,K)).mean()
for level in (0.2,0.3,0.4):
  ms=(4,8,16,32,64,128,256); need=[]
  for m in ms:
    lo,hi=1,2
    while sep(m,hi,m)<level: lo,hi=hi,hi*2
    while hi-lo>1:
      c=(lo+hi)//2
      if sep(m,c,m)<level: lo=c
      else: hi=c
    need.append(hi)
  a=np.polyfit(np.log(ms[2:]),np.log(need[2:]),1)[0]
  print(f'level {level}: K needed', dict(zip(ms,need)), f' grows as (n-1)^{a:.2f} (from 16 on)')
