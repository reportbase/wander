# MST run 2. Predictions in plans/mst-plan.md ("Run 2"), committed before this ran.
# python3 runs/mst/mst2.py
import math, sys, types
sys.path.insert(0, 'runs/mst')
import mst
import mpmath as mpm

out = {}
for name, sysf in (('A', mst.systemA), ('B', mst.systemB)):
    m, X, V, P = sysf()
    for per in (300, 600):
        h = P/per; n = 1000*per; every = per//20
        for meth in ('KDK', 'Stormer', 'AB2', 'AB3', 'AB4'):
            if meth == 'KDK': tr, _ = mst.run_kdk(m, X, V, h, n, every)
            elif meth == 'Stormer': tr, _ = mst.run_stormer(m, X, V, h, n, every)
            else: tr, _ = mst.run_ab(m, X, V, h, n, every, int(meth[2]))
            s = mst.summary(tr); s['Emax'] = max(r[3] for r in tr.rows)
            out[(name, per, meth)] = s
            print(f"{name} P/{per} {meth:8s} dP {s['P']:.2e}  dL early {s['Le']:.2e} late {s['Ll']:.2e}"
                  f"  dE early {s['Ee']:.2e} late {s['El']:.2e} max {s['Emax']:.2e}", flush=True)

# N1': 40-digit arithmetic, system A, P/200, 20 P
mpm.mp.dps = 40
shim = types.SimpleNamespace(sqrt=mpm.sqrt, dist=lambda a, b: mpm.sqrt(sum((x-y)**2 for x, y in zip(a, b))),
                             pi=mpm.pi, radians=mpm.radians)
mst.math = shim
m = [mpm.mpf(1), mpm.mpf('0.3')]; M = m[0]+m[1]; a = mpm.mpf(1); e = mpm.mpf('0.5')
r = a*(1-e); v = mpm.sqrt(M*(1+e)/(a*(1-e)))
X = [[-m[1]/M*r, mpm.mpf(0), mpm.mpf(0)], [m[0]/M*r, mpm.mpf(0), mpm.mpf(0)]]
V = [[mpm.mpf('0.2'), -m[1]/M*v + mpm.mpf('0.1'), mpm.mpf(0)], [mpm.mpf('0.2'), m[0]/M*v + mpm.mpf('0.1'), mpm.mpf(0)]]
P = 2*mpm.pi*mpm.sqrt(a**3/M); h = P/200
hi = {}
for meth in ('KDK', 'Stormer'):
    tr, _ = (mst.run_kdk if meth == 'KDK' else mst.run_stormer)(m, X, V, h, 20*200, 10)
    hi[meth] = (max(rw[1] for rw in tr.rows), max(rw[2] for rw in tr.rows))
    print(f"40 digits {meth:8s} dP {mpm.nstr(hi[meth][0], 3)}  dL {mpm.nstr(hi[meth][1], 3)}")

print("\nVerdicts")
v = lambda ok: "not killed" if ok else "KILLED"
abm = ('AB2', 'AB3', 'AB4'); cases = [(s_, p) for s_ in 'AB' for p in (300, 600)]
broken = [(s_, p, q) for s_, p in cases for q in abm if out[(s_, p, q)]['Emax'] > 0.5]
print("broken:", broken or "none")
ok_broken = len(broken) <= 2
print("N1'", v(hi['KDK'][0] <= 1e-35 and hi['KDK'][1] <= 1e-35 and hi['Stormer'][0] <= 1e-30 and hi['Stormer'][1] <= 1e-30))
print("N3'", v(all(out[(s_, p, q)]['P'] <= 1e-12 for s_, p in cases for q in abm)))
un = [(s_, p, q) for s_, p in cases for q in abm if (s_, p, q) not in broken]
print("N4'", v(ok_broken and all(out[c]['Ll'] >= 3*out[c]['Le'] and out[c]['Ll'] >= 1e4*out[(c[0], c[1], 'KDK')]['Ll'] for c in un)))
print("N5'", v(ok_broken and all(out[c]['El'] >= 3*out[c]['Ee'] for c in un)
               and all(out[(s_, p, 'KDK')]['El'] <= 1.1*out[(s_, p, 'KDK')]['Ee'] for s_, p in cases)))
print("N6'", v(all(3.5 <= out[(s_, 300, 'KDK')]['El']/out[(s_, 600, 'KDK')]['El'] <= 4.5 for s_ in 'AB')))
