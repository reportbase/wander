# A globe and its dots: globe-dots.html (plans/claim-demos.md, section 35), for section 10's "Two thumbs crossed" and "Three members" (C10.1, C10.3). 27 December 2026.
# Four ways to pick a direction. Two turns: right round by an even turn, and from pole to pole by an even turn. A turn and a height: the second by an even height along the axis. Three amounts alike, by a bell or each even between two ends, and only how they stand to each other kept.
# b lies along the axis, a and c across it. "Most" is by size, whichever side of home. The even spread is classical (Archimedes; Lambert); the crowding is SWP's.
import numpy as np
from math import pi, atan, cos, asin, sqrt
from scipy.integrate import quad, dblquad
two = lambda f: quad(f, 0, pi/2, epsabs=1e-12)[0]*(2/pi)**2
print('1. Of one eighth of the globe, worked out')
ba = two(lambda t: atan(cos(t))); near = quad(lambda t: atan(cos(t)), 0, pi/4, epsabs=1e-12)[0]*(2/pi)**2
print('   two turns: b less than a %.5f, a the most %.5f, c the most %.5f, b the most %.5f' % (ba, near, near, 1-2*near))
even = quad(lambda t: cos(t)/sqrt(1+cos(t)**2), 0, pi/2)[0]*2/pi; en = quad(lambda t: cos(t)/sqrt(1+cos(t)**2), 0, pi/4)[0]*2/pi
print('   a turn and a height: b less than a %.5f, each the most %.5f' % (even, en))
print('2. How thick the dots lie, the even spread being 1')
print('   two turns, 2/(pi cos of the latitude): at the middle %.4f, at 60 degrees %.4f, at 85 %.4f, at the pole without end; 1 at %.2f degrees' % (2/pi, 4/pi, 2/pi/cos(85*pi/180), np.degrees(np.arccos(2/pi))))
print('   three amounts each even, pi/(6 most cubed): square to a face %.4f, at a corner %.4f; over the whole globe %.4f' % (pi/6, pi*sqrt(3)/2, dblquad(lambda z, t: 1/max(abs(z), sqrt(1-z*z)*abs(cos(t)), sqrt(1-z*z)*abs(np.sin(t)))**3, 0, pi/2, 0, 1, epsabs=1e-4)[0]*pi/6*2/pi))
print('3. The globe cut in eight slices alike in height, and so in area: the share in each, from the middle to a pole; the even share 0.125')
z = np.linspace(0, 1, 5); t = (np.arange(4000)+.5)/4000*pi/2; box = []
for i in range(4): h = z[i]+(np.arange(400)+.5)/400*.25; s = np.sqrt(1-h*h)[:, None]; box.append(np.mean(pi/6/np.maximum(h[:, None], s*np.maximum(np.cos(t), np.sin(t))[None])**3)/8)
print('   two turns', ' '.join('%.4f' % ((asin(z[i+1])-asin(z[i]))/pi) for i in range(4)), '  three amounts each even', ' '.join('%.4f' % b for b in box))
print('4. Drawn, four million of each: b less than a in size, a, c and b the most, and the eight slices from pole to pole')
R = np.random.default_rng(3); n = 4_000_000; u, v = R.random(n), R.random(n); s = np.sqrt(1-(2*v-1)**2); f = pi*(v-.5)
for name, p in (('two turns', (np.cos(f)*np.cos(2*pi*u), np.cos(f)*np.sin(2*pi*u), np.sin(f))), ('a turn and a height', (s*np.cos(2*pi*u), s*np.sin(2*pi*u), 2*v-1)), ('three by a bell', R.standard_normal((3, n))), ('three each even', R.uniform(-1, 1, (3, n)))):
    a, c, b = p; r = np.sqrt(a*a+b*b+c*c); m = np.argmax(np.abs([a, c, b]), 0); print('   %-20s %.3f;  %.3f %.3f %.3f;  ' % (name, np.mean(abs(b) < abs(a)), *(np.mean(m == i) for i in range(3))) + ' '.join('%.3f' % x for x in np.histogram(b/r, 8, (-1, 1))[0]/n))
