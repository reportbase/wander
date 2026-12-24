"""BAF: the stays read off one published picture, Fig. 1.3 of Bouchet, Nardini and Tangarife (arXiv:1602.02879), a computed
flow with noise put in, two jets by turns with three. Times read by eye to about 5 units; the first and last stays are cut
off by the record and left out. Once with the brief visits (10 to 30 units) passed over, once with them counted."""
import numpy as np
sets = {'brief visits passed over': ([155, 190, 145, 72, 290, 345], [115, 160, 30, 103, 120]),
        'brief visits counted': ([155, 160, 20, 8, 145, 72, 290, 8, 345], [115, 10, 100, 52, 30, 103, 15, 100, 10])}
for k, (two, three) in sets.items():
    print(k)
    for name, x in (('two jets', two), ('three jets', three)): print(f'  {name}: {len(x)} stays, mean {np.mean(x):.0f}, spread over mean {np.std(x, ddof=1)/np.mean(x):.2f}')
