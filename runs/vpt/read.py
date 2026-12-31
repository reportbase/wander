# The time until half of what is seen is told, by width and K, pooled over tables; its error by leaving out tables at random.
import sys,glob,random,math
R={}
for f in glob.glob(sys.argv[1]+'/*.txt'):
    for l in open(f):
        p=l.split(); R.setdefault((int(p[1]),int(p[2])),{})[int(p[0])]=[tuple(map(float,q.split('/'))) for q in p[3:]]
def half(rows):
    pr=1
    for k in range(1,len(rows[0])):
        a=sum(r[k][1] for r in rows)
        if a==0: return float('nan')
        x=sum(r[k][0] for r in rows)/a
        if x<.5: return .05*(k-1+(pr-.5)/(pr-x))
        pr=x
    return float('nan')
random.seed(1); T={}
for key,d in sorted(R.items()):
    ts=sorted(d); v=half([d[t] for t in ts]); bs=[half([d[random.choice(ts)] for _ in ts]) for _ in range(60)]; m=sum(bs)/60
    T[key]=(v,math.sqrt(sum((b-m)**2 for b in bs)/60))
W=(10,20,40,80)
print('tables',len(R[(80,0)]))
print('exact look:',{w:'%.3f +- %.3f'%T[(w,0)] for w in W}); print('V1 ratios',['%.3f'%(T[(2*w,0)][0]/T[(w,0)][0]) for w in W[:3]])
for w in W:
    ks=[e for e in range(1,27) if (w,e) in T]; ex=T[(w,0)][0]
    print('w',w,' '.join('2^%d:%.2f'%(e+2,T[(w,e)][0]) for e in ks))
    e9=[e for e in ks if T[(w,e)][0]>=.9*ex][0]; lo=T[(w,e9-1)][0] if e9>1 and (w,e9-1) in T else 0
    print('   0.9 of exact at log2 K = %.2f ; within 5%% from log2 K = %d'%(e9+2-1+(.9*ex-lo)/(T[(w,e9)][0]-lo), 2+min(e for e in ks if all(abs(T[(w,f)][0]/ex-1)<=.05 for f in ks if f>=e))))
    st=[T[(w,e)][0]-T[(w,e-1)][0] for e in ks[1:] if T[(w,e)][0]<.7*ex]
    if st: m=sum(st)/len(st); print('   steps a doubling below 0.7: mean %.3f, farthest from it %.0f%%'%(m,100*max(abs(x/m-1) for x in st)),['%.3f'%x for x in st])
