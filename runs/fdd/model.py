"""FDD: the model's numbers for plans/fdd-plan.md, from F(d, d) alone, computed before the plan was written (no data)."""
import mpmath as mp
mp.mp.dps=30
def edges(m):
    e=[mp.mpf(1)]
    for _ in range(m-1):
        e=[x/(1+mp.sqrt(1+x*x)) for x in e]+[mp.mpf(1)]+[x+mp.sqrt(1+x*x) for x in e]
    return e
M=12
E=edges(M)
def cdf(d): return lambda s: mp.betainc(mp.mpf(d)/2,mp.mpf(d)/2,0,s/(1+s),regularized=True)
def D(p):
    m=int(round(mp.log(len(p),2))); return mp.fsum(q*mp.log(q*2**m,2) for q in p if q>0)
for d in (1,2,3,4,6,8):
    F=cdf(d); v=[mp.mpf(0)]+[F(x) for x in E]+[mp.mpf(1)]; p=[v[i+1]-v[i] for i in range(len(v)-1)]
    lev={M:p}
    q=p
    for m in range(M-1,0,-1):
        q=[q[2*i]+q[2*i+1] for i in range(len(q)//2)]; lev[m]=q
    Dm=[D(lev[m]) for m in range(1,9)]
    push=[]
    for n in range(0,5):
        dd=n+6; P=lev[dd]; W=[mp.fsum(P[j*64+w] for j in range(2**n)) for w in range(64)]; push.append(D(W))
    # forgetting at depth: H(b1|digits 2..7) = 1 - D_7 + D_6(T#)
    W=[mp.fsum(lev[7][j*64+w] for j in range(2)) for w in range(64)]
    H=1-D(lev[7])+D(W)
    print(d,'D1..8',[mp.nstr(x,5) for x in Dm]); print('  D6 after n=0..4',[mp.nstr(x,4) for x in push]); print('  H(b1|2..7)',mp.nstr(H,6))
