"""SWN's shared pieces (plans/swn-plan.md): the data, the keepers and the two statistics, used unchanged by the bands
(band1.py, on 2017 and 2018 only) and by the test (swn1.py, on 2019).

The data: NASA OMNI2 hourly solar-wind proton density near Earth (cm^-3), field 24 of the OMNI2_YYYY.DAT records
(https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/, public, NASA SPDF/OMNIWeb; format in omni2.text there).
Hours with the fill value 999.9 are dropped: the stream is the valid hours in order, an act an arriving hour.

The keepers, each a thumb H_t set after hour t arrives (no one sees the hours after t); hour t is read against the
thumb held when it arrives, H_(t-1) (H_(-1) = the first hour's value):
  fix2, fix4    : the sign rule with a fixed factor: H times (1 + 2^-e) if the hour is above H, divided by it if below,
                  unchanged if equal (e = 2, 4). Compares only: no transcendental call, one number held.
  log4          : the one-bit gear in the log of the thumb (KSC's): the factor (1 + d), d from 1/2, halved on a flip,
                  doubled after three moves the same way, never below 2^-4. Compares only.
  ewma2, ewma4  : the carried mean, m += 2^-e (x - m).
  logewma2, logewma4 : the carried mean of the log, l += 2^-e (ln x - l), H = exp(l): a log and an exp an hour.
  win24         : the median of the last 24 hours (the first hours padded with the first value): 24 numbers held, sorted.
The statistics:
  balance A  : (hours above the thumb held when they arrive - hours below) / hours: the read's own balance, signed;
  imbalance I: the mean over t of |b_t - 1/2|, b_t the share of the next 24 hours above H_t (an equal hour counts half);
  ratio R    : the median over t of max(H_t / m_t, m_t / H_t), m_t the median of the next 24 hours.
"""
import os, hashlib, urllib.request
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv

URL = 'https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/omni2_{}.dat'
SHA = {2017: 'b53494bc4fa719da1a5e6914c93307d2c9cfa1fa77abb3883e5925bfc9e0b3bc', 2018: '2f4b43cc5106d856a4765581eaf277f10506c002d72d927b21eca85776ae0b04', 2019: '8f4e57f313687b4fb86865dbb2df06adf414c7e496b99893b86013d91744b48e'}
CACHE = os.environ.get('SWN_CACHE', '/tmp/swn-cache')
F = 24
KEEPERS = ['fix2', 'fix4', 'log4', 'ewma2', 'ewma4', 'logewma2', 'logewma4', 'win24']

def fetch(year):
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, f'omni2_{year}.dat')
    if not os.path.exists(p): urllib.request.urlretrieve(URL.format(year), p)
    raw = open(p, 'rb').read()
    h = hashlib.sha256(raw).hexdigest()
    if h != SHA[year]: raise SystemExit(f'omni2_{year}.dat: sha256 {h}, expected {SHA[year]}')
    lines = raw.decode().splitlines()
    want = 8760 if year % 4 else 8784
    if len(lines) != want: raise SystemExit(f'omni2_{year}.dat: {len(lines)} records, expected {want}')
    return lines

def density(year):
    x = []
    for line in fetch(year):
        n = float(line.split()[23])
        if n < 999: x.append(n)
    return np.array(x)

def gear(x, floor=None, fixed=None):
    T = len(x); H = np.empty(T); h = x[0]; d = 0.5 if fixed is None else fixed; run = 0; last = 0
    for t in range(T):
        xt = x[t]
        if xt != h:
            b = 1 if xt > h else -1
            if fixed is None:
                run = run + 1 if b == last else 1
                if last != 0 and b != last: d /= 2
                elif run >= 3: d *= 2; run = 0
                if d < floor: d = floor
            h = h * (1 + d) if b > 0 else h / (1 + d); last = b
        H[t] = h
    return H

def ewma(z, a=2.0 ** -4):
    T = len(z); H = np.empty(T); m = z[0]
    for t in range(T): m += a * (z[t] - m); H[t] = m
    return H

def thumbs(x):
    T = {}
    for e in (2, 4):
        T[f'fix{e}'] = gear(x, fixed=2.0 ** -e)
    T['log4'] = gear(x, floor=2.0 ** -4)
    for e in (2, 4):
        T[f'ewma{e}'] = ewma(x, 2.0 ** -e)
    for e in (2, 4):
        T[f'logewma{e}'] = np.exp(ewma(np.log(x), 2.0 ** -e))
    T['win24'] = np.median(swv(np.concatenate([np.full(23, x[0]), x]), 24), axis=1)
    return {k: T[k] for k in KEEPERS}

def balance(x, H):
    h = np.concatenate([[x[0]], H[:-1]])
    return float(((x > h).sum() - (x < h).sum()) / len(x))

def stats(x, H):
    W = swv(x[1:], F); Hh = H[:len(W)]
    b = ((W > Hh[:, None]).sum(1) + 0.5 * (W == Hh[:, None]).sum(1)) / F
    m = np.median(W, axis=1)
    return float(np.abs(b - 0.5).mean()), float(np.median(np.maximum(Hh / m, m / Hh)))

def all_stats(x):
    return {k: (balance(x, H),) + stats(x, H) for k, H in thumbs(x).items()}
