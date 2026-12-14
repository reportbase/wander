"""CBU run 4, diagnostic after the verdict (changes nothing): J3's worst KiDS prefix, with and without the 553 slopes
exactly 1.0 (the tie named sends them to b1 = 1 and then every later bit 0)."""
import re as _re
src = open("runs/cbu4/cbu4.py").read()
head = src.split("# ================================================================ Part J")[0]
exec(compile(head.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = 'runs/cbu4'"), "cbu4", "exec"))
exec(compile(src.split("# ================================================================ Part J")[1].split("J1 = True")[0], "cbu4J", "exec"))
sv = DATA["KiDS"]; B = bits_of(sv, 6)
pref = (B[:, 0] << 4) | (B[:, 1] << 3) | (B[:, 2] << 2) | (B[:, 3] << 1) | B[:, 4]
sel = pref == 0b10000; tie = sv == 1.0
for lab, m in [("all", sel), ("without the ties at 1.0", sel & ~tie)]:
    n = int(m.sum()); p = float(B[m, 5].mean())
    print(f"KiDS prefix 10000, {lab}: n = {n}, P(b6 = 1) = {p:.5f}, off 1/2 {abs(p - 0.5):.5f}, standard error {(0.25 / n) ** 0.5:.5f}")
print("ties at 1.0 in that prefix:", int((sel & tie).sum()))
