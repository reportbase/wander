import numpy as np
rng=np.random.default_rng(0)
def iqr(x): q=np.percentile(x,[25,75]); return q[1]-q[0]
for N in (50_000,100_000, 1_000_000):
    nl=min(10000,N//100); ns=nl//100
    rm=[];rd=[]
    for t in range(400):
        s=rng.standard_cauchy(N)
        b1=s[:N//ns*ns].reshape(-1,ns); b2=s[:N//nl*nl].reshape(-1,nl)
        rm.append(iqr(b2.mean(1))/iqr(b1.mean(1))); rd.append(iqr(np.median(b1,1))/iqr(np.median(b2,1)))
    rm=np.array(rm); rd=np.array(rd)
    print(N,nl,ns,'mean ratio pct1,50,99',np.percentile(rm,[1,50,99]).round(2),'in[1/2,2]',np.mean((rm>0.5)&(rm<2)).round(3),'| median shrink pct1,50,99',np.percentile(rd,[1,50,99]).round(2),'in[7,15]',np.mean((rd>7)&(rd<15)).round(3))
