import sys,glob,random,math
R={}
for f in glob.glob(sys.argv[1]+'/*.txt'):
    for l in open(f):
        p=l.split(); a=p[1].split(','); R.setdefault((a[0],float(a[1]),int(a[2])),{})[int(p[0])]=[tuple(map(float,q.split('/'))) for q in p[2:]]
def half(rows):
    pr=1
    for k in range(1,len(rows[0])):
        a=sum(r[k][1] for r in rows); x=sum(r[k][0] for r in rows)/a
        if x<.5: return .1*(k-1+(pr-.5)/(pr-x))
        pr=x
    return 20.
random.seed(1); T={}
for key,d in R.items():
    ts=sorted(d); bs=[half([d[random.choice(ts)] for _ in ts]) for _ in range(60)]; m=sum(bs)/60; T[key]=(half([d[t] for t in ts]),math.sqrt(sum((b-m)**2 for b in bs)/60))
f=lambda k:'%5.2f+-%.2f'%T[k] if k in T else '-'
print('tables',len(R[('c',20.,0)]),'exact cut: w20',f(('c',20.,0)),'w40',f(('c',40.,0)))
print('log2K  cut20  toolbar20  cut40  toolbar40  ruler')
for k in range(8,27,2): print(k,f(('c',20.,k)),f(('t',20.,k)),f(('c',40.,k)),f(('t',40.,k)),f(('r',198.,k)))
for k in (12,16): print('thumb at 2^%d'%k,' '.join('%g:%s'%(P,f(('p',P,k))) for P in (.5,1,2,4,8,16,32,64)))
