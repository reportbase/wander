# CRV run 4, after the run: why E4's sign failed on some of the 200 random triangles. Exact, no quadrature. The pair
# W = -|W| e^{iE} keeps what the slope L = Im W / Re W drops: Re W > 0 exactly when the corners miss closing by more
# than a quarter turn (|E| > pi/2 in the angle's chart), and then L's sign flips. Written after the kill: a diagnosis.
src = open('runs/crv/crv4.py').read().split('# >>> evidence')[1].split('# <<< evidence')[0]
src = src.split('# E4: fans and patches')[0]
NS = {}; exec("import random\n" + src, NS)
for law in ('turn', 'boost'):
    slope_ok = pair_ok = beyond = match = 0
    for P in NS['RAND']:
        W = NS['tri'](law, P); L = W[1] / W[0]
        s_ok = (L > 0) if law == 'turn' else (L < 0)
        p_ok = (W[1] < 0) if law == 'turn' else (W[1] > 0)
        b = W[0] > 0
        slope_ok += s_ok; pair_ok += p_ok; beyond += b; match += (s_ok == (not b))
    print(f"{law}: slope sign right {slope_ok}/200; corners miss by more than a quarter turn (Re W > 0) {beyond}/200; "
          f"slope wrong exactly there {match}/200; the pair's Im W of the law's sign {pair_ok}/200")
