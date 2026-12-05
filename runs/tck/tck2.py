"""TCK T2-T4: bounds on the take-write tick and on late takes from measured orbits.
Inputs are published numbers (sources in plans/tck-plan.md); C(e) is run 1's leapfrog coefficient."""
import math, sys
sys.path.insert(0, 'runs/tck')
from tck1 import precession

MAS = math.pi / (180 * 3600 * 1000)          # rad per mas
YR, CY, DAY = 365.25, 36525.0, 86400.0        # days, days, s
def C(e, n=800, orbits=300): return precession(e, n, orbits) / (2 * math.pi / n) ** 2

def tick_bound(name, P_days, e, sigma_rad_per_day):
    Ce = C(e)
    per_orbit = sigma_rad_per_day * P_days
    hP = math.sqrt(per_orbit / abs(Ce)) / (2 * math.pi)
    print(f"{name}: P = {P_days:.6g} d, e = {e}, C(e) = {Ce:+.4f}; sigma per orbit {per_orbit:.3e} rad -> "
          f"h/P <= {hP:.3e}, h <= {hP*P_days*DAY:.3g} s")
    return hP, hP * P_days * DAY

print("T2, the tick (1-sigma measured anomalous periapsis rates):")
m10 = tick_bound("Mercury, INPOP10a (0.4 +- 0.6 mas/cy)", 87.9691, 0.205630, 0.6 * MAS / CY)
m15 = tick_bound("Mercury, INPOP15a (0.0 +- 2.1 mas/cy)", 87.9691, 0.205630, 2.1 * MAS / CY)
wdot = 16.899323                              # deg/yr, Kramer et al. 2021
dp = tick_bound("Double pulsar, k_obs/k_GR = 1.000015(26)", 0.10225156248, 0.0877775,
                2.6e-5 * wdot * math.pi / 180 / YR)
ok = m10[0] < 1e-4 and m10[1] > 1 and dp[1] < 1
print(f"T2: Mercury h/P < 1e-4 and h > 1 s, double pulsar h < 1 s -> {'not killed' if ok else 'KILLED'}")

print("\nT3, T4: late takes, the Sun and an inner planet (c, v orbital speed; Delta a/a = 2 Delta L/L):")
c = 299792.458
planets = [("Mercury", 1.660e-7, 47.36, 87.969), ("Venus", 2.448e-6, 35.02, 224.70),
           ("Earth+Moon", 3.040e-6, 29.78, 365.256), ("Mars", 3.227e-7, 24.08, 686.98)]
bound = 20e-3 / 1.496e8 / 100                 # 20 m per century over 1 au, per year: the measured envelope
print(f"measured envelope |da/dt|/a <= {bound:.2e} per year (dAU/dt ~ 15-20 m/cy, the largest reported)")
worst3 = math.inf; worst4 = 0
for nm, mu, v, P in planets:
    naive = 2 * 4 * math.pi * mu * (v / c) / (P / YR)
    aimed = 2 * (math.pi / 3) * (v / c) ** 3 * 4 * mu / (P / YR)
    worst3 = min(worst3, naive / bound); worst4 = max(worst4, aimed / bound)
    if nm == "Earth+Moon": earth3 = naive / bound
    print(f"  {nm:<11} naive {naive:.2e}/yr ({naive*1.496e8*{'Mercury':0.387,'Venus':0.723,'Earth+Moon':1,'Mars':1.524}[nm]:.3g} km/yr)"
          f"  aimed {aimed:.2e}/yr   naive/bound {naive/bound:.1e}  aimed/bound {aimed/bound:.1e}")
print(f"T3 (the plan's letter, Earth): naive/bound {earth3:.1e} (need >= 1e3) -> {'not killed' if earth3 >= 1e3 else 'KILLED'};"
      f" least over the four planets {worst3:.1e} (Mars), every one above 1")
print(f"T4: largest aimed/bound {worst4:.1e} (need < 1) -> {'not killed' if worst4 < 1 else 'KILLED'}")
