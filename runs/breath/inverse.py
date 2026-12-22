"""Read and write as inverse operations: exact checks for essay 61.  Places by the share of the stage's weight, fractions.
write W: (x, t) -> (Kx mod 1, (c + t)/K), c the crossings of the join.  read R: its inverse.  w and r: the same with one ring alone."""
import random
from fractions import Fraction as F
random.seed(4); X=lambda:F(random.randint(0,9239),9240)*F(random.randint(1,97),97)
W=lambda x,t,K:((K*x)%1,((K*x)//1+t)/K)
R=lambda y,u,K:((y+(K*u)//1)/K,(K*u)%1)
a=[0]*7; n=0
for K in (2,3,4,5,6,8,16):
    for _ in range(400):
        n+=1; x,t=X(),X(); y,u=W(x,t,K)
        a[0]+= R(y,u,K)!=(x,t) or W(*R(x,t,K),K)!=(x,t)                       # with both rings: undone either way round
        a[1]+= R(x,t,K)!=W(t,x,K)[::-1]                                       # read is write with the rings exchanged
        a[2]+= any((K*((x+j)/K))%1!=x for j in range(K))                      # one ring: read (any slot) then write is nothing
        back={(((K*x)%1)+j)/K for j in range(K)}; a[3]+= len(back)!=K or x not in back   # one ring: write then read is K places, one of them right
        s=[(x,t)];                                                            # a row of 6, read back
        cs=[]
        for _i in range(6): cs.append((K*s[-1][0])//1); s.append(W(*s[-1],K))
        z=s[-1]; got=[]
        for _i in range(6): got.append((K*z[1])//1); z=R(*z,K)
        a[4]+= got!=cs[::-1] or z!=(x,t)                                      # newest first, and home again
        slot=(K*u)//1; a[5]+= slot!=(K*x)//1                                  # looked at only: the slot tells the count and u stays as it is
        a[6]+= (K*R(y,u,K)[1])//1!=(K*t)//1                                   # read back: the ring is as it was before the write, the count gone from it
print(n,"cases, K from 2 to 16")
for k,v in zip(("both rings: read undoes write and write undoes read","read is write with the rings exchanged","one ring: read then write is nothing","one ring: write then read leaves K places, the start among them","six writes come back newest first","looked at, the slot tells the count","read back, the ring is as before the write"),a): print("  ",k+", wrong",v)
