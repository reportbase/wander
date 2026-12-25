"""WSC: one machine for every rule (plans/wsc-plan.md). A thing on a ring, its place in parts of the whole round (the
writer's figure for a relation of a and b, once round for half a turn of the pair). At each read the ring is cut into 2K
even places from home, home an edge; the place the thing is in is kept; home goes to its middle. Only the rule for the
next places' width differs:
  write  f     f of home's last step, all places there (R1857 has f = 1/2, R1854 f = 1)
  mean   r     r of the root mean square of home's steps, over about ten reads (R1856 has r = 1)
  std    n     the standard coder's table for n bits: 2^(n-1) places a side, the farthest taking all beyond it, the width
               times 1.1^table[place]. Its published least and greatest widths are left out, so that nobody has to set its gain
  held   w     a width told beforehand and held
Bits are counted by one code for all, the ideal length -log2 of the share so far of the side and place together (counts
begun at 1/2); a place past the 16th is told by its doubling and then its own figures, counted whole. ctx: the shares kept
apart by the size of the place kept at the read before."""
import math
TABLE={2:(-1,2),3:(-1,-1,2,4),4:(-1,-1,-1,-1,2,4,6,8),5:(-1,)*8+(1,2,4,6,8,10,13,16)}      # IMA/DVI (4 bits), SWF ADPCM (2 to 5)
def wrap(x): return x-math.floor(x+.5)
def follow(moves,kind,par,q=0.,ctx=False,block=256,skip=256,floor=2.**-40):
    """moves: the thing's changes between reads, in rounds; q the record's own last figure, in rounds. Gives bits a read; log2 of
    the root mean square gap just after a read; the mean over blocks of the same; the mean log2 gap; the doublings in the middle K"""
    lg=math.log2; C=[[.5]*96 for _ in range(5)]; N=[48.]*5; w=.25; d=.1; B=S=blk=ml=0.; n=0; seg=[]; ks=[]; ms=w*w; T=TABLE[par] if kind=="std" else (); top=len(T); q2=q*q/12+1e-30; z=0
    for t,m in enumerate(moves):
        K=max(2,round(.5/w)); v=w; w=.5/K; i=math.floor(d/w); a=i if i>=0 else -1-i
        if top and a>=top: a=top-1; i=a if i>=0 else -1-a
        raw=0 if a<16 else (a+1).bit_length()-1; c=a if a<16 else min(47,12+raw); k=c if i>=0 else 48+c; st=(i+.5)*w; e=d-st
        if t>=skip:
            B+=raw-lg(C[z][k]/N[z]); g=e*e+q2; S+=g; blk+=g; ml+=lg(g); n+=1
            if n%16==0: ks.append(K)
            if n%block==0: seg.append(.5*lg(blk/block)); blk=0.
        C[z][k]+=1; N[z]+=1
        if ctx: z=min(4,a.bit_length())
        if kind=="write": w=par*abs(st)
        elif top: w=min(.25,v*1.1**T[a])          # its own width, not the one made to fit a whole K
        elif kind=="mean": ms+=(st*st-ms)/10; w=par*math.sqrt(ms)
        else: w=par
        if w<floor: w=floor
        d=wrap(e+m)
    ks.sort(); return B/n,.5*lg(S/n),sum(seg)/len(seg),.5*ml/n,lg(ks[len(ks)//2])
def at(curve,b,j):
    "the curve's log2 gap at b bits, straight between its points; None past its ends"
    c=sorted((x[0],x[j]) for x in curve)
    for (x0,y0),(x1,y1) in zip(c,c[1:]):
        if x0<=b<=x1 and x1>x0: return y0+(y1-y0)*(b-x0)/(x1-x0)
    return None
CURVE={"std":(2,3,4,5),"mean":(4.,2.8,2.,1.4,1.,.7,.5,.35,.25,.18,.125)}
def nearer(w,curve,j):
    """how many bits nearer the write is than the curve at the same bits a read; negative, farther. With it -1 where the curve ends at
    fewer bits (it is then at the most this much nearer), +1 where the curve begins at more (at the least this much), 0 between"""
    y=at(curve,w[0],j); c=sorted((x[0],x[j]) for x in curve)
    return (y-w[j],0) if y is not None else (min(v for _,v in c)-w[j],-1) if w[0]>c[-1][0] else (c[0][1]-w[j],1)
