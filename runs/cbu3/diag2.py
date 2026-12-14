"""CBU run 3, diagnostic after the verdict (changes nothing): Jeffreys E1, n = 2, with the arguments a + t^2 and b - t^2 formed at 130 digits."""
import mpmath as mp
mp.mp.dps=50
def JE(t):
    return 1/(2*mp.pi*mp.sqrt(abs(mp.sin(t)*mp.cos(t)))*(abs(mp.cos(t))+abs(mp.sin(t))))
def L1(phi):
    tot=0
    for k in range(2):
        th=(phi+k*mp.pi)/2; th=th-mp.pi*mp.floor((th+mp.pi/2)/mp.pi); tot+=JE(th)
    return tot/2
def moment(h,n):
    N=4*n; W=(mp.pi/2)/N; v=0
    for k in range(N):
        def f1(t, k=k):
            with mp.workdps(130):
                a=k*W; x=a+t*t; return +(2*t*mp.cos(2*n*x)*h(x))
        def f2(t, k=k):
            with mp.workdps(130):
                b=(k+1)*W; x=b-t*t; return +(2*t*mp.cos(2*n*x)*h(x))
        r=mp.sqrt(W/2); v+=mp.quad(f1,[0,r])+mp.quad(f2,[0,r])
    return 2*v
print("Jeffreys n = 2, argument a + t^2 and b - t^2 formed at 130 digits: off", mp.nstr(abs(moment(L1,2)-moment(JE,4)),3))
