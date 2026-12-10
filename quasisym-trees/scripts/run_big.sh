#!/bin/sh
# The large runs behind results/ (Apple M2, 6 processes). Usage: sh run_big.sh free 16   or   sh run_big.sh rooted 15
# free n: records ~ 32 bytes x (number of tree posets); rooted n: ~16 bytes x (number of classes). Needs that much disk,
# plus half again for mergeB's buckets; mergeB needs ~2 GB of RAM at free n = 16.
set -e; mode=$1; n=$2; cd "$(dirname "$0")"; PY=${PYTHON:-python3}   # needs numpy
cc -O3 -o kp2 kp2.c
if [ "$mode" = free ]; then $PY -I gentrees.py $n _t$n.txt; ms="$((n-1)) $n"; names="ps_n-1 ps_n"; K=2
else $PY -I rootedtrees.py $n _t$n.txt; ms=""; names=""; K=0; fi
for c in 0 1 2 3 4 5; do ./kp2 $mode _t$n.txt $n $c 6 _r${n}_$c.bin $ms & done; wait
$PY -I mergeB.py $mode $n $K "_r${n}_*.bin" $names
rm -f _r${n}_*.bin _t$n.txt
