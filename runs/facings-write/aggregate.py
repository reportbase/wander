"""J and the count of facings (23 Dec 2026, Tom: "J and aggregates", after R1807). Two checks:
1. Fixing the next read: a record of the n - 1 reads from one home, each read at Kr, puts the next read (toward the even
   place across, at K = 8) in its own slot; the Kr needed for a given miss rate levels off at a few times K, whatever
   n: reads that share one home average their lumping and do not pile it up as composed parts do (R1804).
2. Telling the count: how much more often a record a facing short misses the next read (a fresh place across each
   thing) than a complete one; the K needed to tell them apart by a level grows as sqrt(n - 1), the level setting
   only the constant: one facing among n is 1/n of a read, and it stands above J only while n*J stays below a level.
Run: python3 -I runs/facings-write/aggregate.py | diff - runs/facings-write/aggregate.txt  (about half a minute).
Since 26 Dec 2026 each draw is made once and kept for every K tried on it, where it was drawn again from the same seed
at each try; the draws, the sums and the output are the same."""
import numpy as np
rng=np.random.default_rng(9); pi=np.pi; D=200000
slotof=lambda at,K: np.floor(at/(pi/(2*K))).astype(int)     # at: the arctangent + pi/2, kept, since every K asks it
slot=lambda r,K: slotof(np.arctan(r)+pi/2,K)
def total(at,K,u=None):
    """The reads' middles at K, weighed by u, added a read at a time: the sum short of the last read, and of all."""
    mids=np.tan(-pi/2+(np.arange(2*K)+.5)*pi/(2*K)); add=np.zeros(at.shape[1])
    for i,row in enumerate(at):
        short=add; q=mids[np.clip(slotof(row,K),0,2*K-1)]; add=add+(q if u is None else u[i]*q)
    return short,add
def least(few,lo,hi):
    """The least K that is not too few, by doubling and halving, each K tried once."""
    while few(hi): lo,hi=hi,hi*2
    while hi-lo>1:
      c=(lo+hi)//2
      if few(c): lo=c
      else: hi=c
    return hi

print("1. fixing the next read from a complete record")
K=8
for target in (0.2,0.1):
  print(f'Kr needed for the record to put the next read (K={K}) in its own slot all but {target:.0%} of the time')
  ms=(2,4,8,16,32,64,128); need=[]
  for m in ms:
    X=rng.standard_normal((m+1,D)); r=X[1:]/X[0]; own=slot(r.sum(0)/np.sqrt(m),K); at=np.arctan(r)+pi/2
    hi=least(lambda Kr: (slot(total(at,Kr)[1]/np.sqrt(m),K)!=own).mean()>target,K,K)
    need.append(hi); print(f'   n-1={m:3d}  Kr={hi:5d}  Kr/K={hi/K:6.2f}  Kr/(K sqrt(n-1))={hi/K/np.sqrt(m):.2f}')
  a=np.polyfit(np.log(ms),np.log(need),1)[0]; print(f'   Kr grows as (n-1)^{a:.2f}')

print("2. telling the count: a complete record against one a facing short")
levels=(0.2,0.3,0.4); ms=(4,8,16,32,64,128,256); need={level:[] for level in levels}
for m in ms:
  rng=np.random.default_rng(m)
  X=rng.standard_normal((m+1,D)); r=X[1:]/X[0]
  u=np.abs(rng.standard_normal((m,D))); u/=np.linalg.norm(u,axis=0)
  true=np.arctan((u*r).sum(0))+pi/2; at=np.arctan(r)+pi/2; kept={}
  def sep(K):
    if K not in kept:
      short,full=total(at,4*K,u); own=slotof(true,K)
      kept[K]=(slot(short,K)!=own).mean()-(slot(full,K)!=own).mean()
    return kept[K]
  for level in levels: need[level].append(least(lambda K: sep(K)<level,1,2))
for level in levels:
  a=np.polyfit(np.log(ms[2:]),np.log(need[level][2:]),1)[0]
  print(f'level {level}: K needed', dict(zip(ms,need[level])), f' grows as (n-1)^{a:.2f} (from 16 on)')
