#!/bin/bash
# On the instance: one queue entry N:M (see queue.sh). Scans degree N with checkpoints; up to 3 tries, a retry runs
# alone (holding solo.lock exclusively) in case the previous try was killed for lack of memory. Then the pairing of the
# squares of the degree-M kernel classes with the degree-N invariants (results/pair_N.txt).
set -u
q=$1; N=${q%%:*}; M=${q##*:}; [ "$M" = "$q" ] && M=-
H=$HOME/hit; R=$HOME/openproblems/hit-problem; S=$H/state; L=$H/logs
[ -e $S/$N.done ] || [ -e $S/$N.failed ] && exit 0
cd $R
export HIT_THREADS=$THREADS HIT_PROGRESS=${PROGRESS:-600} HIT_BUDGET_MB=$BUDGET_MB HIT_CKPT=$H/ckpt HIT_CKPT_EVERY=$CKPT_EVERY
stamp() { echo "=== $* $(date -u +%FT%TZ)" >> $L/scan6_$N.log; }
if [ "$M" != - ] && [ ! -e fast/inv/6_${M}_f.json ]; then        # the degree-M domain: minutes
  HIT_CKPT= python3 fast/scan_fast.py 6 $M $M noext >> $L/domain_$M.log 2>&1 && python3 fast/transfer_fast.py 6 $M domain >> $L/domain_$M.log 2>&1
fi
while :; do
  tries=$(cat $S/$N.tries 2>/dev/null || echo 0)
  mode=-s; [ "$tries" -gt 0 ] && mode=-x
  stamp "try $((tries + 1)) on $(nproc) cpus, $(free -g | awk '/Mem/{print $2}') GB, $HIT_THREADS threads, lock $mode"
  flock $mode $H/solo.lock python3 fast/scan_fast.py 6 $N $N noext log >> $L/scan6_$N.log 2>&1
  rc=$?
  stamp "exit $rc"
  [ $rc = 0 ] && [ -e fast/inv/6_$N.json ] && break
  if [ $rc = 143 ] || [ $rc = 130 ]; then touch $S/stopping; exit 1; fi   # SIGTERM/SIGINT: the machine is stopping
  tries=$((tries + 1)); echo $tries > $S/$N.tries
  [ $tries -ge 3 ] && { touch $S/$N.failed; exit 1; }
  sleep 60
done
cp fast/inv/6_$N.json $H/results/
grep "\"n\": $N," fast/results/scan_6.jsonl | tail -1 > $H/results/scan_$N.json
if [ "$M" != - ]; then
  cp fast/inv/6_${M}_f.json $H/results/ 2>/dev/null
  python3 fast/sq0_pair.py 6 $M > $H/results/pair_$N.txt 2>&1
fi
touch $S/$N.done
