# TWB run 1, P5: the double pulsar's periastron advance from masses got without it.
# Values read after the plan (10 Dec 2026) from Kramer et al. 2021, Phys. Rev. X 11, 041050, arXiv:2112.06795v1,
# Table IV (PDF sha256 9d1b5b4dc304b1d6b1b11059a26d96ca97d1c0d43857523058f973c12bddc6a4, not committed),
# and the mass ratio R = mA/mB = 1.0714(11), which the 2021 paper takes from Kramer et al. 2006 (its ref. [29]).
from math import pi
Pb_d   = 0.1022515592973      # orbital period, days (TDB)
e      = 0.087777023          # eccentricity e_T
wdot_m, wdot_s = 16.899323, 0.000013   # measured periastron advance, deg/yr
r_us, r_s = 6.162, 0.021      # Shapiro range r = T_sun m_B, microseconds
R, R_s = 1.0714, 0.0011       # mass ratio mA/mB (Kramer 2006)
mA_t, mB_t = 1.338185, 1.248868        # Table IV masses (from the paper's GR solution, which uses wdot)
wdot_2PN = 4.39e-4            # the paper's 2PN part of wdot, deg/yr (Sec. V A)
T_sun = 4.925490947e-6        # GM_sun/c^3 in s, IAU 2015 nominal
yr = 365.25 * 86400

def wdot(M):
    """1PN: 3 (Pb/2pi)^(-5/3) (T_sun M)^(2/3) / (1 - e^2), rad/s -> deg/yr; the 2pi of the orbit a declared total"""
    Pb = Pb_d * 86400
    w = 3 * (Pb / (2 * pi)) ** (-5 / 3) * (T_sun * M) ** (2 / 3) / (1 - e * e)
    return w * yr * 180 / pi

mB = r_us * 1e-6 / T_sun
mA = R * mB
M = mA + mB
# uncertainty: M = mB (1 + R); relative errors of r and R, independent
dM = M * ((r_s / r_us) ** 2 + (R_s / (1 + R)) ** 2) ** 0.5
w = wdot(M)
dw = w * (2 / 3) * dM / M
lines = []
def say(*a):
    s = ' '.join(str(t) for t in a); print(s); lines.append(s)
say('P5  double pulsar J0737-3039A/B, masses from the Shapiro range r and the mass ratio R (no wdot used):')
say(f'    mB = r/T_sun = {mB:.4f}, mA = R mB = {mA:.4f}, M = {M:.4f} +- {dM:.4f} M_sun')
say(f'    predicted wdot (1PN) = {w:.4f} +- {dw:.4f} deg/yr; measured {wdot_m} ({wdot_s})')
say(f'    difference {w - wdot_m:+.4f} deg/yr = {(w - wdot_m) / dw:+.2f} sigma of the prediction')
Mt = mA_t + mB_t
wt = wdot(Mt)
say(f'    with the paper\'s masses (M = {Mt:.6f}): 1PN wdot = {wt:.6f} deg/yr; minus measured {wt - wdot_m:+.6f} '
    f'= {(wt - wdot_m) / wdot_m:+.2e} of wdot (the paper\'s 2PN part {wdot_2PN:.2e} deg/yr = {wdot_2PN / wdot_m:.1e})')
eta = mA * mB / M**2
say(f'    eta = {eta:.5f}')
open(__file__.replace('twb_pulsar.py', 'twb_pulsar.txt'), 'w').write('\n'.join(lines) + '\n')
# the variants of P3 and P4 (twb.py): their advance per orbit is the 1PN one times 1 - 8 eta/3 (no momentum paint)
# and 1 + eta/6 (summed at the moment, no arrival term)
for name, k in (('P3, no momentum paint', 1 - 8 * eta / 3), ('P4, summed at the moment', 1 + eta / 6)):
    wv = w * k
    say(f'    {name}: factor {k:.5f}, wdot = {wv:.4f} +- {dw * k:.4f} deg/yr, '
        f'{(wv - wdot_m) / (dw * k):+.1f} sigma of the prediction from the measured')
open(__file__.replace('twb_pulsar.py', 'twb_pulsar.txt'), 'w').write('\n'.join(lines) + '\n')
