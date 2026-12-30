#!/bin/bash
# Rerun every check *Reads and Writes* cites that has a saved output beside it (script.py and script.txt), and compare.
# The list is read from the paper, so a check cited in a new passage is picked up with no edit here. Run from anywhere:
#   bash runs/rw-map/checks.sh
# The claims page's runs are read too (papers/archive/rw-2026-12-30/reads-and-writes-claims.md). Given claim IDs, it reruns only the
# scripts those rows cite: bash runs/rw-map/checks.sh C4.7 C6a.3
# Prints SAME, DIFF or FAIL (exit status other than 0) for each as it ends, with its seconds, then the count and those
# that are not SAME; exits 1 if any is not SAME.
# Needs Python 3 with numpy, scipy and sympy. Not run here: runs/vsk/engine-check.mjs (three steps, node; see its
# header), and cited scripts with no saved output (runs/cnb, runs/eng).
#
# Four run at a time (JOBS=2 for another number), the slowest first (26 Dec 2026, Tom, asked whether to change it so:
# "yes"). Until then all of them were started at once, and at 124 they swamped a machine of four cores. So run, the 124
# took 401 seconds there, the longest of them 205.
cd "$(dirname "$0")/../.."
if [ $# -gt 0 ]; then
  src=$(for id in "$@"; do grep -E "^\| $id \|" papers/archive/rw-2026-12-30/reads-and-writes-claims.md ||
    { echo "no claim $id" >&2; exit 2; }; done) || exit 2
else
  src=$(cat papers/archive/rw-2026-12-30/reads-and-writes.md papers/archive/rw-2026-12-30/reads-and-writes-claims.md)
fi
# The slow ones, slowest first, begun before the rest so that none is left running alone at the end. A name that is no
# longer cited does nothing here, and a new slow check only ends the run a little later until it is added.
slow="runs/pair-three-parties/primes.py runs/pbc/pbc.py runs/sharp-reads/check.py runs/what-pushes/check.py
runs/place-across/check.py runs/two-parts/check.py runs/one-rule/second.py runs/moving-record/check.py
runs/world-step/check.py runs/one-rule/samebits.py runs/prime-share/thumbs.py runs/next-read/check.py
runs/even-acts/check.py runs/halvings/check.py runs/uts/uts.py runs/ivg/ivg.py"
cited=$(printf '%s\n' "$src" | grep -o '`runs/[^`]*\.py`' | tr -d '`' | sort -u |
  while read -r f; do [ -f "$f" ] && [ -f "${f%.py}.txt" ] && echo "$f"; done)
mapfile -t runs < <((for f in $slow; do grep -Fx "$f" <<< "$cited"; done
  grep -Fxv -f <(printf '%s\n' $slow) <<< "$cited") | sed '/^$/d')
one() {
  local f=$1 t=$SECONDS out rc r
  out=$(python3 -I "$f" 2>/dev/null); rc=$?
  if [ $rc -ne 0 ]; then r=FAIL
  elif diff -q <(printf '%s\n' "$out") "${f%.py}.txt" >/dev/null; then r=SAME
  else r=DIFF; fi
  echo "$r $f $((SECONDS - t)) s"
}
export -f one
said=$(mktemp)
printf '%s\n' "${runs[@]}" | sed '/^$/d' | xargs -P "${JOBS:-4}" -I{} bash -c 'one "$1"' _ {} | tee "$said"
same=$(grep -c '^SAME' "$said")
echo "$same of ${#runs[@]} reproduce"
grep -v '^SAME' "$said"
rm "$said"
[ "$same" -eq "${#runs[@]}" ]
