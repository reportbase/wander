"""How far can the rule be driven, at each ratio, by moves chosen against it? (R1857; seconds)
Places f times as wide as home's last step d. Small moves, K not made whole. A thing at y widths from home is kept in
place i, home steps d = (i + 1/2) w, the next width is f d. Look for the least L with: sum of d^2 <= L * sum of m^2 +
a constant, whatever the moves m. That L is the worst mean square step over M. It is found by the best play against
the rule (value iteration on what is left over the next width, s, from 0 to 1/f), with L halved in on. The grid
makes it computed, not exact. The values are in units of the square of the present width."""
import numpy as np
def finite(f,L,h,ymax=7,it=400):
    s=np.arange(0,1/f+h/2,h); s=s[:]; n=len(s)
    y=np.arange(0,int(ymax/h)+1)*h
    Y=[];C=[];S=[]
    for i in range(ymax):
        yy=y[(y>=i-1e-9)&(y<=i+1+1e-9)]; c=i+.5; Y.append(yy); C.append(np.full(len(yy),c)); S.append(np.abs(yy-c)/(f*c))
    Y=np.concatenate(Y);C=np.concatenate(C);S=np.concatenate(S)
    cost=L*(Y[None,:]-s[:,None])**2
    v=np.zeros(n)
    for k in range(it):
        g=C*C*(1+f*f*np.interp(S,s,v)); new=(g[None,:]-cost).max(1)
        if new.max()>1e5: return False
        if np.abs(new-v).max()<1e-7: return True
        v=new
    return new.max()<1e4
print("ratio f   worst mean square step over M (computed)   by the short proof 1/(1-f)^2   worst loss over M")
for f in (.25,.5,.75,.9,1.,1.25,1.5,1.75,1.9,2.):
    r=[]
    for h in (.02,.01):
        lo,hi=1.,400.
        if not finite(f,hi,h): r.append(np.inf); continue
        for _ in range(12):
            m=(lo*hi)**.5
            if finite(f,m,h): hi=m
            else: lo=m
        r.append(hi)
    print(f"{f:5.2f}     {r[0]:8.2f} {r[1]:8.2f}                          "+(f"{1/(1-f)**2:8.2f}" if f<1 else "    none")+f"              {f*f*r[1]/12:8.3f}",flush=True)
