"""FPK model: what the two routes to K read off an ideal cavity seen through the OSA (0.02 nm, sampled 0.01 nm).
No data. K by width: 2*pi / FWHM in phase (exact Airy inversion); K by contrast: from C = Tmax/Tmin via
gamma = 1/sqrt(C), R = (1-gamma)/(1+gamma), K = pi*sqrt(R)/(1-R). The ideal cavity gives the two equal."""
import numpy as np
def fin(R): return np.pi*np.sqrt(R)/(1-R)
def R_from_C(C):
    g=1/np.sqrt(C); return (1-g)/(1+g)
def R_from_fwhm(d):   # d: FWHM in phase (radians); sin(d/4)=(1-R)/(2 sqrt R)
    x=np.sin(d/4); s=-x+np.sqrt(x*x+1); return s*s
def airy(phi,R): return (1-R)**2/(1-2*R*np.cos(phi)+R*R)
def routes(y, dl, fsr):
    """y sampled every dl nm; returns K by width and by contrast, averaged over whole orders."""
    n=len(y); per=fsr/dl
    pk=[]; 
    for k in range(int(n/per)):
        a=int(k*per); b=int((k+1)*per)
        if b>=n: break
        pk.append((a,b))
    Kw=[];Kc=[]
    for a,b in pk:
        seg=y[a:b]; i=np.argmax(seg); top=seg[i]; bot=seg.min()
        # FWHM by linear interpolation about the peak, on the full trace
        j=a+i; half=(top+bot)/2  # half height above the floor, as the Airy's own FWHM is above zero; use top/2 of Airy
        half=top/2
        L=j
        while L>0 and y[L]>half: L-=1
        Rr=j
        while Rr<n-1 and y[Rr]>half: Rr+=1
        if L<=0 or Rr>=n-1: continue
        l=L+(half-y[L])/(y[L+1]-y[L]); r=Rr-1+(y[Rr-1]-half)/(y[Rr-1]-y[Rr])
        fw=(r-l)*dl; Kw.append(fin(R_from_fwhm(2*np.pi*fw/fsr))); Kc.append(fin(R_from_C(top/bot)))
    return np.median(Kw), np.median(Kc)
if __name__ == '__main__':
  dl=0.01; lam=np.arange(1091,1101,dl)
  print(' L mm  FSR nm   R    K true   K width  K contrast  (OSA 0.02 nm Gaussian FWHM)')
  for L in [1.3,2.3,3.3,4.8]:
      fsr=1096**2/(2*L*1e6)
      for R in [0.3,0.5,0.7,0.85,0.95]:
          fine=np.arange(1091,1101,0.0005); phi=4*np.pi*L*1e6/fine
          t=airy(phi,R); s=0.02/2.3548; ker=np.exp(-0.5*(np.arange(-0.06,0.06+1e-9,0.0005)/s)**2); ker/=ker.sum()
          tb=np.convolve(t,ker,'same')[::20]
          kw,kc=routes(tb[10:-10],dl,fsr)
          print('%4.1f  %.3f  %.2f  %6.2f  %7.2f  %7.2f' % (L,fsr,R,fin(R),kw,kc))
