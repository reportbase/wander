"""Where J comes into answers that lean (plans/leaning-k.md, "Where J comes in"). On a pair's ring, u once right round, the
even weight, 2K places right round. What is counted: the share of what the whole tells of a small shift of the nexus."""
import math
import numpy as np
from scipy.stats import cauchy
M=2**16; u=(np.arange(M)+.5)/M*2*math.pi; J=lambda K:1-(math.sin(math.pi/(2*K))/(math.pi/(2*K)))**2
def kept(P):
    "P: chance of each place at each u, columns adding to 1. The mean square, over places, of the place's mean of cos u, over 1/2"
    w=P.mean(1); return float((w*((P*np.cos(u)).mean(1)/w)**2).sum()*2)
print("A. The place kept is the one in which u + e falls, e by one law at every place. Share kept, against (1 - J) x (mean of cos e)^2")
for nm,q in (("even over 1 either way",(np.minimum(u,2*math.pi-u)<1)*1.),("bell, 0.8 wide",sum(np.exp(-(u+2*math.pi*k)**2/2/.64) for k in range(-3,4))),("two answers, at 0 or at 1.5",None)):
    if q is None: q=np.zeros(M); q[0]=.7; q[int(1.5/2/math.pi*M)]=.3
    q=q/q.sum(); c=abs((q*np.exp(1j*u)).sum())**2
    for K in (2,3,4,8):
        S=np.array([((u>=math.pi*j/K)&(u<math.pi*(j+1)/K))*1. for j in range(2*K)])
        P=np.real(np.fft.ifft(np.fft.fft(S,axis=1)*np.conj(np.fft.fft(q)),axis=1)); k=kept(P)
        if nm.startswith("two"):   # a lean with a side to it: count the shift both ways
            w=P.mean(1); k=float((w*np.abs((P*np.exp(1j*u)).mean(1)/w)**2).sum())
        print(f"   {nm:28s} K = {K}: {k:.5f}  {(1-J(K))*c:.5f}"); assert abs(k-(1-J(K))*c)<2e-4
print("B. A thing near home whose answer leans as the Cauchy, the K places either side laid evenly in that lean's own weight:")
print("   share kept of what the answer tells, against 1 - J; and how much farther off home stands of a thing that moves, its -1/4 power")
for K in (1,2,3,4,8):
    E=np.concatenate(([-np.inf],np.tan(math.pi*(np.arange(1,2*K)/(2*K)-.5)),[np.inf])); f=cauchy.pdf(E); f[[0,-1]]=0; k=float((np.diff(f)**2*2*K).sum()/.5)
    print(f"   {'side alone' if K==1 else 'K = '+str(K):10s} {k:.5f}  {1-J(max(K,2)):.5f}   {k**-.25:.4f}"); assert abs(k-(1-J(max(K,2))))<1e-9
print("C. By one photon's law at K = 2 a read keeps 1/2: (1 - J) = %.4f times the lean's own share %.4f = pi^2/16"%(1-J(2),.5/(1-J(2))))
