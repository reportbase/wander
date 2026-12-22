"""K read and K written: exact checks for plans/breath.md, "K on both sides".  A place on a ring is given by the share x of the
stage's weight before it, 0 <= x < 1, in fractions; the K-fold step is x -> Kx with its crossings of the join counted."""
import random, cmath
from fractions import Fraction as F
random.seed(3); X=lambda:F(random.randint(0,9239),9240)*F(random.randint(1,97),97)
step=lambda x,t,K,M:((K*x)%1,((K*x)//1+t)/M)
w=[0]*5
for K in range(2,65):
    for _ in range(60):
        x,t=X(),X(); y,u=step(x,t,K,K); w[0]+= step(u,y,K,K)!=(t,x)            # exchanged, the same step undoes it
        w[1]+= (K*x)//1!=(K*u)//1                                              # crossings on the one = slot of K on the other
        ring=[(x+F(j,K))%1 for j in range(K)]
        w[2]+= len({(K*p)%1 for p in ring})!=1 or sorted((K*p)//1 for p in ring)!=list(range(K))   # K pointers, one place, each crossing once
        back=[(y+j)/K for j in range(K)]; w[3]+= sorted(back)!=sorted(ring)     # one place read back in by K is that ring
print("1. K = 2 to 64, 3,780 pairs: undone by exchanging, wrong",w[0],"; crossings = slot, wrong",w[1],"; a ring of K pointers steps to one place, each count of crossings once, wrong",w[2],"; one place drawn in by K is the ring, wrong",w[3])
bad=0                                                                          # 2. read by K, written by M: covered / overlapped
for K in range(2,13):
    for M in range(2,13):
        N=K*M*6; hit={}
        for i in range(N):
            for j in range(0,N,max(1,N//12)):
                x,t=F(2*i+1,2*N),F(2*j+1,2*N); y,u=step(x,t,K,M); hit.setdefault((y,u%1),0); hit[y,u%1]+=1
        over=max(hit.values())>1; top=max(u for _,u in hit); full=K>=M           # with M > K the keeper never passes K/M
        bad+= (K==M)!=((not over) and full)
        if M>K: bad+= not top<F(K,M)
print("2. read by K and written by M, 2 to 12: nothing doubled and nothing left empty exactly when M = K, wrong",bad)
bad=0; part={}                                                                 # 3. a keeper seen in L slots: is the last write always told?
for K in range(2,13):
    for L in range(2,49):
        amb=sum(1 for l in range(L) if (K*l)//L!=(K*(l+1)-1)//L)                  # slots of L straddling an edge of K
        bad+= (amb==0)!=(L%K==0); part[K,L]=F(amb,L)
        m=0
        while L%K**(m+1)==0: m+=1
        for d in range(1,4):
            a=sum(1 for l in range(L) if (K**d*l)//L!=(K**d*(l+1)-1)//L); bad+= (a==0)!=(d<=m)
print("3. a keeper of L places always tells the last d writes of K exactly when K^d divides L, wrong",bad,"; e.g. K=3, share of L's slots in doubt:",{L:str(part[3,L]) for L in (2,3,4,5,6,9,10)})
bad=0
for _ in range(3000):                                                          # 4. K then M is KM at once
    K,M=random.randint(2,16),random.randint(2,16); x,t=X(),X(); a=step(*step(x,t,K,K),M,M); b=step(x,t,K*M,K*M); c1=(K*x)//1; c2=(M*((K*x)%1))//1
    bad+= a[0]!=b[0] or (K*M*x)//1!=M*c1+c2 or a[1]!=(c2+(c1+t)/K)/M
print("4. K and then M: places agree with KM at once, and crossings M*c1 + c2, wrong",bad)
bad=0; P=lambda z,a:(1-abs(z)**2)/abs(cmath.exp(2j*cmath.pi*a)-z)**2              # 5. the Cauchy on the ring, over the stage's weight; z its place and width (floats)
for K in range(2,17):
    for _ in range(100):
        z=random.uniform(.05,.95)*cmath.exp(2j*cmath.pi*random.random()); y=random.random()
        got=sum(P(z,(y+j)/K) for j in range(K))/K; bad+= abs(got-P(z**K,y))>1e-9*max(1,got)
print("5. out by K: a Cauchy goes to a Cauchy, wrong",bad,"(floats, 1e-9)")
print("   steps of K for a Cauchy that begins 2^-16 wide to come within 1% of the stage:",end=' ')
for K in (2,4,16,256):
    r=(1-2**-16)/(1+2**-16); n=0
    while 2*r/(1-r)>.01 and n<99: r=r**K; n+=1
    print(f"K={K}: {n}",end='; ')
print()
