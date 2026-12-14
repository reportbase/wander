"""CBU run 3, diagnostic after the verdict (changes nothing): m2(BL) as SymPy left it, against pi - 3; Jeffreys E1 with L g at 120 working digits."""
import sympy as sp, mpmath as mp
M=sp.meijerg
e=(-6*M(((-1,-1,-sp.Rational(1,2)),()),((-sp.Rational(1,2),0,0),()),1)+M(((-1,0,sp.Rational(1,2)),()),((0,sp.Rational(1,2),1),()),1)+M(((-2,-sp.Rational(3,2),-1),()),((-sp.Rational(3,2),-1,0),()),1))/sp.pi
print("m2(BL) - (pi - 3) at 50 digits:", sp.N(e-(sp.pi-3),50))
mp.mp.dps=50; pi=mp.pi
JE=lambda t: 1/(2*pi*mp.sqrt(abs(mp.sin(t)*mp.cos(t)))*(abs(mp.cos(t))+abs(mp.sin(t))))
def L1(g):
    def h(phi):
        with mp.workdps(120):
            tot=0
            for k in range(2):
                th=(phi+k*mp.pi)/2; th=th-mp.pi*mp.floor((th+mp.pi/2)/mp.pi); tot+=g(th)
            return +tot/2
    return h
def moment(h,n):
    N=4*n; W=(pi/2)/N; v=0
    for k in range(N):
        a=k*W; b=a+W; r=mp.sqrt(W/2)
        v+=mp.quad(lambda t:2*t*mp.cos(2*n*(a+t*t))*h(a+t*t),[0,r])+mp.quad(lambda t:2*t*mp.cos(2*n*(b-t*t))*h(b-t*t),[0,r])
    return 2*v
for n in (2,4,6):
    print("Jeffreys n =",n,"with L g at 120 working digits: off", mp.nstr(abs(moment(L1(JE),n)-moment(JE,2*n)),3))
