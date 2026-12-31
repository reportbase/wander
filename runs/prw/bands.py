# How far samples of the plan's sizes stray by themselves: strikes spread evenly, each by itself, no table.
import numpy as np
r=np.random.default_rng(1)
D={1:.6931,2:.2834,4:.0916,8:.0276}
for K in (2,4,8):
    w=np.pi/2/K; n=int(round(1/D[K])); out=[]
    for _ in range(400):
        t=np.arcsin(r.random(400*n)); m=(np.floor(t/w)+.5)*w
        out.append(np.mean(np.log(np.cos(2*m-t)/np.cos(t))))
    print('P3 K',K,'contacts',n,'mean',round(np.mean(out),4),'sd as part of D',round(np.std(out)/D[K],3))
for runs in (1,200):
    x=[np.mean(1-r.random(2000*runs)**2) for _ in range(200)]
    print('P7 tables',runs,'sd as part of mean',round(np.std(x)*1.5,5))
