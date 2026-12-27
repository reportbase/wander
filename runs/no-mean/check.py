# There is no mean (section 2; C2.6), for a spinner in front of a wall, and spinner.html (plans/claim-demos.md, section 31). 27 December 2026.
# A spinner one thumb from a straight wall, every direction as likely as any other, marks the wall at s thumbs from straight in front, by the density 1/(1 + s^2). The wall may end, L thumbs out on each side.
import random
from math import atan, tan, log, pi, sqrt
from statistics import median
random.seed(31)
print('1. How far out, whichever side, on a wall that ends at L: where the average and the middle come to')
def average(L): return log(1 + L*L)/(2*atan(L))                         # the integral of s/(1 + s^2) over that of 1/(1 + s^2)
def middle(L): return tan(atan(L)/2)
def summed(L, n=20000):                                                 # the same average, summed over the directions, for a check on the formula
    a = atan(L); return sum(tan(a*(i + 0.5)/n) for i in range(n))/n
last = None
for k in (0, 1, 2, 4, 5, 8, 10, 15, 20):
    L = 2**k; m = average(L); print('   L = 2^%-2d  average %8.4f%s   middle %.6f' % (k, m, '  summed %8.4f' % summed(L) if k < 9 else ' '*18, middle(L)))
print('   one more doubling, far out, adds %.4f to the average; (2/pi) ln 2 = %.4f' % (average(2.0**60) - average(2.0**59), 2/pi*log(2)))
print('2. Left and right counted, no end: the average of n marks falls just as one mark does (the sum of two, by integration)')
def two(x, n=200000):                                                   # the density of the average of two marks at x: twice the integral of f(t) f(2x - t), t = tan u
    f = lambda s: 1/(pi*(1 + s*s)); return 2*sum(f(2*x - tan(pi*((i + 0.5)/n - 0.5))) for i in range(n))/n
print('  ', '  '.join('at %g: %.8f against %.8f' % (x, two(x), 1/(pi*(1 + x*x))) for x in (0, 0.5, 1, 3)))
def people(L, n, P):
    a = atan(L) if L else pi/2; A = []; M = []
    for _ in range(P):
        v = [tan(a*(2*random.random() - 1)) for _ in range(n)]; A.append(abs(sum(v)/n)); M.append(abs(median(v)))
    return median(A), median(M)
print('   drawn, 2,000 people each: half of them have the average, and the middle, within so many thumbs of straight in front')
for n in (1, 10, 100, 1000):
    A, M = people(0, n, 2000); print('   %4d marks: average %.3f   middle %.4f' % (n, A, M))
print('   the middle, for many marks: 0.6745 (pi/2)/sqrt(n) = %.4f at 1000' % (0.67449*pi/2/sqrt(1000)))
print('   how far out, no end: the middle of 2,000 people\'s averages, by doublings, goes up by (2/pi) ln 2 = %.4f each time' % (2/pi*log(2)))
C = [[] for _ in range(11)]
for _ in range(2000):
    t = 0.0; n = 0
    for k in range(11):
        while n < 2**k: t += abs(tan(pi*(random.random() - 0.5))); n += 1
        C[k].append(t/n)
D = [median(c) for c in C]; print('  ', ' '.join('%.2f' % d for d in D), '  from 8 marks to 1,024, %.3f a doubling' % ((D[10] - D[3])/7))
print('3. A wall that ends: the spread of the average is sqrt((L - atan L)/atan L), and of the middle atan L, each over sqrt(n)')
for L in (1, 2, 4, 32, 1024): print('   L = %-5d average %.4f   middle %.4f' % (L, sqrt((L - atan(L))/atan(L)), atan(L)))
lo, hi = 1.0, 10.0
for _ in range(60):
    c = (lo + hi)/2; lo, hi = (c, hi) if (c - atan(c))/atan(c) < atan(c)**2 else (lo, c)
print('   the two do alike on a wall that ends at L = %.4f thumbs; nearer, the average does better' % lo)
print('   with no end the middle has 1/(pi/2)^2 against the best there is, 2 (the Cauchy centre): efficiency %.4f = 8/pi^2 = %.4f' % (2/(pi/2)**2, 8/pi**2))
