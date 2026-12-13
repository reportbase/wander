#!/bin/bash
# QPM: fetch query.adql in 50 slices (the archive returns at most 50,000 rows a query). Usage: fetch.sh OUTDIR
D=$1; Q=$(dirname "$0")/query.adql
for k in $(seq 0 49); do
  f=$D/slice$k.csv; [ -s $f ] && continue
  for try in 1 2 3; do
    curl -s -X POST "https://gea.esac.esa.int/tap-server/tap/sync" --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" \
      --data-urlencode "FORMAT=csv" --data-urlencode "QUERY=$(sed "s/SLICE/$k/" $Q)" -o $f.tmp && head -1 $f.tmp | grep -q source_id && mv $f.tmp $f && break
    sleep 5
  done
  echo "slice $k: $(($(wc -l < $f) - 1)) rows"
done
