#!/usr/bin/env python3
"""QND run 1, the measured part (plans/qnd-plan.md, M1 to M4), on Guerlin et al. (2007), arXiv 0707.3880.

    pdfimages -png <the e-print's PDF> <dir>/g          # the third picture, g-002.png, is the paper's Fig. 3
    python3 -I runs/qnd/qnd_data.py <dir>/g-002.png runs/qnd/run1-bands-model.txt runs/qnd/run1-bands-paper.txt

The paper's stated numbers are below, each with the words it was taken from. The bands are bands.py's, run at
those numbers before the picture was opened. The picture is a bitmap: the eight tall bars are read to about a
pixel, and that precision is added to the bands.
"""
import hashlib, math, re, sys
import numpy as np
from PIL import Image

SHA_FIG3 = '2a330017b2b58760d20a284cdfbd4194fea4af4bba0dcc144aa218111ff02662'
# the paper's text
A, B = 0.907, 0.674            # "A = 0.907 +- 0.004, B = 0.674 +- 0.004": P(j = 0) = [A + B cos(n Phi - phi)]/2
PHI = 0.233                    # "Phi/pi = 0.233 +- 0.004"
PIV = (-0.464, -0.229, -0.015, 0.261)   # "phi_i/pi = ...", used "in random order"
R, TC, NT = 110, 0.130, 0.05   # "110 (j, i) doublets"; "Tc = 0.130 s"; "nt = 0.05"
DT = 2.33e-4                   # "separated on average by 2.33e-4 s"; 110 of them are 0.0256 s ("Tm ~ 0.026 s")
N0, N0E = 3.82, 0.04           # "n0 = 3.82 +- 0.04"
NSEQ = 2000                    # "2,000 independent sequences"
FIT, FITE = 3.46, 0.04         # "<n>ave = 3.46 +- 0.04", Poisson's law fitted to the whole-number peaks
CONV = 0.77                    # "normalized to 0.77 (probability of fully converged sequences)"; "the 23% background"
EX0, EX0E = 0.019, 0.006       # "excess probability of 0.019 +- 0.006 for n = 0"
SETTLE = 50                    # "After ~50 atoms ... each distribution has turned into a main peak with a small satellite"
PREC = 0.002                   # the picture's reading: two pixels and a half; a row is 0.0008

kills = []; untestable = []
def verdict(name, ok, note=''):
    print('  %s: %s %s' % (name, 'held' if ok else 'KILLED', note))
    if not ok: kills.append(name)

# ---------------------------------------------------------------- the picture
path = sys.argv[1]
raw = open(path, 'rb').read()
sha = hashlib.sha256(raw).hexdigest()
print('Fig. 3 picture sha256', sha, '(as recorded)' if sha == SHA_FIG3 else '(NOT the recorded file)')
im = np.array(Image.open(path).convert('RGB')).astype(int)
S = im.sum(axis=2); Rc, G, Bc = im[..., 0], im[..., 1], im[..., 2]
H, W = S.shape
def top_edge(col_lo, col_hi, r_lo, r_hi, level=450):
    """the row, to a fraction, at which the mean brightness over the columns first falls through `level` going down"""
    prof = S[:, col_lo:col_hi + 1].mean(axis=1)
    for r in range(r_lo + 1, r_hi):
        if prof[r - 1] > level >= prof[r]:
            return r - 1 + (prof[r - 1] - level) / (prof[r - 1] - prof[r])
    return None
