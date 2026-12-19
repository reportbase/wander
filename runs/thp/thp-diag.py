"""THP run 1, P4's kill diagnosed (written after the run): the gap at t = 1e-4 and 1e-5, and the next term's size."""
import mpmath as mp
mp.mp.dps = 60
out = []
for k in range(1, 10):
    A = mp.mpf(k) / 10; g = (1 + A * A) / (1 - A * A); row = []
    for tt in (mp.mpf('1e-4'), mp.mpf('1e-5')):
        al = 1 - A * A * (1 + 1j * tt) ** 2 / (1 + tt * tt)
        Om = 2 * mp.atan(mp.im(al) / mp.re(al)); de = 2 * mp.atan(tt)
        row.append(abs(((Om / de) / (1 - g) - 1) / tt ** 2 + g * (1 + g) / 3))
    out.append(f"a = {k}/10, gamma = {mp.nstr(g, 6)}: gap {mp.nstr(row[0], 3)} at t = 1e-4, {mp.nstr(row[1], 3)} at 1e-5, "
               f"ratio {mp.nstr(row[0] / row[1], 6)}; gap/t^2 at 1e-4 = {mp.nstr(row[0] / mp.mpf('1e-8'), 6)}")
print('\n'.join(out)); open(__file__.replace('thp-diag.py', 'run1-diag.txt'), 'w').write('\n'.join(out) + '\n')
