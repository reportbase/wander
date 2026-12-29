"""NFC run 4 (plans/nfc-plan.md, "Run 4"): the q-state clock model with Wolff clusters, kernel runs/nfc/clock4.c.
Exact: a simulation on streams made for it. Twelve heats from 0.85 to 1.25 times 8*pi/q^2; L = 16, 32, 64; four
independent chains a point, each settling 2000 steps from the ordered start and measuring 20000. Per chain: m_q, the
mean of cos(q*Phi); s; and tau, the integrated autocorrelation time of cos(q*Phi) by the windowed sum (window the
first W >= 6 tau). Usage: python3 -I clock4.py q path/to/clock4.so. Writes runs/nfc/clock4_q{q}.json.
Written before any run-4 output was read."""
import ctypes, json, sys, time
import numpy as np

q, so = int(sys.argv[1]), sys.argv[2]
SETTLE, MEASURE, CHAINS, SIZES = 2000, 20000, 4, (16, 32, 64)
HEATS = [round(8 * np.pi / q**2 * f, 5) for f in np.linspace(0.85, 1.25, 12)]
lib = ctypes.CDLL(so)
lib.run_chain.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                          np.ctypeslib.ndpointer(np.float64), ctypes.POINTER(ctypes.c_double)]


def tau_int(x):
    x = x - x.mean(); n = len(x); v = x.var()
    if v == 0: return 0.5
    f = np.fft.rfft(x, 2 * n); acf = np.fft.irfft(f * np.conj(f))[:n] / (v * np.arange(n, 0, -1))
    tau = 0.5
    for W in range(1, n):
        tau += acf[W]
        if W >= 6 * tau: break
    return float(tau)


out = dict(q=q, settle=SETTLE, measure=MEASURE, chains=CHAINS, heats=HEATS, sizes=SIZES, points=[])
t0 = time.time()
for i, T in enumerate(HEATS):
    for L in SIZES:
        mq, s, tau = [], [], []
        for c in range(CHAINS):
            ser, sv = np.zeros(MEASURE), ctypes.c_double()
            lib.run_chain(q, L, T, 10**8 * q + 10**5 * L + 100 * i + c, SETTLE, MEASURE, 1, ser, ctypes.byref(sv))
            mq.append(float(ser.mean())); s.append(sv.value); tau.append(tau_int(ser))
        out['points'].append(dict(L=L, T=T, mq=mq, s=s, tau=tau))
        print(f'q={q} T={T:.5f} L={L:3d} mq={np.mean(mq):+.4f} (chains {" ".join(f"{v:+.3f}" for v in mq)}) s={np.mean(s):.4f} '
              f'tau max {max(tau):.1f}  ({time.time() - t0:.0f}s)', flush=True)
json.dump(out, open(f'runs/nfc/clock4_q{q}.json', 'w'), indent=1)
