"""What gives way just when a thing has gone one place.

Home stands at whole places. It holds until the thing is G places from it, and then goes one place toward the thing.
G is the reach. G = 1 is the rule of runs/when-it-leaves (a read when the thing has gone one place).
Exact mathematics and paths made for it: no evidence about the world, but for section B, which puts in the sizes and
the law that Petkovic and others (2016) published for their rings. About five seconds."""
import math, random
from fractions import Fraction as F

print("A. One place at a time, given way to at a reach of G places")
def steady(G): return G*G-G+F(1,3)                 # mean of x^2 for x even from G-1 to G
def chance(G): return (G*G+(1-G)**2)/6             # a fair walk begun at G-1, ended at -G or G
def back(G): return 1/(2*G)                        # the share of acts that undo the one before
def bit(p): return 0.0 if p in (0,1) else -(p*math.log2(p)+(1-p)*math.log2(1-p))
def walk(G,n,k=40,seed=1):                         # k steps to a place, one act at a time
    r=random.Random(seed); g=int(G*k); home=x=0; sq=t=acts=undo=0; last=0
    for _ in range(n):
        x+=1 if r.random()<.5 else -1
        d=x-home; sq+=d*d; t+=1
        if abs(d)>=g:
            s=1 if d>0 else -1; home+=s*k; acts+=1; undo+=(s==-last); last=s
    return sq/t/k/k, acts, undo/acts, (n/k/k)/acts
print("   G     off^2 steady  off^2 chance   (walked)   acts undone (walked)  bit an act   chance, act for act")
for G in (F(1,2),F(5,8),F(3,4),F(1),F(5,4),F(3,2),F(2)):
    u=2*G-1
    w=walk(G,6000000) if G>F(1,2) else None
    print(f"  {float(G):5.3f}   {float(steady(G)):8.4f}     {float(chance(G)):8.4f}     "
          +(f"{w[0]:7.4f}" if w else "   -   ")+f"     {float(back(G)):6.3f}"+(f"  ({w[2]:5.3f})" if w else "   (-)  ")
          +f"      {bit(float(back(G))):6.3f}        "+(f"{float(chance(G)/u):6.4f}" if u else "no end of acts"))
assert steady(F(1,2))==F(1,12)==chance(F(1,2)) and chance(F(1))==F(1,6) and steady(F(1))==F(1,3)
print("  at G = 1/2 both are 1/12, the quantization loss alone (exact)")
best=min((F(i,1000) for i in range(501,3000)),key=lambda G:chance(G)/(2*G-1))
print("  chance, act for act, (1 + u^2)/(12u) with u = 2G - 1: least at G =",best,"where it is",chance(best)/(2*best-1))

print("\nB. A superconducting ring: G = sqrt((R/xi)^2/3 + 1/6), in flux quanta (Petkovic 2016, eq. 2, the middle count)")
print(f"  G = 1/2 at R/xi = {math.sqrt(3*(1/4-1/6)):.4f};  G = 1 at R/xi = {math.sqrt(3*(1-1/6)):.4f} (the root of 5/2)")
for R,x0 in ((288,214),(406,202),(538,208),(780,190)):
    g=lambda t: math.sqrt((R/(x0*(1+t*t)/(1-t*t)))**2/3+1/6)
    lo,hi=0.0,0.999
    if g(0)<1: s="under 1 at every warmth"
    else:
        for _ in range(60):
            m=(lo+hi)/2; lo,hi=(m,hi) if g(m)>1 else (lo,m)
        s=f"G = 1 at {lo:.2f} of the warmth where the wire stops superconducting"
    print(f"  R = {R} nm: G = {g(.4):.2f}, {g(.6):.2f}, {g(.8):.2f} at 0.4, 0.6, 0.8 of that warmth; {s}")

print("\nC. A home in a row of like hollows, tied to the thing by a spring (Prandtl, Tomlinson); e = depth over spring")
def reach(e): return (math.sqrt(e*e-1)+math.acos(-1/e))/(2*math.pi)
lo,hi=1.0001,20
for _ in range(80):
    m=(lo+hi)/2; lo,hi=(m,hi) if reach(m)<1 else (lo,m)
print(f"  G = 1/2 at e = 1;  G = 1 at e = {lo:.4f};  G at e = 2, 3, 6, 10: "+", ".join(f"{reach(e):.3f}" for e in (2,3,6,10)))
def rest(f,x,h,n=4000):                            # slide downhill, no speed kept, till it rests
    for _ in range(n): x-=h*f(x)
    return x
def others(e):                                     # the hollows that could hold it when it gives way
    X=reach(e)+1e-3; out=[]
    for n in range(-4,6):
        x=rest(lambda x:(x-X)+e*math.sin(2*math.pi*x)/(2*math.pi),n+.02 if n<X else n-.02,.5/(1+e))
        if abs(x-n)<.5 and n not in out: out.append(n)
    return out
for e in (1.5,3,4.5,4.7,8): print(f"  e = {e}: gives way at {reach(e):.3f} of a place, and could then rest at", others(e))

print("\nD. A magnet with m like easy directions right round, in a field that turns; h = the field, 1 where nothing holds")
def reachm(h,m):
    s=math.sqrt((1-h*h)/(1-1/m/m))                 # sin(m p) where it gives way, p past a quarter place
    p=(math.pi-math.asin(s))/m
    return (p+math.atan2(s/m,math.sqrt(1-s*s)))*m/(2*math.pi)
for m in (4,6,8):
    lo,hi=1/m+1e-9,1-1e-9
    for _ in range(80):
        k=(lo+hi)/2; lo,hi=(k,hi) if reachm(k,m)>1 else (lo,k)
    print(f"  m = {m}: G runs from {reachm(1/m+1e-9,m):.3f} at h = 1/{m} to {reachm(1-1e-9,m):.3f} at h = 1;  G = 1 at h = {lo:.4f};"
          " under h = 1/m it never gives way")
def turn(h,m,way,rounds=2,n=720):
    p=0.0; seen=[]; at=0; gave=[]
    for i in range(1,rounds*n+1):
        th=way*2*math.pi*i/n
        for _ in range(400):
            d=h*math.sin(p-th)+math.sin(m*p)/m; p-=.8*d/(1+h)
            if abs(d)<1e-10: break
        k=round(p*m/(2*math.pi))
        if k!=at: gave.append(abs(th*m/(2*math.pi)-at)); seen.append(k-at); at=k
    return sorted(set(seen)),len(seen),min(gave),max(gave)
for m,h in ((6,.8),(6,.5),(4,.6)):
    a=turn(h,m,1); b=turn(h,m,-1)
    print(f"  m = {m}, h = {h}: reach {reachm(h,m):.3f};  turned twice round: steps {a[0]} x {a[1]}, given way at {a[2]:.3f} to {a[3]:.3f};"
          f"  the other way: {b[0]} x {b[1]}")

print("\nE. A block on a spring: gives way at S/k, S the hold at rest, and goes 2(S - M)/k with no drag, M the hold moving")
for q in (F(1,2),F(4,5),F(9,10)): print(f"  M = {q} S: it goes {2*(1-q)} of the way to the thing")
