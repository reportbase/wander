#!/bin/bash
# Rerun every check of the prime arc (R1775 to R1799) and compare each with its saved output. About 2.5 minutes.
# Run from the repository root. Prints SAME or DIFF for each check, then the count.
cd "$(dirname "$0")/../.."
runs=(runs/prime-share/*.py runs/pair-three-parties/{half-point,eight,gap-eight,why-three,primes}.py
      runs/which-k/check.py runs/unseen-sign/check.py)
tmp=$(mktemp -d)
for f in "${runs[@]}"; do
  ( if python3 -I "$f" 2>&1 | diff -q - "${f%.py}.txt" >/dev/null; then echo "SAME $f"; else echo "DIFF $f"; fi ) \
    > "$tmp/$(echo "$f" | tr / _)" &
done
wait
cat "$tmp"/* | sort -k2
echo "$(cat "$tmp"/* | grep -c '^SAME') of ${#runs[@]} reproduce"
rm -r "$tmp"
