#!/bin/bash
# Rerun every check *Reads and Writes* cites that has a saved output beside it (script.py and script.txt), and compare.
# The list is read from the paper, so a check cited in a new passage is picked up with no edit here. Run from anywhere:
#   bash runs/rw-map/checks.sh
# The claims page's runs are read too (papers/reads-and-writes-claims.md). Given claim IDs, it reruns only the
# scripts those rows cite: bash runs/rw-map/checks.sh C4.7 C6a.3
# Prints SAME, DIFF or FAIL (exit status other than 0) for each, then the count; exits 1 if any is not SAME.
# Needs Python 3 with numpy, scipy and sympy. About 90 seconds in parallel, the longest
# runs/pair-three-parties/primes.py. Not run here: runs/vsk/engine-check.mjs (three steps, node; see its header), and
# cited scripts with no saved output (runs/cnb, runs/eng, runs/two/two_thumbs.py).
cd "$(dirname "$0")/../.."
if [ $# -gt 0 ]; then
  src=$(for id in "$@"; do grep -E "^\| $id \|" papers/reads-and-writes-claims.md ||
    { echo "no claim $id" >&2; exit 2; }; done) || exit 2
else
  src=$(cat papers/reads-and-writes.md papers/reads-and-writes-claims.md)
fi
mapfile -t runs < <(printf '%s\n' "$src" | grep -o '`runs/[^`]*\.py`' | tr -d '`' | sort -u |
  while read -r f; do [ -f "$f" ] && [ -f "${f%.py}.txt" ] && echo "$f"; done)
tmp=$(mktemp -d)
for f in "${runs[@]}"; do
  (
    out=$(python3 -I "$f" 2>/dev/null); rc=$?
    if [ $rc -ne 0 ]; then echo "FAIL $f"
    elif diff -q <(printf '%s\n' "$out") "${f%.py}.txt" >/dev/null; then echo "SAME $f"
    else echo "DIFF $f"; fi
  ) > "$tmp/$(echo "$f" | tr / _)" &
done
wait
cat "$tmp"/* | sort -k2
same=$(cat "$tmp"/* | grep -c '^SAME')
echo "$same of ${#runs[@]} reproduce"
rm -r "$tmp"
[ "$same" -eq "${#runs[@]}" ]
