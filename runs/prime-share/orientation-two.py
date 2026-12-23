# Why the orientation has nothing to hold at 2. Exact, on rings of p places; one part in floats on the line.
import itertools, random, math
from math import isqrt
random.seed(17)
primes=[p for p in range(2,200) if all(p%q for q in range(2,isqrt(p)+1))]
print('1. The orientation is a sign, same or opposite, +1 or −1. At every odd prime the two are two; at 2 they are one:')
print('   primes below 200 where −1 = +1:', [p for p in primes if (-1)%p==1%p])
print()
print('2. The exchange (a, b) -> (b, a) turns the sense round (det −1); relating by (c, d) keeps it (det c² + d²).')
print('   Is the exchange a relating at p, a turn after all? Its matrix [[0, 1], [1, 0]] against [[c, −d], [d, c]]:')
EX=((0,1),(1,0))
def relm(c,d,p): return ((c%p,(-d)%p),(d%p,c%p))
hits={p:[(c,d) for c in range(p) for d in range(p) if relm(c,d,p)==tuple(tuple(x%p for x in r) for r in EX)] for p in primes}
print('   primes where it is:', {p:h for p,h in hits.items() if h}, '— at 2 the exchange is the horizon, (0, 1)')
print('   det of the exchange at p is −1, the same as +1 only at:', [p for p in primes if (-1)%p==1])
print()
print('3. So at 2 every mirror is a turn. Over the ring of 2 places all six invertible 2×2 tables have det 1, and')
print('   the turns of a ring with the reversals among them, the dihedral group, have a reversal equal to a turn only')
print('   for rings of 1 or 2 places:')
mats=[((a,b),(c,d)) for a,b,c,d in itertools.product(range(2),repeat=4) if (a*d-b*c)%2]
print(f'   invertible tables at 2: {len(mats)}, their dets: {sorted({(m[0][0]*m[1][1]-m[0][1]*m[1][0])%2 for m in mats})}')
same=[n for n in range(1,201) if any(all((-j)%n==(j+c)%n for j in range(n)) for c in range(n))]
print(f'   rings of n places, n = 1 … 200, where running backward is running on by some step: {same}')
print()
print('4. On shares at 2 (0, 1, ∞), the exchange s -> 1/s and the horizon s -> −1/s are one map:')
def inv(s,p,neg):
    if s=='∞': return 0
    if s==0: return '∞'
    v=pow(s,-1,p); return (-v)%p if neg else v
for p in (2,3,5,7):
    sh=list(range(p))+['∞']
    eq=all(inv(s,p,False)==inv(s,p,True) for s in sh)
    print(f'   p = {p}: exchange and horizon agree on every share: {eq}')
print()
print('5. This is the prime 2, not K = 2. A read with two slots has home marked, below the nexus or above, and the')
print('   reverse read puts a share in the other slot, so its orientation still shows (the line, floats):')
slot=lambda s: 0 if s<1 else 1
ss=[math.exp(random.gauss(0,1.5)) for _ in range(100000)]
diff=sum(slot(s)!=slot(1/s) for s in ss if s!=1)
print(f'   shares whose slot changes under the reverse read: {diff} of {len(ss)}')
