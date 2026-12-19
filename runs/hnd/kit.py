"""HND: the multi-pass read with the pivot moved by a record, as Higgins et al. (2007) describe it.

A photon is a pair on two ways. Sent p times through the unknown turn and once through the feedback, it is read at
K = 2 and its first outcome comes with the chance (1 + v·cos(p·phi − Phi))/2: at full contrast the heat 1/(1 + a²) at
the half-slope a of p·phi − Phi. The record is the posterior of phi from an even start, held as its Fourier
coefficients c_0, c_p, c_2p, ... (the only ones a stage at p passes can touch), so a read is a shift by one place.
The feedback for the next read is the one after which the sharpness of p·phi, |c_p|/c_0, is expected greatest; with
one read a stage that is Kitaev's rule. The estimate is the direction of the mean pair, −arg c_1.

The angles here are the writer's: the paper's scheme is stated in them, and this file rebuilds that scheme.
"""
import numpy as np


def read(d, Phi, s, v=1.0):
    """One read. d: (B, J + 1) coefficients at multiples of the stage's p; s: +1 or −1, the outcome."""
    B, J1 = d.shape
    out = np.empty((B, J1 + 1), complex)
    e = np.exp(1j * Phi)[:, None]
    w = (v * s / 4.0)[:, None]
    out[:, :J1] = 0.5 * d
    out[:, J1] = 0.0
    out[:, 1:] += w * np.conj(e) * d                      # c_{k−p}
    out[:, 0] += (w * np.conj(e))[:, 0] * np.conj(d[:, 1]) if J1 > 1 else 0.0
    out[:, :J1 - 1] += w * e * d[:, 1:]                    # c_{k+p}
    return out


def best_phi(d, v=1.0, rounds=3, G=48):
    """The feedback after which the expected sharpness of p·phi is greatest."""
    B, J1 = d.shape
    c0 = d[:, 0]
    A = d[:, 1] / 2 if J1 > 1 else np.zeros(B, complex)
    c2 = d[:, 2] if J1 > 2 else np.zeros(B, complex)
    lo, width = np.zeros(B), np.pi
    for r in range(rounds):
        g = lo[:, None] + width * (np.arange(G)[None, :] + 0.5) / G
        e = np.exp(1j * g)
        Bv = (v / 4.0) * (c0[:, None] * np.conj(e) + c2[:, None] * e)
        f = np.abs(A[:, None] + Bv) + np.abs(A[:, None] - Bv)
        best = g[np.arange(B), np.argmax(f, axis=1)]
        width = 3 * width / G
        lo = best - width / 2
    return best


def halve(d):
    """The stage's p is halved: the coefficients stand at every second place."""
    out = np.zeros((d.shape[0], 2 * d.shape[1] - 1), complex)
    out[:, ::2] = d
    return out


def estimates(B, M, K, rng, v_true=None, v_model=1.0):
    """B estimates by the adaptive scheme, M reads a stage, stages p = 2^K down to 1. Returns phi − estimate."""
    phi = rng.uniform(0, 2 * np.pi, B)
    d = np.ones((B, 1), complex)
    first = True
    for k in range(K, -1, -1):
        p = 2 ** k
        vt = 1.0 if v_true is None else v_true(p)
        for _ in range(M):
            Phi = rng.uniform(0, 2 * np.pi, B) if first else best_phi(d, v_model)
            first = False
            s = np.where(rng.uniform(size=B) < 0.5 * (1 + vt * np.cos(p * phi - Phi)), 1.0, -1.0)
            d = read(d, Phi, s, v_model)
            d /= np.abs(d[:, :1])
        if k:
            d = halve(d)
    return phi + np.angle(d[:, 1])


def standard(B, N, rng, v_true=1.0, v_model=1.0):
    """B estimates from N single passes, the feedback stepped by pi/N from one photon to the next."""
    phi = rng.uniform(0, 2 * np.pi, B)
    Phi0 = rng.uniform(0, 2 * np.pi, B)
    d = np.ones((B, 1), complex)
    for i in range(N):
        Phi = Phi0 + i * np.pi / N
        s = np.where(rng.uniform(size=B) < 0.5 * (1 + v_true * np.cos(phi - Phi)), 1.0, -1.0)
        d = read(d, Phi, s, v_model)
        d /= np.abs(d[:, :1])
    return phi + np.angle(d[:, 1])


def holevo(diff):
    """Holevo's variance of a set of leftover turns: with C the mean of the pair's first part, 1/C² − 1."""
    return np.mean(np.cos(diff)) ** -2 - 1


def exact(M, K, v=1.0):
    """Every record of outcomes from an even start: the sharpness is the sum of |c_1| over records."""
    d = np.ones((1, 1), complex)
    first = True
    for k in range(K, -1, -1):
        for _ in range(M):
            Phi = np.zeros(len(d)) if first else best_phi(d, v, rounds=5)
            first = False
            d = np.concatenate([read(d, Phi, np.ones(len(d)), v), read(d, Phi, -np.ones(len(d)), v)])
        if k:
            d = halve(d)
    S = np.sum(np.abs(d[:, 1])) / np.sum(np.abs(d[:, 0]))
    return M * (2 ** (K + 1) - 1), S ** -2 - 1
