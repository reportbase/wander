# DSV: the two routes to a velocity dispersion, shared by the band simulation and the run.
import numpy as np

N_SUB = 25          # stars a subsample
WINDOW = 50.0       # km/s either side of the systemic velocity
VSYS = {'Car': 222.9, 'For': 55.2, 'Scl': 111.4, 'Sex': 224.3}   # Walker et al. 2009, fixed before the run

def ml(V, E, iters=200):
    """The carried route: the Gaussian likelihood, each star's quoted error declared,
    sigma by Fisher scoring on sigma^2 (mean profiled), floored at 0. V, E: (draws, n)."""
    s2 = np.maximum(V.var(axis=1) - (E ** 2).mean(axis=1), 1.0)
    for _ in range(iters):
        w = 1.0 / (s2[:, None] + E ** 2)
        mu = (w * V).sum(1) / w.sum(1)
        r2 = (V - mu[:, None]) ** 2
        s2 = np.maximum(s2 + (w * w * r2 - w).sum(1) / (w * w).sum(1), 0.0)
    return np.sqrt(s2)

def read(V, E):
    """The read's route: the quartiles alone, IQR/1.349, the errors taken off in
    quadrature by their median square (an order statistic too); floored at 0."""
    q1, q3 = np.quantile(V, [0.25, 0.75], axis=1)
    s2 = ((q3 - q1) / 1.3490) ** 2 - np.median(E ** 2, axis=1)
    return np.sqrt(np.maximum(s2, 0.0))

def score(est, T):
    L = np.log(np.maximum(est, 0.1) / T)
    return float(np.sqrt((L ** 2).mean())), float(np.median(est / T) - 1)
