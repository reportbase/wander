"""ROF scored (runs/rof/answers.md): P5's pairs, and how even the one published record of spans is (P4, not told)."""
import numpy as np
rings = {'J': (14.9, 3), 'B': (8.6, 5), 'I, 0.56': (3.57, 2), 'I, 0.47': (2.77, 2), 'A and C': (2.2, 2)}   # shape, counts steady at one setting
# J: 22 vortices; at R = 700 four waves (falling, down to 679), five (falling, down to 482), six (rising, up to 759)
names = list(rings); tally = {'as said': [], 'tie': [], 'other way': []}
for i, p in enumerate(names):
    for q in names[i+1:]:
        d = rings[p][1]-rings[q][1]; tally['as said' if d > 0 else 'tie' if d == 0 else 'other way'].append(p+' > '+q)
print('P5, the ring with the larger (b+a)/(b-a) named first')
for k, v in tally.items(): print(f'  {k}: {len(v)}  ', '; '.join(v))
spans = np.array([1100, 1380, 1070.]); cv = spans.std(ddof=1)/spans.mean()          # F, whole spans only, rotations
x = np.random.default_rng(1).exponential(size=(400000, 3))
print(f'F: three whole spans, mean {spans.mean():.0f} rotations, spread over mean {cv:.2f}; by chance without memory as even as this {np.mean(x.std(1, ddof=1)/x.mean(1) <= cv):.3f}')
