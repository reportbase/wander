"""BTL run 1, after the verdicts: recovery times from the mean drift alone (the approach the plan left out). Not a prediction."""
import math, numpy as np
from scipy import integrate
d=4*0.04/math.pi; tau=math.pi/(2*d); eta=2/tau; sig=0.2
gd=lambda e: 2*math.atan(math.tanh(e/2))
f=lambda y: 1/(math.pi*math.cosh(y))
def Etanh(e): return integrate.quad(lambda y: math.tanh(y-e)*f(y), -40, 40, limit=200)[0]
for D in (1,5,10):
    Dl=D*math.log(10)
    t1=integrate.quad(lambda e: 1/(d*(2/math.pi)*gd(e)), sig, Dl)[0]
    tr=integrate.quad(lambda e: 1/(-eta*Etanh(e)), sig, Dl, limit=200)[0]
    tl=tau*math.log(Dl/sig)
    print(f"{D:2d} decades: 1-bit {t1:.1f}, rational score {tr:.1f}, log filter {tl:.1f} cycles")
