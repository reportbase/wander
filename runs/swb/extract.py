"""SWB: a pendulum recording out of its .mat, as t (seconds) and theta (radians) in a CSV.  Reads only the first arm's angle.
    python3 -I runs/swb/extract.py <mat file> <out.csv> <seconds a sample>
One file names its angle, Theta1; the other holds a Simulink object scipy does not unpack (the way in is
runs/pdm/extract_kaheman.py's), whose first long signal is the angle by the archive's own note.  Mended when the files were first opened: the plan's
rule, the array whose values stand on the encoder's steps, found none, since the angle is written smoothed."""
import io, sys, hashlib
import numpy as np, scipy.io
from scipy.io.matlab._mio5 import MatFile5Reader
src, out, dt = sys.argv[1], sys.argv[2], float(sys.argv[3])
print('sha256', hashlib.sha256(open(src, 'rb').read()).hexdigest())
m = scipy.io.loadmat(src); found = [v for k, v in m.items() if isinstance(v, np.ndarray) and k != '__function_workspace__']
if '__function_workspace__' in m:
    ws = m['__function_workspace__'].tobytes(); buf = io.BytesIO(b' ' * 116 + b'\x00' * 8 + b'\x00\x01IM' + ws[8:])
    rd = MatFile5Reader(buf, mat_dtype=False, squeeze_me=False); rd.initialize_read(); buf.seek(128)
    while True:
        try: hdr, nxt = rd.read_var_header()
        except Exception: break
        found.append(rd.read_var_array(hdr, process=False)); buf.seek(nxt)
long_ = []
def walk(x, depth=0):
    if depth > 14 or not isinstance(x, np.ndarray): return
    if x.dtype.names: [walk(v, depth + 1) for n in x.dtype.names for v in np.atleast_1d(x[n]).ravel()]
    elif x.dtype == object: [walk(v, depth + 1) for v in x.ravel()]
    elif x.dtype.kind == 'f' and x.size > 20000 and x.size == max(x.shape): long_.append(x.ravel().astype(float))
for a in found: walk(a)
if 'Theta1' in m: q = m['Theta1'][0, 0]; th = q['signals'][0, 0]['values'].ravel().astype(float); t = q['time'].ravel(); print('clock', t[0], 'to', t[-1], 's')
else: th = long_[0]
print('long arrays', len(long_), ' values off the encoder\'s steps', round(float(np.mean(np.abs(th / (2 * np.pi / 10000) - np.round(th / (2 * np.pi / 10000))) > 0.01)), 3))
np.savetxt(out, np.column_stack([np.arange(th.size) * dt, th]), delimiter=',', header='t,theta', comments='', fmt='%.7f')
print('wrote', th.size, 'samples,', round(th.size * dt, 1), 's')
