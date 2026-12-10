"""FRS run 1: the facings' residue in a pull, against published limits (plans/frs-plan.md).
No data files: each number below is a published value, its source and wording recorded in the plan's run notes."""
import math, os
out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
c = 2.99792458e8; mu = 1.66053907e-27; me_eV = 510998.95; mn_eV = 938.272e6
phi_sun = 1.32712440018e20/(c**2*1.495978707e11); phi_earth = 3.986004418e14/(c**2*6.371e6)
say(f'potentials: Sun at 1 AU {phi_sun:.4e}, Earth at its surface {phi_earth:.4e}')

# ---- R1: Model A, U(n) = -m c^2 Phi (1 + n.e): orientation part +/- m c^2 Phi; Heckel's beta is that coefficient, eta~ = 2 beta / V_N
pred_e_sun = me_eV*phi_sun; pred_n_earth = mn_eV*phi_earth
say(f'R1 Model A: electron toward the Sun beta = {pred_e_sun:.3e} eV (Heckel et al. 2008 state V_N = -5.04e-3 eV); eta~ = 2')
say(f'R1 Model A: nucleon toward the Earth {pred_n_earth:.3e} eV')
b_sun, s_sun = -0.62e-22, 1.30e-22                         # Heckel et al. 2008, Sec. VII.C, 1 sigma
lim_sun = abs(b_sun) + 2*s_sun                              # 2 sigma bound on |beta_sun|
lim_hg = 2.2e-21                                            # Venema et al. 1992, abstract
eta_gal, s_gal = 0.2e-21, 1.1e-21                           # Heckel et al. 2008, Eq. (53)
lim_gal = abs(eta_gal) + 2*s_gal
o1 = math.log10(pred_e_sun/lim_sun); o2 = math.log10(pred_n_earth/lim_hg); o3 = math.log10(2/lim_gal)
say(f'R1 electron, Sun: measured |beta_sun| < {lim_sun:.2e} eV (2 sigma); Model A {pred_e_sun:.2e} eV: excluded by {o1:.1f} orders')
say(f'R1 nuclear spin, Earth (199Hg, its spin one neutron\'s): limit {lim_hg:.1e} eV; Model A {pred_n_earth:.2f} eV: excluded by {o2:.1f} orders')
say(f'R1 electron, galactic centre: |eta~| < {lim_gal:.1e} (2 sigma); Model A eta~ = 2: excluded by {o3:.1f} orders')
R1 = min(o1, o2) > 10
say('R1 holds (both > 10 orders):', R1)

# ---- R2: Model B, fractional pull residue eps/sqrt(N) along a body-fixed direction, random per body
def N_of(grams): return grams*1e-3/mu
# MICROSCOPE SUEP: cylinders, radii and lengths (mm) as published; nominal densities (g/cm^3): PtRh10 by mass, TA6V
def shell(ri, ro, L, rho): return math.pi*((ro/10)**2 - (ri/10)**2)*(L/10)*rho
rho_ptrh = 1/(0.9/21.45 + 0.1/12.41); rho_ta6v = 4.43
m_pt = shell(30.801, 39.390, 43.330, rho_ptrh); m_ti = shell(60.802, 69.401, 79.831, rho_ta6v)
eta_m, s_m = -1.5e-15, math.hypot(2.3e-15, 1.5e-15)        # Touboul et al. 2022: (-1.5 +/- 2.3 stat +/- 1.5 syst) e-15
lim_m = abs(eta_m) + 2*s_m; lim_m1 = abs(eta_m) + s_m
f_m = math.sqrt(1/N_of(m_pt) + 1/N_of(m_ti))
say(f'R2 MICROSCOPE masses from the published dimensions: PtRh {m_pt:.0f} g, TA6V {m_ti:.0f} g (the plan assumed 0.3-0.4 kg)')
say(f'R2 MICROSCOPE: |eta| < {lim_m:.2e} (2 sigma), {lim_m1:.2e} (1 sigma); sqrt(1/N1 + 1/N2) = {f_m:.3e}; eps < {lim_m/f_m:.3f} (2 sigma), {lim_m1/f_m:.3f} (1 sigma)')
eta_w, s_w = 0.3e-13, 1.8e-13                               # Schlamminger et al. 2008
lim_w = abs(eta_w) + 2*s_w
mb = 4*4.84                                                 # four Be and four Ti bodies of 4.84 g each
f_w = math.sqrt(2/N_of(mb))
say(f'R2 Eot-Wash: |eta| < {lim_w:.2e} (2 sigma); four 4.84 g bodies a material, sqrt(2/N) = {f_w:.3e}; eps < {lim_w/f_w:.2f}')
R2 = lim_m/f_m < 0.1 and lim_w/f_w < 0.1
say('R2 holds (eps < 0.1 from each, 2 sigma):', R2)
say('KF killed:', not (R1 and R2), '| R1', 'holds' if R1 else 'killed', '| R2', 'holds' if R2 else 'killed')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frs.txt'), 'w').write('\n'.join(out) + '\n')
