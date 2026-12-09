"""RUT run 2 (plans/rut-plan.md): Earth flybys against s*b = GM/v^2. Usage: python3 flyby.py flybys.csv > flyby.txt
b from the conservation laws alone; s = tan(delta/2) turned once from the writer's degrees (R1604)."""
import sys, numpy as np
GM, RE = 398600.4418, 6371.0
kills = []
rows = [l.strip().split(',') for l in open(sys.argv[1]) if l[0] not in '#c']
for name, v, h, dl in rows:
    v, h, dl = float(v), float(h), float(dl)
    for R, tag in ((RE, 'mean 6371.0'), (6378.137, 'equatorial')):
        rp = R + h; b = rp*np.sqrt(1 + 2*GM/(rp*v*v)); corner = GM/(v*v)
        s_law = corner/b; s_pub = np.tan(np.radians(dl)/2); dev = s_law/s_pub - 1
        line = f"{name:9s} R {tag:11s}: b {b:9.1f} km, GM/v^2 {corner:8.1f} km, s_law {s_law:.5f}, tan(delta/2) {s_pub:.5f}, off {100*dev:+.3f}%"
        if tag.startswith('mean'):
            f1 = abs(dev) <= 0.005; f2 = (dl > 90) == (b < corner)
            print(line + f"  F1 {'ok' if f1 else 'KILL'}, F2 {'ok' if f2 else 'KILL'} ({'past' if dl > 90 else 'before'} the corner)")
            if not f1: kills.append('F1 ' + name)
            if not f2: kills.append('F2 ' + name)
        else:
            print(line + "  (reported)")
print(f"\nkilled: {kills or 'none'}")
