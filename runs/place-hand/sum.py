"""Adds up run.mjs's outputs: python3 -I sum.py out1.json out2.json …"""
import json, sys
rows = [r for f in sys.argv[1:] for r in json.load(open(f))]
def show(name, R):
    ok = [r for r in R if r['reach']]
    if not ok: return
    print(f"{name}: {len(R)} places, {len(ok)} reached, {sum(r['pot'] for r in ok)} potted or kept the turn")
    for who in ('aid', 'chance'):
        for h in ('fine', 'fair', 'loose', 'aim', 'power', 'height'):
            c = [sum(r[who][h][i] for r in ok) for i in range(4)]
            if c[0]: print(f"  {who:6} {h:6} one {100*c[1]/c[0]:.0f} two {100*c[2]/c[0]:.0f} pot {100*c[3]/c[0]:.0f}")
made = [r for r in rows if r['key'] == 'made']; games = [r for r in rows if r['key'] != 'made']
show('made', made)
for k in ('none', 'one', 'two', 'ball'): show('made, ' + k, [r for r in made if r['kind'] == k])
show('games', games)
for k in dict.fromkeys(r['key'] for r in games): show(k, [r for r in games if r['key'] == k])
