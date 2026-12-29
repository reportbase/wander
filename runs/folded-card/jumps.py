# the page's shoved card two ways: the fold moved in one jump between beats (the paper's), and drawn out over the beat (the page's)
import random,math
def go(q,s,smooth,n=60000):
    g=random.Random(1);r=-1.;v=0.;T=2**.5/4;S=0;u0=0
    def run(r,v,left):
        for _ in range(500):
            d=1 if r>0 else -1 if r<0 else (1 if v>0 else -1 if v<0 else 0)
            if d==0:return r,v
            a=abs(r);w=v*d;t=w+math.sqrt(w*w+2*a)
            if t>=left:return r+v*left-d*left*left/2,v-d*left
            v=(v-d*t)*q;r=0.;left-=t
            if abs(v)<1e-7:v=0
        return r,v
    for i in range(n):
        m=g.gauss(0,s)
        if smooth:u=m/T;v+=u0-u;u0=u
        r,v=run(r,v,T)
        if not smooth:r-=m
        if i>n/2:S+=r*r
    return math.sqrt(S/(n/2))/s
for s in(1/16,.16,4/16):print(round(s*16,2),[(q,round(go(q,s,0),2),round(go(q,s,1),2)) for q in(.5,.75)])
