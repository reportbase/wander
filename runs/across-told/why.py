"""Written after check.py ran (plans/across-told.md, results): why one record by itself catches a wrong rule. For each
thing, the first act at which the second record's own cell, read with the wrong rule, holds no point; and which places
were kept. Same seed and things as check.py."""
import importlib.util, sys, io, contextlib
import numpy as np
spec = importlib.util.spec_from_file_location('c', __file__.replace('why.py', 'check.py')); c = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(c)
idx = np.array([r2 for (_, (r2, _)) in c.recs]); print('places kept, all acts: ', {int(k): int(v) for k, v in zip(*np.unique(idx, return_counts=True))})
for name, rule in c.RULES.items():
    if name == 'a quarter roll every act': continue
    first = []
    for (_, (r2, g2)) in c.recs:
        gs = [rule(t) for t in range(c.T)]; f = None
        for n in range(1, c.T + 1):
            if not c.meet1(c.cell(r2[:n], c.V[1], gs[:n]), c.V[1]): f = n; break
        first.append(f)
    ok = [f for f in first if f]; h = np.bincount(ok, minlength=c.T + 1)[1:]
    print(f'{name:34s} first act with no point, acts 1-{c.T}: {list(h)}; never: {first.count(None)}')