# x ticks under the axis
dark = S < 330
axis_row = int(np.argmax(dark[H // 2:, :].sum(axis=1)) + H // 2)
xt = [c for c in range(40, W) if dark[axis_row + 1:axis_row + 8, c].sum() >= 3]
print('axis line at row', axis_row)
xticks = []
for c in xt:
    if xticks and c - xticks[-1][-1] <= 1: xticks[-1].append(c)
    else: xticks.append([c])
xticks = [sum(g) / len(g) for g in xticks]
print('x ticks at columns', ' '.join('%.1f' % x for x in xticks), '(numbers 0 to 7)')
# y ticks inside the right frame: the first row of each that is black
frame = int(np.argmax(dark[:, W - 20:].sum(axis=0)) + W - 20)
ticks = []
for r in range(30, 185):
    if (S[r, frame - 4:frame] < 250).sum() >= 3 and not (ticks and r - ticks[-1] <= 3):
        ticks.append(r)
print('y ticks, first black row:', ' '.join('%d' % t for t in ticks), '(0.15, 0.10, 0.05)')
assert len(ticks) == 3 and len(xticks) == 8
vals = np.array([0.15, 0.10, 0.05]); tk = np.array(ticks, dtype=float)
slope, icpt = np.polyfit(tk, vals, 1)                      # probability = slope * row + icpt
res = vals - (slope * tk + icpt)
print('  %.3f pixels to 0.05; ticks off the line by at most %.5f; the line reaches 0 at row %.2f (the axis line is at row %d)'
      % (-0.05 / slope, np.abs(res).max(), -icpt / slope, axis_row))
# a bar's top is its black outline: the first row with three black pixels across the bar (the fitted curve, drawn
# in blue over some tops, and the grey error bars are not black)
red = (Rc > 180) & (G < 90) & (Bc < 90)
blue = (Bc > 150) & (Rc < 110) & (G < 110)
black = (S < 200) & ~blue
peaks = []; rows_read = []
for k, x in enumerate(xticks):
    xc = int(math.floor(x))
    rtop = np.where(red[:, xc - 4:xc + 5].any(axis=1))[0].min()
    e = None
    for r in range(rtop - 8, rtop + 1):
        if black[r, xc - 4:xc + 5].sum() >= 3: e = r; break
    assert e is not None, (k, x, rtop)
    rows_read.append(e); peaks.append(slope * e + icpt)
print('bar tops, first black row:', ' '.join('%d' % r for r in rows_read))
peaks = np.array(peaks)
print('the eight peaks read from the picture: ' + ' '.join('%.4f' % x for x in peaks) + '; sum %.4f (the paper: %.2f)' % (peaks.sum(), CONV))

# ---------------------------------------------------------------- the bands
def bands(path):
    t = open(path).read()
    out = {}
    out['slot'] = [tuple(float(x) for x in m) for m in re.findall(r'slot \d\s+([\d.]+)\s+([\d.]+) to ([\d.]+)', t)]
    out['peak'] = [tuple(float(x) for x in m) for m in re.findall(r'peak \d\s+([\d.]+)\s+([\d.]+) to ([\d.]+)', t)]
    g = lambda pat: tuple(float(x) for x in re.search(pat, t).groups())
    out['conv'] = g(r'in a peak: ([\d.]+), central 98% ([\d.]+) to ([\d.]+)')
    out['fit'] = g(r'Poisson fitted to the peaks: mean ([\d.]+), central 98% ([\d.]+) to ([\d.]+)')
    out['ex0'] = g(r'peak 0 over the fitted law at 0: (-?[\d.]+), central 98% (-?[\d.]+) to (-?[\d.]+)')
    out['ge8'] = g(r'starts at 8 or more in ([\d.]+)')[0]
    out['q'] = g(r'quantiles of the count among those reached: 1% (\d+), 5% (\d+), 25% (\d+), 50% (\d+), 75% (\d+), 95% (\d+), 99% (\d+)')
    out['reached'] = g(r'reached in ([\d.]+) of sequences')[0]
    out['halves'] = g(r'name the same slot: ([\d.]+), central 98% of a sample ([\d.]+) to ([\d.]+)')
    out['nowrite'] = g(r'share of sequences with no write ([\d.]+)')[0]
    out['meankept'] = g(r'mean kept slot ([\d.]+), central 98% of a sample: ([\d.]+) to ([\d.]+)')
    return out
bm = bands(sys.argv[2]); bp = bands(sys.argv[3])

# ---------------------------------------------------------------- M1
print('\nM1  route B keeps route A\'s weights, read mid-stream')
tseq = R * DT
pred = N0 * math.exp(-tseq / (2 * TC))
off = FIT / pred - 1
print('  (a) the paper\'s fitted mean %.2f +- %.2f; n0 exp(-Tseq/2Tc) = %.2f x exp(-%.4f/%.3f) = %.4f; off by %+.2f%% (band 4%%)'
      % (FIT, FITE, N0, tseq, 2 * TC, pred, 100 * off))
print('      with the paper\'s rounded 0.026 s: %.4f. Not blind: the plan declared it, and the paper says the same itself.'
      % (N0 * math.exp(-0.026 / (2 * TC))))
verdict('M1a', abs(off) < 0.04)
def count(obs, band):
    n = 0; marks = []
    for o, (m, lo, hi) in zip(obs, band):
        ok = lo - PREC <= o <= hi + PREC; n += ok; marks.append('in' if ok else 'OUT')
    return n, marks
print('  (b) like for like: the paper\'s peaks against the simulated share of sequences whose <n> ends within 0.1 of a whole number')
n1, mk = count(peaks, bm['peak'])
for k in range(8):
    print('      peak %d  read %.4f   simulated %.4f, central 98%% %.4f to %.4f   %s' % ((k, peaks[k]) + bm['peak'][k] + (mk[k],)))
print('      %d of 8 inside (the plan\'s model of the record)' % n1)
ren = peaks / peaks.sum()
n2, mk2 = count(ren, bm['slot'])
print('      to the letter of the plan: the peaks made to sum to 1, against the simulated shares of the slot ranked first:')
print('      ' + ' '.join('%.4f(%s)' % (r, m) for r, m in zip(ren, mk2)) + ': %d of 8 inside' % n2)
n3, mk3 = count(peaks, bp['peak'])
print('      a variant, not the verdict: the record built as the paper\'s Eq. (2) is printed (A + B cos and A - B cos): %d of 8 inside (%s)'
      % (n3, ' '.join(mk3)))
verdict('M1b', n1 >= 7 and n2 >= 7)

# ---------------------------------------------------------------- M2
print('\nM2  the reads a write costs')
q = bm['q']
print('  simulated reads at which the first slot first holds 0.9: 1%% %d, 5%% %d, 25%% %d, 50%% %d, 75%% %d, 95%% %d, 99%% %d; reached by 110 reads in %.4f'
      % (q + (bm['reached'],)))
print('  the paper, of its two drawn sequences: "After ~50 atoms ... a main peak with a small satellite". It states no criterion;')
print('  the plan\'s 0.9 is used, and "~50" is taken as each sequence\'s count and as typical.')
verdict('M2', q[0] <= SETTLE <= q[6] and q[1] <= SETTLE <= q[5], '(a weak test: two sequences, and the paper\'s words are not a count at 0.9)')
print('  the variant record: 1%% %d, 50%% %d, 99%% %d' % (bp['q'][0], bp['q'][3], bp['q'][6]))

# ---------------------------------------------------------------- M3, M4
print('\nM3  the write is in the stream: not testable. The paper reads the field again with later atoms (a window of 110 slid')
print('    an atom at a time) and draws six histories; it states no share of second records that name the first\'s slot.')
print('    For the record, simulated: the two halves of the reads name one slot in %.4f (central 98%% %.4f to %.4f)' % bm['halves'])
print('M4  the stream\'s own writes: not testable. No fitted time and no measured dwell is reported; the six histories drawn')
print('    were chosen as rare ("We have selected them"). The paper states the dwell\'s formula, Tc/[n + nt(2n + 1)], the plan\'s.')
untestable += ['M3', 'M4']

# ---------------------------------------------------------------- reported only
print('\nReported only')
print('  chosen on reading the paper\'s text, before the picture was opened (not predictions of the plan):')
print('    in a peak: simulated %.4f (central 98%% %.4f to %.4f); the paper %.2f, and the picture\'s sum %.4f' % (bm['conv'] + (CONV, peaks.sum())))
print('    Poisson fitted to the peaks: simulated %.4f (%.4f to %.4f); the paper %.2f +- %.2f' % (bm['fit'] + (FIT, FITE)))
print('    peak 0 over the fitted law: simulated %.4f (%.4f to %.4f); the paper %.3f +- %.3f' % (bm['ex0'] + (EX0, EX0E)))
print('    the stream starts at 8 or more: Poisson at 3.82 gives %.4f; the paper says 3.5%%' % bm['ge8'])
print('    the stream writes during the reading in %.4f of the sequences' % (1 - bm['nowrite']))
# bits a read holds at the paper's numbers (flat paint over the eight slots, mean over the four pivots)
def H2(p): return 0.0 if p <= 0 or p >= 1 else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
def P(n, phi): return A / 2 + B / 2 * math.cos(n * PHI * math.pi - phi * math.pi)
I = sum(H2(sum(P(n, f) for n in range(8)) / 8) - sum(H2(P(n, f)) for n in range(8)) / 8 for f in PIV) / 4
def BC(n, m, f): return math.sqrt(P(n, f) * P(m, f)) + math.sqrt((1 - P(n, f)) * (1 - P(m, f)))
rhos = [math.prod(BC(n, n + 1, f) for f in PIV) ** 0.25 for n in range(7)]
print('  one read holds %.4f bits; 3 bits need at least %.1f reads; the paper uses 110, %.1f times that' % (I, 3 / I, 110 / (3 / I)))
print('  neighbours\' overlap a read: %.5f to %.5f (slots 0-1 to 6-7); at full contrast and even slots 0.92388'
      % (min(rhos), max(rhos)))
# how the record's bits grow, on the paper's numbers, the stream writing as it does
rng = np.random.default_rng(5)
ns = 40000
n = rng.poisson(N0, ns); lp = np.zeros((ns, 8)); dirs = np.arange(8) * PHI * math.pi; ph = np.array(PIV) * math.pi
marks = {}
for r in range(R):
    lose = rng.random(ns) < n * (1 + NT) * DT / TC; gain = rng.random(ns) < (n + 1) * NT * DT / TC
    n = n - lose + gain
    j = rng.integers(0, 4, ns)
    pt = np.clip(A / 2 + B / 2 * np.cos(n * PHI * math.pi - ph[j]), 1e-12, 1 - 1e-12)
    d = rng.random(ns) < pt
    p = np.clip(A / 2 + B / 2 * np.cos(dirs[None, :] - ph[j][:, None]), 1e-12, 1 - 1e-12)
    lp += np.where(d[:, None], np.log(p), np.log1p(-p))
    if r + 1 in (4, 10, 20, 30, 50, 80, 110):
        post = np.exp(lp - lp.max(axis=1, keepdims=True)); post /= post.sum(axis=1, keepdims=True)
        ent = -(post * np.log2(np.clip(post, 1e-300, None))).sum(axis=1)
        marks[r + 1] = 3 - ent.mean()
print('  the record\'s bits (3 less what is left open, mean over 40,000 simulated sequences): '
      + ', '.join('%d reads %.3f' % (k, v) for k, v in marks.items()))
print('  %.4f bits a read would give %.2f at 10 reads if bits added' % (I, 10 * I))

print('\nKilled:', ', '.join(kills) if kills else 'none', '| not testable:', ', '.join(untestable))
