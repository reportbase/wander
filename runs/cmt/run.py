"""CMT run 1: the dates of Halley's passages, read by the figures of plans/cmt-plan.md. Dates in runs/cmt/dates.txt: year month day."""
import numpy as np
from cmt import *
def jd(y,m,d):
    greg=(y,m,d)>=(1582,10,15)
    if m<3: y-=1; m+=12
    return np.floor(365.25*(y+4716))+np.floor(30.6001*(m+1))+d-1524.5+((2-np.floor(y/100)+np.floor(np.floor(y/100)/4)) if greg else 0)
EL={'J':(34.33479152,3034.90371757,14.27495244,.18199196,.04853590,.00018026,-.00012452,.06064060,-.35635438,38.35125),
    'S':(50.07571329,1222.11494724,92.86136063,.54179478,.05550825,-.00032044,.00025899,-.13434469,.87320147,38.35125)}   # JPL, 3000 BC to 3000 AD
def lon(p,j):
    L,Ld,g,gd,e,ed,b,cc,ss,f=EL[p]; T=(j-2451545)/36525; r=np.radians
    m=L+Ld*T+b*T*T+cc*np.cos(r(f*T))+ss*np.sin(r(f*T)); w=g+gd*T; e=e+ed*T; M=r(m-w); E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))+r(w)
D=[tuple(float(x) for x in l.split()[:3]) for l in open('runs/cmt/dates.txt') if l.strip() and l[0]!='#']
D=sorted((int(a),int(b),cc) for a,b,cc in D); J=np.array([jd(*d) for d in D]); F={p:kick(p) for p in PL}
def show(name,sel):
    j=J[sel]; T=(j/365.25)[:,None]; pl={p:(lon(p,j)-LP)[:,None] for p in PL}; R=read(T,pl,F); print(name,len(j),'dates')
    for k,v in R.items(): print(f'  {k:26s}{v[0]:6.2f}')
    b=R['kept, Jupiter, Saturn'][0]; print('  all three over: kept alone',f"{b/R['kept wait alone'][0]:.2f}, even waits {b/R['even waits'][0]:.2f}, Jupiter alone {b/R['Jupiter alone'][0]:.2f}, kept and Jupiter {b/R['kept and Jupiter'][0]:.2f}")
    return T,pl
if __name__=='__main__':
    T,pl=show('All',slice(None)); show('From 837 on',np.array([d[0]>=837 for d in D]))
    W=np.diff(T[:,0]); w=size(W); a=np.degrees(pl['J'][1:-1,0])%360; fJ=at(F['J'],pl['J'][1:-1,0]); fS=at(F['S'],pl['S'][1:-1,0])
    print('Passage, Jupiter past the place of the passage, wait before, wait after, by the kept wait and the two planets')
    for i in range(len(a)): print(f'  {D[i+1][0]:5d} {a[i]:5.0f} {W[i]:7.2f} {W[i+1]:7.2f} {wait(w[i]+fJ[i]+fS[i]):7.2f}')
