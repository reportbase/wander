# What of the world can tell two reads whether they face the same way?
# Two reads of different draws, from paints known only to follow one law (the law itself not known).
import math, random
random.seed(3)
K=8
E=[math.tan(j*math.pi/(2*K)) for j in range(1,K)]
def slot(s):
    j=0
    for e in E:
        if s>e: j+=1
    return j
def probs(cdf):  # slot weights of a law given by its distribution function on shares
    edges=[0.0]+E+[math.inf]
    return [cdf(edges[j+1])-cdf(edges[j]) for j in range(K)]
Phi=lambda x: 0.5*(1+math.erf(x/math.sqrt(2)))
def lognormal_cdf(mu,sig): return lambda s: 1.0 if s==math.inf else (0.0 if s<=0 else Phi((math.log(s)-mu)/sig))
cauchy_cdf=lambda s: 1.0 if s==math.inf else 2/math.pi*math.atan(s)   # the stage's own weight, the half-Cauchy
print('1. A law the same in a mirror (law of s = law of 1/s) gives slot weights that read the same reversed:')
for name,c in [('the stage (half-Cauchy)',cauchy_cdf),('lognormal, centred on the nexus',lognormal_cdf(0,1.3)),
               ('half-Cauchy and its mirror mixed, unevenly scaled',lambda s: 1.0 if s==math.inf else 0.5*(2/math.pi*math.atan(s/3))+0.5*(2/math.pi*math.atan(3*s)))]:
    p=probs(c); print(f'   {name:52s} largest |p_j - p_(K-1-j)| = {max(abs(p[j]-p[K-1-j]) for j in range(K)):.1e}')
print('   so two reads of such paint, however long the record, cannot tell same from opposite')
print()
def kl(p,q): return sum(a*math.log(a/b) for a,b in zip(p,q) if a>0)
print('2. A law not the same in a mirror tells it; how far it stands from its mirror, D = KL(p || p reversed), in nats:')
mus=[0.05,0.2,0.5,1.0]
D={}
for mu in mus:
    p=probs(lognormal_cdf(mu,1.0)); D[mu]=kl(p,p[::-1]); print(f'   lognormal, median e^{mu:<4} : D = {D[mu]:.5f}   D/mu^2 = {D[mu]/mu**2:.3f}')
print('   near the nexus D grows as the square of how far the paint\'s median stands from it')
print()
print('3. Two reads, each n draws of its own from the same law, the law unknown to both. Guess "same" when the second')
print('   read\'s counts lie nearer the first\'s than their reverse does; the share of wrong guesses, 2,000 trials each:')
def counts(mu,n,flip):
    c=[0]*K
    for _ in range(n):
        s=math.exp(random.gauss(mu,1.0))
        c[slot(1/s if flip else s)]+=1
    return c
def dist(a,b): return sum((x-y)**2/(x+y) for x,y in zip(a,b) if x+y>0)
ns=[10,100,1000]
print('   median    ' + ''.join(f'n = {n:<8d}' for n in ns) + '  n·D at n = 100')
for mu in [0.0]+mus:
    row=[]
    for n in ns:
        T=2000 if n<1000 else 400
        wrong=0
        for t in range(T):
            flip=random.random()<0.5
            a=counts(mu,n,False); b=counts(mu,n,flip)
            guess_flip = dist(a,b[::-1]) < dist(a,b)
            wrong+= guess_flip!=flip
        row.append(wrong/T)
    nd='   –' if mu==0 else f'{100*D[mu]:7.2f}'
    print(f'   e^{mu:<5}  '+''.join(f'{w:<12.3f}' for w in row)+nd)
print('   centred on the nexus the guess stays a coin toss at every n; elsewhere it falls once n·D is past about one')
