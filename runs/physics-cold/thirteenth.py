"""Checks for the cold reading of section 11 of Reads and Writes in Physics (plans/physics-cold-13.md).
Run from the repository's root: python3 -I runs/physics-cold/thirteenth.py  (numpy, scipy; a few seconds).
Output kept in thirteenth.txt."""
import re, json, math
import numpy as np
from scipy.stats import chi2
med=lambda x:round(float(np.median(x)),3)
print('[1] seeds: the primary set of runs/tcf/run1.txt')
L=open('runs/tcf/run1.txt').read().split('== reported beside')[0].splitlines(); K=[]
for l in L:
    m=re.search(r'rmax\s+([\d.]+) p\s+([\d.]+) sqrt\(u\)\s+([\d.]+) slope (\S+)',l)
    if m: K.append((float(m[1]),float(m[2]),float(m[3]),None if m[4]=='none' else float(m[4]),'on bound' in l))
print('  fitted',len(K),', on a bound',sum(k[4] for k in K),', at the floor p = 0.02:',sum(k[1]==.02 for k in K),', median p',med([k[1] for k in K]))
off=[k for k in K if not k[4]]; print('  off the bounds',len(off),': median p',med([k[1] for k in off]))
s=[k[3] for k in K if k[3] is not None]; print('  tail slopes',len(s),', median',med(s),', range',min(s),max(s),', above -1:',sum(x>-1 for x in s))
print('  kernels whose farthest point is under 2 fitted scales:',sum(k[0]<2*k[2] for k in K),'; under one:',sum(k[0]<k[2] for k in K))
print('  the 2Dt falls as r^-(2p+2): p 0.10 gives',round(-2*.104-2,2),', p 0.5 gives -3; median slopes, wind -2.02, animal -2.42; medians of p, wind 0.10, animal 0.16')
print('[2] a mixture of scales of the turn\'s own kernel (p = 1/2), scales lognormal in ln with sd S: slope at 2 to 10 median scales')
z=np.linspace(-8,8,4001); w=np.exp(-z*z/2)
for S in(0,.5,1,1.5):
    a=np.exp(S*z); f=lambda r:np.sum(w*a**-2*(1+(r/a)**2)**-1.5)
    print('  S',S,':',round(math.log(f(10)/f(2))/math.log(5),2))
print('[3] relief: the octave with the most, from plans/ref/ref-run2.txt')
for b in open('plans/ref/ref-run2.txt').read().split('\n\n'):
    q=[(int(k),float(v)) for k,v in re.findall(r'k (\d) \[.*?RMS\s+([\d.]+) m',b)]; m=re.search(r'^([A-Z][\w ]*): R ',b,re.M)
    if q and m: print('  ',m[1],[v for _,v in q],'most at k =',max(q,key=lambda r:r[1])[0])
print('  degrees 64 to 255 are wavelengths of',round(2*math.pi/64,3),'to',round(2*math.pi/255,3),'radii')
print('[4] the weak value: A tan(phi) by band, and the paper\'s own curve over the bare one (three points of the plan)')
P=json.load(open('runs/wvd/iinuma-fig2.json')); r=lambda p:p[1]*math.tan(math.radians(p[0]))
for a,b in((4,9),(9,46),(46,51)):
    v=[r(p) for p in P if a<=abs(p[0])<=b]; print(f'  |phi| {a} to {b}: n {len(v)}, median {med(v)}, {min(v):.2f} to {max(v):.2f}')
v=[r(p) for p in P if 9<=abs(p[0])<=46]; print('  of the',len(v),'between 10 and 45, inside 1.15 to 1.30:',sum(1.145<=x<=1.305 for x in v),sorted(round(x,2) for x in v))
C={40:1.43,20:3.33,10:6.91}; print('  curve over bare:',[round(c*math.tan(math.radians(d)),3) for d,c in C.items()])
for d in C:
    q=[p[1]/math.copysign(C[d],p[0]) for p in P if abs(abs(p[0])-d)<.1]; print('   data over the paper\'s curve at',d,':',[round(x,2) for x in q])
q=[]
xs=sorted(C)
for p in P:
    a=abs(p[0])
    if 9<=a<=46: q.append(p[1]*math.tan(math.radians(p[0]))/np.interp(a,xs,[C[x]*math.tan(math.radians(x)) for x in xs]))
print('  the 16 over the paper\'s curve: median',med(q),', range',round(min(q),2),'to',round(max(q),2))
print('[5] the loops: p of each chi2 told')
for n,x,d in(('NV',16148,100),('light, phases',194.4,113),('light, visibilities',167.2,112),('Du 2007',386.9,52),('Du 2007 exchanged',105,52),('pure point a',36,35),('pure point e',39.5,40),('e as set',92.6,40)):
    print(f'  {n}: {x} on {d}, p {chi2.sf(x,d):.1e}')
print('[6] one bit after a jump: measured over the integrated drift')
D={1:(87,81.8,75.4),5:(270.5,227.1,125),10:(496.6,404.7,146.4)}
M={'LIGO':{1:(78,74,77),5:(262,213,118),10:(491,402,133)},'KiDS':{1:(92,96,68),5:(263,228,115),10:(489,386,132)}}
q=[m/d for s in M for k in D for m,d in zip(M[s][k],D[k])]; print('  all 18 ratios',round(min(q),3),'to',round(max(q),3))
print('  against the plan\'s 41 cycles at one decade: ',[round(x/41,2) for x in(78,92)])
