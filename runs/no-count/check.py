"""How many of a read's K slots can ever be landed in when a and b come in whole parts, n in all (R1843; Reads and Writes
section 3, "N is never read, only K"). Then a and b stand in n + 1 ways and no more, b of the n parts against a of them.
Two continuous streams stand in every way. Slots are the K even ones, edges tan(j pi/2K); a place on an edge counts with
the slot above. Exact in the counts; the only edge a fraction can fall on is the nexus (Niven), taken by comparing a, b."""
import math
def slot(a,b,K):
    if a==0: return K-1
    if a==b: return K//2                      # the nexus is an edge at even K
    return min(int(2*K*math.atan2(b,a)/math.pi),K-1)
def reached(n,K): return len({slot(n-b,b,K) for b in range(n+1)})
for K in (2,4,8,16,64):
    row=[(n,reached(n,K)) for n in (1,3,7,20,100)]
    first=next(n for n in range(1,4000) if all(reached(m,K)==K for m in range(n,n+3*K)))
    print(f"K = {K:3d}: "+", ".join(f"{n} parts reach {r}" for n,r in row)+f"; all {K} from {first} parts on (looked to {first+3*K-1})")
assert reached(3,8)==4 and all(reached(n,K)<=min(n+1,K) for n in range(1,200) for K in (2,4,8,16,64))
