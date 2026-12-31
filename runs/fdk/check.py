"""FDK: K from the fisheye dial, checked.

fisheye-dial.html lays square buttons of size b on a bar of length S as draw's toolbar does: K buttons share a half
turn, button k at P*tan(k*pi/K), P = b/tan(pi/K), touching at the focus. Its fisheye dial is G, the bar's length not
covered by a button, the focus at a button, and K is the least count whose G is at or under the dial.

Three forms of G, checked against each other:
  page    the page's own sum (gaps() in fisheye-dial.html, copied here line for line)
  cont    the same layout with the buttons taken as a density, (K/pi)/(1 + s^2) per unit slope, each of size b:
          G = S - (2bK/pi) * atan(S*tan(pi/K)/(2b))  (the buttons that fall on the bar, times b)
  series  the first terms of cont in 1/K: G = pi^2*S^3/(12*b^2*K^2) - pi^2*S/(3*K^2) + O(1/K^4); the first term alone
          is the note's K = (pi/b)*sqrt(S^3/(12G)) (plans/relation-space-note.md, section 3, "K from the toolbar")
Exact mathematics on a made-up layout; not evidence about the world (31 Dec 2026, Tom: "we can prove the math").
"""
import math

def page(S, b, K):
    P = b / math.tan(math.pi / K); h = S / 2; cover = 0.0
    for k in range(-((K - 1) // 2), K // 2 + 1):
        t = k * math.pi / K
        if abs(t) >= math.pi / 2 - 1e-12: continue
        x = P * math.tan(t); lo = max(-h, x - b / 2); hi = min(h, x + b / 2)
        if hi > lo: cover += hi - lo
    return max(0.0, S - cover)

def cont(S, b, K):
    return S - (2 * b * K / math.pi) * math.atan(S * math.tan(math.pi / K) / (2 * b))

def series1(S, b, K): return math.pi ** 2 * S ** 3 / (12 * b ** 2 * K ** 2)
def series2(S, b, K): return series1(S, b, K) - math.pi ** 2 * S / (3 * K ** 2)

def least_K(f, S, b, G):
    K = 3
    while f(S, b, K) > G and K < 20000: K += 1
    return K

out = []
def say(s=''): out.append(s); print(s)

S, b = 896, 44                                   # the page's bar across on its 1100-wide test window, 44-pixel buttons
say('FDK: K from the fisheye dial. Bar S = %d, button b = %d (n = S/b = %.2f).' % (S, b, S / b))
say()
say('1. G at given K, the three forms (pixels).')
say('%6s %12s %12s %12s %12s' % ('K', 'page', 'cont', 'series 1', 'series 2'))
for K in (40, 87, 171, 536, 2000):
    say('%6d %12.4f %12.4f %12.4f %12.4f' % (K, page(S, b, K), cont(S, b, K), series1(S, b, K), series2(S, b, K)))
say()
say('2. cont against the series: (cont - series 2) * K^4 should settle, the next term being O(1/K^4).')
for K in (100, 1000, 10000):                     # past about 1e4 the float subtraction loses the digits
    say('%7d %14.6f' % (K, (cont(S, b, K) - series2(S, b, K)) * K ** 4))
say()
say('3. page against cont: the page counts the bar ends by whole and part buttons; cont spreads them. The difference')
say('   should stay under what the two ends can hold: a button and an end gap, b*s_end^2 with s_end = pi*S/(2bK), each.')
worst = 0
for K in range(20, 2001):
    d = abs(page(S, b, K) - cont(S, b, K)); bound = 2 * b * (math.pi * S / (2 * b * K)) ** 2 + 2 * b
    worst = max(worst, d / bound)
say('   largest |page - cont| / (2 end gaps + 2 buttons) over K = 20 to 2000: %.3f' % worst)
say()
say('4. K for a dial G, each form (the page\'s K is "page").')
say('%8s %8s %8s %8s %10s' % ('G', 'page', 'cont', 'series1', 'formula'))
for G in (40, 10, 1):
    f = (math.pi / b) * math.sqrt(S ** 3 / (12 * G))
    say('%8g %8d %8d %8d %10.1f' % (G, least_K(page, S, b, G), least_K(cont, S, b, G), least_K(series1, S, b, G), f))
say()
say('5. In buttons alone (n = S/b, g = G/b), K depends on n and g only: the same n and g at other sizes.')
for scale in (0.5, 1, 2, 10):
    Ss, bs = S * scale, b * scale
    say('   scale %4g: K(page) at g = 40/44 is %d' % (scale, least_K(page, Ss, bs, 40 / 44 * bs)))
open(__file__.replace('check.py', 'out.txt'), 'w').write('\n'.join(out) + '\n')
