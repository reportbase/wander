"""A check of run 4's kernel, outside run 4's heats; no run-4 output. Exact.
1. q = 6, L = 16, T = 1.0 and 0.4 (run 4's q = 6 window is 0.59 to 0.87): with and without the clusters, s and
   <cos(q*Phi)> agree, since the clusters change only how fast the chain moves.
2. q = 2 is the Ising model: at T = 2.0, s = pi*sqrt(P), P the share of unlike neighbours, against Onsager's energy
   (infinite sheet; L = 16 is near it there). Usage: python3 -I kernel_check.py path/to/clock4.so"""
import ctypes, math, sys
import numpy as np
from scipy.special import ellipk
lib = ctypes.CDLL(sys.argv[1])
lib.run_chain.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                          np.ctypeslib.ndpointer(np.float64), ctypes.POINTER(ctypes.c_double)]
def run(q, L, T, seed, M, w):
    ser, s = np.zeros(M), ctypes.c_double(); lib.run_chain(q, L, T, seed, 2000, M, w, ser, ctypes.byref(s)); return ser.mean(), s.value
for T in (1.0, 0.4):
    for w, M in ((1, 100000), (0, 300000)):
        r = [run(6, 16, T, sd, M, w) for sd in (1, 2, 3)]
        print(f'q=6 T={T} clusters={w}: <cos qPhi> {np.mean([x[0] for x in r]):+.4f}  s {np.mean([x[1] for x in r]):.4f} ± {np.std([x[1] for x in r]) / math.sqrt(2):.4f}')
K = 0.5; k = 2 * math.sinh(2 * K) / math.cosh(2 * K)**2
u = -1 / math.tanh(2 * K) * (1 + 2 / math.pi * (2 * math.tanh(2 * K)**2 - 1) * ellipk(k * k))
print(f'q=2 T=2.0: exact s {math.pi * math.sqrt((1 + u / 2) / 2):.4f};  clusters {np.mean([run(2, 16, 2.0, sd, 100000, 1)[1] for sd in (1, 2, 3)]):.4f};'
      f'  Metropolis alone {np.mean([run(2, 16, 2.0, sd, 300000, 0)[1] for sd in (1, 2, 3)]):.4f}')
