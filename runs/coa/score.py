# Scores COA run 1's D1-D4 from runs/coa/coa1.json, by the plan's letter.
import json, statistics as st
R = json.load(open("runs/coa/coa1.json"))
by = {}
for r in R: by.setdefault(r["name"], {})[r["scale"]] = r
names = list(by); n = len(names)
d1 = [nm for nm in names if by[nm][10]["best_share"] < by[nm][110]["best_share"]]
meds = {s: st.median(by[nm][s]["best_share"] for nm in names) for s in (110, 50, 10)}
print(f"D1: lower at 10m than 110m for {len(d1)}/{n} ({len(d1)/n:.0%}); medians 110m {meds[110]:.3f}, 50m {meds[50]:.3f}, 10m {meds[10]:.3f}")
print("   D1", "not killed" if len(d1) >= 0.8 * n and meds[110] > meds[50] > meds[10] else "KILLED")
ge = [nm for nm in names if by[nm][10]["g_see"] >= by[nm][110]["g_see"]]
gt = [nm for nm in names if by[nm][10]["g_see"] > by[nm][110]["g_see"]]
print(f"D2: 10m >= 110m for {len(ge)}/{n}, strictly more for {len(gt)}/{n}")
print("   D2", "not killed" if len(ge) == n and len(gt) >= 0.8 * n else "KILLED", [nm for nm in names if nm not in ge])
bad, ratios = [], []
for r in R:
    capped = r["g_see"] >= 60 and r["g_place"] >= 60
    if not capped and not r["g_place"] > r["g_see"]: bad.append((r["name"], r["scale"], r["g_see"], r["g_place"]))
    ratios.append(r["g_place"] / r["g_see"])
mr = st.median(ratios)
print(f"D3: place > see fails at {bad}; median place/see {mr:.2f}")
print("   D3", "not killed" if not bad and 1.3 <= mr <= 2.5 else "KILLED")
d4 = [nm for nm in names if by[nm][10]["run_med"] < by[nm][110]["run_med"]]
print(f"D4: run ahead shorter at 10m for {len(d4)}/{n}")
print("   D4", "not killed" if len(d4) >= 0.8 * n else "KILLED")
for s in (110, 50, 10):
    print(f"  1:{s}m  median see {st.median(by[nm][s]['g_see'] for nm in names)}  place {st.median(by[nm][s]['g_place'] for nm in names)}"
          f"  run ahead {st.median(by[nm][s]['run_med'] for nm in names):.1f} km  capped place {sum(by[nm][s]['g_place']>=60 for nm in names)}")
