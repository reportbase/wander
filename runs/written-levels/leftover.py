"""A cycle's own leftover (24 Dec 2026, Tom: "its own leftover"; held with R1809, not ruled).
A whole of m parts, each part's turn kept at Kp (its slot's middle) and the kept turns composed; the whole kept at Kw,
slot j, whose middle is the next pivot. The next act reads the whole again about that pivot, the pivot an edge (as the
nexus is K = 2's edge), at Kw and at 2Kw. Asked: does the next read tell whether the last write held (the written slot
the true whole's slot), and by how many slots it missed? And a carried cycle, reading only the parts and never the whole
again: does anything it reads hold the whole's miss?
Slots missed are counted round the ring, so a miss of half of it, +Kw/2 or -Kw/2, is one place either way.
Turns are whole numbers of a turn's L parts, L divisible by every K here, so slots and middles are exact (no float tie
at an edge); the angle is the writer's translation (R1697).
Run: python3 -I runs/written-levels/leftover.py | diff - runs/written-levels/leftover.txt  (about a minute)."""
import numpy as np
rng = np.random.default_rng(11)
L = 2**6 * 3 * 37 * 1024                      # parts of a whole turn: divisible by 8, 16, 24, 32, 37, 64, 74
def slot(h, K): return (h % L) // (L // K)
def snap(t, K): u = L // K; return ((t + u // 2) // u) * u
def turns(T, m): return rng.integers(-L // 6, L // 6 + 1, (T, m))   # each within a third of a half turn either way
print("m    Kw  Kp  | held    | next read at Kw: by home, held among those | at 2Kw: by home <=> held, slots missed told")
for m, Kw, Kp in [(16, 8, 37), (16, 8, 16), (64, 8, 74), (64, 8, 24), (256, 16, 64)]:
    T = 200000; t = turns(T, m); h0 = rng.integers(0, L, T)
    true = h0 + t.sum(1); comp = h0 + snap(t, Kp).sum(1)
    j = slot(comp, Kw); w = L // Kw; piv = j * w + w // 2
    held = slot(true, Kw) == j
    miss = ((slot(true, Kw) - j + Kw // 2) % Kw) - Kw // 2
    left = (true - piv) % L                                       # the leftover, as the next read holds it
    s1 = left // w; by1 = (s1 == 0) | (s1 == Kw - 1)
    s2 = left // (w // 2); K2 = 2 * Kw; by2 = (s2 == 0) | (s2 == K2 - 1)
    hs = np.where(s2 < Kw, s2, s2 - K2)                           # half slots from the pivot, signed
    told = np.where(hs >= 0, (hs + 1) // 2, -((-hs) // 2))
    print(f"{m:<5}{Kw:<4}{Kp:<4}| {held.mean():.4f}  | {by1.mean():.4f}, {held[by1].mean():.4f}"
          f"                       | {np.mean(by2 == held):.6f}, {np.mean((told - miss) % Kw == 0):.6f}")
m, Kp = 64, 24; t = turns(20000, m); e = (snap(t, Kp) - t).astype(float); u = L / Kp
r = max(abs(np.corrcoef(slot(snap(t[:, i], Kp), Kp), e.sum(1))[0, 1]) for i in range(m))
print(f"carried, m {m}, Kp {Kp}: largest |corr| of a part's read with the whole's drift {r:.3f};"
      f" drift variance / (m u^2/12) = {e.sum(1).var() / (m * u * u / 12):.3f}")
