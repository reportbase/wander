"""RLE, after the fact: 80 contacts was too few to tell the two states apart, so 300. python3 -I runs/rle/longer.py"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check.py')).read().split('print("1. seven')[0]
exec(src)
N = 300; rows = []
for s in range(20):
    P, V, r = scene(s); mp.dps = 500; E = big(E_); HALF = mpf(1)/2
    A = run_place(*cast((P, V, r), big), N)[0]; E = float(E_); HALF = .5
    pf, vf, rf = (cast(x, float) for x in (P, V, r))
    rows.append((same(run_rel(*relations(pf, vf, rf), N)[0], A), same(run_place(pf, vf, rf, N)[0], A)))
a, b = zip(*rows)
print("contacts in the right order, of", N)
print("  relations             middle", st.median(a), " least", min(a), " most", max(a))
print("  places, rail's centre middle", st.median(b), " least", min(b), " most", max(b))
print("  relations longer on", sum(x > y for x, y in rows), "scenes, places on", sum(x < y for x, y in rows), ", level", sum(x == y for x, y in rows))
