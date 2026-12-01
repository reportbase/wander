"""Pull the arm's angle out of Kaheman et al. 2022's SinglePendulumArm_RawData_1.mat (Zenodo 6633719, CC BY 4.0).
The file holds a Simulink Dataset object that scipy.io.loadmat does not unpack; the arrays sit in the MCOS
'__function_workspace__' (per the finder's reading note). Writes t, swing angle from straight down (rad) as CSV.
Usage: python3 -I runs/pdm/extract_kaheman.py <mat file> <out.csv>"""
import io, sys
import numpy as np
import scipy.io
from scipy.io.matlab._mio5 import MatFile5Reader

src, out = sys.argv[1], sys.argv[2]
ws = scipy.io.loadmat(src)['__function_workspace__'].tobytes()
buf = io.BytesIO(b' ' * 116 + b'\x00' * 8 + b'\x00\x01IM' + ws[8:])
rd = MatFile5Reader(buf, mat_dtype=False, squeeze_me=False)
rd.initialize_read()
buf.seek(128)
found = []
while True:
    try:
        hdr, nxt = rd.read_var_header()
    except Exception:
        break
    arr = rd.read_var_array(hdr, process=False)
    found.append(arr)
    buf.seek(nxt)
# walk everything for float64 arrays of the right length
cands = []
def walk(x, depth=0):
    if depth > 12:
        return
    if isinstance(x, np.ndarray):
        if x.dtype == np.float64 and x.size == 97265:
            cands.append(x.ravel())
        elif x.dtype == object or x.dtype.names:
            for v in (x.ravel() if x.dtype == object else [x[n] for n in x.dtype.names]):
                walk(v, depth + 1)
for a in found:
    walk(a)
print('float64 arrays of 97265 samples found:', len(cands))
ang = None
for c in cands:
    if abs(np.median(c[:3000]) - np.pi) < 0.05:     # the arm at rest at pi before the swing
        ang = c
        break
th = ang - np.pi
t = np.arange(th.size) * 0.001
np.savetxt(out, np.column_stack([t, th]), delimiter=',', header='t,theta', comments='', fmt='%.6f')
print('wrote', out, th.size, 'samples')
