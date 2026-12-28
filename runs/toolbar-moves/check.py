"""The toolbar's moves (R1943): a still thing read again and again by a bar of n even buttons, home at the middle edge.
A computation of three rules, no prediction (the wandering thing added after the still runs); the same rules as two-toolbars.html's moves panel (`movesRead`).

Button j, from -n/2 to n/2 - 1, holds the line from c + H tan(j pi/n) to c + H tan((j + 1) pi/n), 1/n of the weight; its
middle, by weight, is c + H tan((j + 1/2) pi/n). After each read home c goes to the kept button's middle. Then:
  held     the scale H stays (the write with K held, R1836);
  step     H is set so the buttons next to home are as wide as the step just taken, H tan(pi/n) = |step| (the first
           page's write with the count clamped, the scale standing in for K near home, R1898);
  handover the kept button is laid over the whole bar, its weight shared evenly, under the first read's weight (a
           stretch, put in; log2 n bits a read by construction).
Reported: the mean of log2 |thing - home| over 2,000 things drawn from the Cauchy, and the bits a read from read 10 to 40
(for the handover, from read 1 to 8, before a double runs out).
"""
import math, random

def kept(x, c, H, n):
    j = math.floor(math.atan((x - c) / H) / (math.pi / n))
    return max(-n // 2, min(n // 2 - 1, j))

def run(rule, n, reads=40, trials=2000, seed=1):
    rnd = random.Random(seed); out = [0.0] * reads
    for _ in range(trials):
        x = math.tan(math.pi * (rnd.random() - .5)); c, H = 0.0, 1.0; lo, hi = -math.pi / 2, math.pi / 2
        for r in range(reads):
            if rule == 'handover':
                th = math.atan(x); w = (hi - lo) / n; j = min(n - 1, int((th - lo) / w)); lo, hi = lo + j * w, lo + (j + 1) * w
                c = math.tan((lo + hi) / 2)
            else:
                j = kept(x, c, H, n); c2 = c + H * math.tan((j + .5) * math.pi / n); s = abs(c2 - c); c = c2
                if rule == 'step' and s > 0: H = s / math.tan(math.pi / n)
            out[r] += math.log2(abs(x - c) + 1e-300) / trials
    return out

def run_moving(rule, n, m, reads=200, trials=500, seed=1):   # the thing wanders by a normal step of spread m after each read
    rnd = random.Random(seed); out = [0.0] * reads
    for _ in range(trials):
        x = math.tan(math.pi * (rnd.random() - .5)) * 3; c, H = 0.0, 1.0; lo, hi = -math.pi / 2, math.pi / 2
        for r in range(reads):
            if rule == 'handover':
                th = math.atan(x); w = (hi - lo) / n; j = min(n - 1, max(0, math.floor((th - lo) / w)))
                if w > 1e-15: lo, hi = lo + j * w, lo + (j + 1) * w      # a thing gone out stays in the kept place's end
                c = math.tan((lo + hi) / 2)
            else:
                j = kept(x, c, H, n); c2 = c + H * math.tan((j + .5) * math.pi / n); s = abs(c2 - c); c = c2
                if rule == 'step' and s > 0: H = s / math.tan(math.pi / n)
            out[r] += math.log2(abs(x - c) / m + 1e-300) / trials
            x += rnd.gauss(0, m)
    return out

ok = True
for n in (4, 6, 10, 16, 22, 40):
    for rule in ('held', 'step', 'handover'):
        o = run(rule, n, reads=8 if rule == 'handover' else 40)
        bits = -(o[7] - o[0]) / 7 if rule == 'handover' else -(o[39] - o[9]) / 30
        print(f"n = {n:2d} {rule:8s}: mean log2 |thing - home| after reads 1, 2, 5, 8"
              + ("" if rule == 'handover' else ", 10, 20, 40") + ": "
              + ", ".join(f"{o[i]:.1f}" for i in ((0, 1, 4, 7) if rule == 'handover' else (0, 1, 4, 7, 9, 19, 39)))
              + f"; bits a read {bits:.2f}" + (f" (log2 n = {math.log2(n):.2f})" if rule == 'handover' else ""))
        want = {'held': bits < 0.05, 'step': abs(bits - 1) < 0.05, 'handover': abs(bits - math.log2(n)) < 0.1}[rule]
        ok &= want
print("A thing that wanders by a normal step of spread m after each read (added after the still runs; the panel's"
      " 'moves a little' and 'moves a lot'); mean log2(|thing - home| / m), 500 things, at reads 1, 10, 50, 100, 200:")
for m in (0.05, 0.5):
    for n in (6, 16, 40):
        for rule in ('held', 'step', 'handover'):
            o = run_moving(rule, n, m)
            print(f"  m = {m} n = {n:2d} {rule:8s}: " + ", ".join(f"{o[i]:.1f}" for i in (0, 9, 49, 99, 199)))
            if rule == 'step': ok &= all(-3.3 < o[i] < -1.5 for i in (49, 99, 199))   # follows, a fraction of the move
            if rule == 'handover': ok &= o[199] > o[49] > 1                          # loses it, more the longer
print("held: scale held gains nothing past the first reads; as wide as the step, one bit a read at every n;"
      " handed over, log2 n; a wandering thing followed by the step at an eighth to a quarter of its move, at every"
      " count and both moves, the scale held at a level its own scale sets, and lost by the handover" if ok else "FAILED")
raise SystemExit(0 if ok else 1)
