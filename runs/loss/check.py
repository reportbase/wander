"""A comet with a loss: Mercury's turning, pushed hardest at each closest passage, a share lost each round (plans/loss.md).
Unit: one round of the Sun is 1, angles in rounds of the axis unless said. A minute or less."""
import numpy as np
E_,BAC=0.20563,2.2e-4; N=48; tp=2*np.pi
M=np.arange(2*N)*np.pi/N; u=M.copy()
for _ in range(50): u=u-(u-E_*np.sin(u)-M)/(1-E_*np.cos(u))
f=2*np.arctan2(np.sqrt(1+E_)*np.sin(u/2),np.sqrt(1-E_)*np.cos(u/2)); R3=(1-E_*np.cos(u))**-3
# the push on an axis off by a little, over the round: how bunched it is
w=R3*np.cos(2*(1.5*M-f)); near=lambda a: (np.abs((M+np.pi)%tp-np.pi)<=a*np.pi+1e-9)
HEAD=f'1. The push back on an axis a little off, over one round: {w[near(1/3)].sum()/w.sum():.2f} of the whole in the third of the time about the closest passage, {w[near(.5)].sum()/w.sum():.2f} in the half; its size {w.mean():.3f} (7e/2 - 123e^3/16 = {3.5*E_-123*E_**3/16:.3f})'
per=lambda b: 1/np.sqrt(3*b*w.mean()); HEAD+=f'\n   so a small swing about the place takes {per(BAC):.0f} rounds, {per(BAC)*87.969/365.25:.1f} years'
def go(x,v,loss,rounds,b):
    """x: the axis less 1.5 rounds a round (radians); v its pace less 1.5; loss: the share of v lost a round."""
    h=tp/N; c=loss/tp; A=lambda x,v,k: -1.5*b*R3[k%(2*N)]*np.sin(2*(x+1.5*M[k%(2*N)]-f[k%(2*N)]))-c*v
    for r in range(rounds):
        for i in range(N):
            k=2*i; a1=A(x,v,k); a2=A(x+h/2*v,v+h/2*a1,k+1); a3=A(x+h/2*v+h*h/4*a1,v+h/2*a2,k+1); a4=A(x+h*v+h*h/2*a2,v+h*a3,k+2)
            x,v=x+h*v+h*h/6*(a1+a2+a3),v+h/6*(a1+2*a2+2*a3+a4)
    return x,v          # after a round the other end is to the Sun: half a turn, which sin 2x does not see
def ends(l):
    n=721; x0=np.linspace(-np.pi,np.pi,n); x,v=go(x0.copy(),np.zeros(n),l,900,BAC); off=np.degrees(np.abs((x+np.pi/2)%np.pi-np.pi/2)); inside=np.abs(np.abs(x0)-np.pi/2)>np.radians(3)
    r=f'2. Share lost {l:.2f}: degrees off the nearer end after 900 rounds, the middle one {np.median(off[inside]):.4f}, the most {off[inside].max():.4f}; small swings go down by {np.exp(-l/2):.4f} a round'
    if l:
        end=np.round(x/np.pi).astype(int)%2; want=(np.abs(x0)>np.pi/2).astype(int); r+=f'\n   the end kept is the one that was nearer at the start: {np.sum((end==want)[inside])} of {inside.sum()} starts over 3 degrees from half way'
    return r
def edge(_):
    xs=np.linspace(np.pi/2-np.radians(1),np.pi/2+np.radians(1),801); x,v=go(xs.copy(),0*xs,.01,1500,BAC); ch=np.degrees(xs[1:][np.diff(np.round(x/np.pi).astype(int))!=0])-90
    return f'   801 starts within a degree of half way, 0.01 lost: the end kept changes {len(ch)} time(s), at {np.round(ch,2)} degrees from half way'
def tie(_):
    r=['3. The kept going v becomes (1 - l)v - S x and the place x + v. How far off before a passage, in moves of the thing: moves by chance (root mean square), going on evenly (and l/S)']
    for l in (0,.1,.5,1.):
        row=[]
        for S in (.2,.5,1.):
            A=np.array([[1-l,-S],[1-l,1-S]]); P=np.zeros((2,2)); Q=np.diag([0,1.]); x=v=0.
            for _ in range(20000 if l else 0): P=A@P@A.T+Q
            for _ in range(800 if l else 0): v=(1-l)*v-S*x; x=x+v+1
            row.append(f'S {S}: {np.sqrt(P[1,1]):.2f}, {x:.2f} ({l/S:.2f})' if l else f'S {S}: grows without end, and never settles')
        r.append(f'   l {l}: '+'; '.join(row))
    return '\n'.join(r)
if __name__=='__main__':
    from multiprocessing import Pool
    print(HEAD)
    with Pool(4) as p:
        R=[p.apply_async(g,(a,)) for g,a in ((ends,0),(ends,.01),(ends,.03),(edge,0),(tie,0))]
        for r in R: print(r.get())
