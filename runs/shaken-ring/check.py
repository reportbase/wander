"""Shaking a home held in a row of like hollows, while the thing holds still (plans/shaken-ring.md).
Hollows at the whole numbers, one place apart; the thing at x; the tie a spring, energy (n - x)^2/2; the shaking T, in
the same unit. Home at n goes to n +- 1 at a pace exp(-(E' - E)/2T): the plain law of a shaken thing, put in.
KILL: if the order of the goings, with no times, does not tell x as closely as 1/sqrt(N I), within a fifth."""
import math, random
def side(n,x,T): return 1/(1+math.exp(max(-700,min(700,(n-x)/T))))  # goes up, by the two paces
def still(x,T,M=60):
    w={n:math.exp(-(n-x)**2/(2*T)) for n in range(-M,M+1)}; z=sum(w.values()); return {n:v/z for n,v in w.items()}
def pace(n,x,T): return math.exp(-(0.5-(x-n))/(2*T))+math.exp(-(0.5+(x-n))/(2*T))
def info(x,T):
    p=still(x,T); r=sum(p[n]*pace(n,x,T) for n in p)
    return sum(p[n]*pace(n,x,T)/r*side(n,x,T)*(1-side(n,x,T)) for n in p)/T**2, r
xs=[i/20-0.5 for i in range(20)]
print("1. WHERE HOME STANDS, taken by itself (mean over x), in places")
print("   T      home off, mean square   its long mean off x, at most")
for T in (0.02,0.05,0.1,0.2,0.3,0.5,1.0):
    ms=b=0
    for x in xs:
        p=still(x,T); ms+=sum(p[n]*(n-x)**2 for n in p)/20; b=max(b,abs(sum(p[n]*n for n in p)-x))
    print("   %-5g  %.4f                  %.2g   (4 pi T e^(-2 pi^2 T) = %.2g)"%(T,ms,b,4*math.pi*T*math.exp(-2*math.pi**2*T)))
print("   not shaken: mean square 1/12 = %.4f, and off by up to 0.5"%(1/12))
print("\n2. THE ORDER OF THE GOINGS, no times kept: what one going tells of x (I), and how long it takes")
print("   T      I at x=0   0.25     0.5      least over x   goings for 1/10 of a place, worst x   time for one, x=0")
for T in (0.05,0.1,0.15,0.2,0.3,0.5,1.0):
    v=[info(x,T)[0] for x in xs]
    print("   %-5g  %-9.3g  %-7.3g  %-7.3g  %-13.3g  %-36.0f  %.3g"%(T,info(0,T)[0],info(.25,T)[0],info(.5,T)[0],min(v),100/min(v),1/info(0,T)[1]))
def walk(x,T,N,rng):
    n=round(x); up={}
    for _ in range(N):
        u=rng.random()<side(n,x,T); a=up.setdefault(n,[0,0]); a[0]+=u; a[1]+=1; n+=1 if u else -1
    return up
def guess(up,T):
    lo,hi=-5,5
    for _ in range(45):
        m=(lo+hi)/2
        if sum(a-c*side(n,m,T) for n,(a,c) in up.items())>0: lo=m
        else: hi=m
    return (lo+hi)/2
print("\n3. TRIED: x told from the order alone, 300 rings, T = 0.2, x spread over a place")
rng=random.Random(1); worst=0
for N in (100,1000,10000):
    e=q=0
    for k in range(300):
        x=(k+.5)/300-.5; e+=(guess(walk(x,.2,N,rng),.2)-x)**2/300; q+=1/(N*info(x,.2)[0])/300
    r=math.sqrt(e/q); worst=max(worst,abs(r-1)) ; print("   %-6d goings: off by %.4f of a place; 1/sqrt(N I) = %.4f"%(N,math.sqrt(e),math.sqrt(q)))
print("   KILLED" if worst>.2 else "   not killed")
print("\n4. T TAKEN WRONG by a tenth, 100,000 goings, x = 0.3: ",end="")
u=walk(.3,.2,100000,rng); print("told as %.4f; with T right %.4f"%(guess(u,.22),guess(u,.2)))
print("\n5. THE THING SHAKEN AS WELL, by s a going, and home held or not: only x - n enters, so a knock to the row of")
print("   hollows is a move of the thing. Best mean square then is about s/sqrt(I): s = 0.01, T = 0.2: %.4f"%(0.01/math.sqrt(sum(info(x,.2)[0] for x in xs)/20)))
