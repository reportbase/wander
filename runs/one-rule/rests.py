"""Long rests, with nothing rounded but K (plans/one-rule.md). A thing rests 99 or 90 reads in 100. Its places then narrow far past what a
machine's 16 figures can hold beside a jump, so here everything is a whole number of 2^-1500. Next places f times home's last step."""
import math,random
from concurrent.futures import ProcessPoolExecutor
S=1<<1500
def run(a):
    kind,num,den,q,seed=a; r=random.Random(seed); R=int(math.pi*2**40)*(S>>40)*1000; w=S; b=int((r.random()-.5)*2**50)*(S>>50); tot=0; miss=0; n=0; jumps=0
    for t in range(60000):
        K=max(2,(2*R+w)//(2*w)); w=R//K; k=b//w; st=k*w+w//2; b-=st; w=max(1,abs(st)*num//den)
        if r.random()<q:
            j=(1 if r.random()<.5 else -1) if kind=="one size" else r.gauss(0,1); j*=q**-.5; b+=int(j*2**45)*(S>>45); jumps+=j*j*(t>500)
        if t>500: x=float(w>>1400)/2.**100; y=float(b>>1400)/2.**100; tot+=x*x; miss+=y*y; n+=1
    return tot/12/jumps, miss/jumps
if __name__=="__main__":
    J=[(k,a,b,q,s) for q in (.01,.1) for k in ("one size","a bell") for a,b in ((1,1),(1,2)) for s in range(8)]
    with ProcessPoolExecutor(4) as e: O=list(e.map(run,J))
    print("Nothing rounded but K: the loss over M, give or take, and missed before the next read over M")
    for i in range(0,len(J),8):
        x=[o[0] for o in O[i:i+8]]; y=[o[1] for o in O[i:i+8]]; m=sum(x)/8; s=(sum((v-m)**2 for v in x)/56)**.5
        print(f"   rests {100-100*J[i][3]:.0f} in 100, {J[i][0]:9s} places {J[i][1]}/{J[i][2]} of the step: {m:.4f} +- {s:.4f}   {sum(y)/8:.3f}")
