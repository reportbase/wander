"""What each reason for a thing put in rests on, as Reads and Writes says it (sections 2 and 5), and what is at the bottom.
The leanings were read off the passages by hand; this only finds the circles, an order, and what falls with each.
plans/what-is-left.md"""
from fractions import Fraction as F

HELD = {
 'how much':   'how a, b and c stand is how much there is of each to the others, nothing added (R1916)',
 'any home':   'any way they can stand can be home, by a move that keeps how much (R1916, R1918)',
 'b:c held':   'to hold b : c and let a run is a read (R1907)',
 'can stand':  'a way to stand is what reads could tell of it, no less and no more (R1921)',
 'no fourth':  'a, b and c are all the members (R1911)',
 'a thing':    'something stands at a place on the read (first page)',
 'kept':       'at each read something is kept (R1929)',
 'next':       'the next read is a read of what was kept (R1900, R1929)',
 'length':     'the 1 is a length (R1766)'}

# As the passages stand. What follows from a thing with a reason is in, where a reason uses it.
WORDED = {
 'reads close':     ['how much', 'any home'],                                                    # R1915
 'one number':      ['how much', 'any home', 'can stand', 'every K'],                            # R1915
 'every K':         ['any home', 'reads close', 'one number', 'one read', 'cross', 'no gap', 'a third'],  # R1904
 'no gap':          ['can stand', 'every K'],                                                    # R1921, its filling in
 'one read':        ['how much', 'any home', 'b:c held'],                                        # R1907
 'cross':           ['one number', 'one read', 'any home', 'reads close', 'no fourth'],          # R1911
 'a third':         ['how much', 'every K'],                                                     # R1906
 'names':           ['cross', 'a third', 'no gap'],                                              # R1829
 'the Cauchy':      ['every K', 'names'],                                                        # R1924
 'a place kept':    ['kept'],                                                                    # R1867
 'a next place':    ['a place kept'],                                                            # R1926
 'K finite':        ['reads close', 'no gap', 'a next place'],                                   # R1926
 'K 2 or more':     ['kept'],                                                                    # R1926
 'middle':          ['a thing', 'a place kept'],                                                 # R1929
 'home moves':      ['middle', 'K finite'],                                                      # R1929
 'home stays':      ['kept'],                                                                    # R1929
 'width':           ['next', 'home moves', 'K 2 or more']}                                       # R1900

# Three leanings changed, and the K places of three members given a line of their own: the filling in shows only that two held things agree (a ring that has both shows it too);
# one number, and places at every K, come for a pair from the row, the moves and no gap; and R1906 takes them from there.
ORDERED = dict(WORDED)
ORDERED['no gap'] = ['can stand']
ORDERED['one number'] = ['reads close', 'how much', 'any home', 'no gap']
ORDERED['every K'] = ['one number', 'reads close', 'any home']
ORDERED['a third'] = ['how much', 'every K']
ORDERED['K for three'] = ['every K', 'one read', 'any home', 'how much', 'no fourth']   # the half turns of R1916
ORDERED['the Cauchy'] = ['every K', 'K for three', 'names']

def reach(g, s):
    seen, todo = set(), list(g.get(s, []))
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x); todo += g.get(x, [])
    return seen

def knots(g):
    r = {k: reach(g, k) for k in g}
    out, done = [], set()
    for k in g:
        if k in r[k] and k not in done:
            c = [m for m in g if m in r[k] and k in r[m]]
            done |= set(c); out.append(c)
    return out

print('A. As the passages stand')
for c in knots(WORDED): print('   a circle of', len(c), ':', ', '.join(c))
print('   those in it lean on each other:')
for c in knots(WORDED):
    for m in c: print('     ', m, '<-', ', '.join(x for x in WORDED[m] if x in c))
print('   outside it:', ', '.join(k for k in WORDED if k not in sum(knots(WORDED), [])))

print('B. With three leanings changed')
print('   circles:', len(knots(ORDERED)))
done, order = set(HELD), []
while len(order) < len(ORDERED):
    now = [k for k in ORDERED if k not in done and all(x in done for x in ORDERED[k])]
    order.append(now) if now else exit('stuck'); done |= set(now)
    if len(done) == len(HELD) + len(ORDERED): break
for i, l in enumerate(order, 1): print('   step', i, ':', ', '.join(l))

print('C. What is at the bottom, and what loses its reason if it goes')
for h, t in HELD.items():
    f = [k for k in ORDERED if h in reach(ORDERED, k)]
    print('  ', h, ':', t); print('      ', len(f), 'of', len(ORDERED), ':', ', '.join(f) or 'nothing here; it gives amounts')

print('D. Of the reasons for the read, those that go back to the write')
for k in ('K finite', 'K 2 or more'):
    print('  ', k, '<-', ', '.join(sorted(x for x in reach(ORDERED, k) if x in ('a thing', 'kept', 'next'))))

# E. Why no gap gives one number. A ring with steps too small ever to add up: a place is (t, e), t right round 1,
# e any fraction, read as t first and e only to break a tie. Any place can be home, it closes, and it has K places
# at every K, so K places do not shut it out. No gap does.
print('E. A ring with steps too small to add up')
add = lambda p, q: ((p[0] + q[0]) % 1, p[1] + q[1])
def go(p, n):
    x = (F(0), F(0))
    for _ in range(n): x = add(x, p)
    return x
half = (F(1, 2), F(0))
print('   K steps reach what lies across, for K = 2 to 200:', all(go((F(1, 2 * K), F(0)), K) == half for K in range(2, 201)))
eps = (F(0), F(1))
print('   the small step done 1,000 times is still short of a millionth of the round:', go(eps, 1000) < (F(1, 10**6), F(0)))
# the row [n small steps, 1/n of the round]: each within the last; every place tried is shut out in the end
def out(p):
    for n in range(1, 10**4):
        if not ((F(0), F(n)) <= p <= (F(1, n), F(0))): return n
tried = [(F(i, 50), F(j)) for i in range(0, 26) for j in range(-40, 41)]
print('   the row from n small steps to 1/n of the round closes on none of', len(tried), 'places:', all(out(p) for p in tried))
