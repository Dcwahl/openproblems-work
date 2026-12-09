#!/bin/bash
# On the instance (hitscan.service, started at every boot): runs every N:M of $QUEUE through job.sh, $JOBS at a time.
# N = the degree to scan; M = the degree whose kernel classes are squared into N (sq0_pair.py 6 M), or - for none.
# Finished degrees are skipped, unfinished ones resume from their checkpoints, so a stop/start (spot interruption,
# resize) just continues. When everything is done the instance stops itself (AUTO_STOP=1) and the queue does not run
# again on later boots (state/queue.finished), so the instance can be started to fetch the results.
set -u
H=$HOME/hit; R=$HOME/openproblems/hit-problem
log() { echo "$(date -u +%FT%TZ) $*" >> $H/queue.log; }
[ -e $H/state/queue.finished ] && { log "boot: queue already finished, nothing to do"; exit 0; }
rm -f $H/state/stopping
[ "$THREADS" = auto ] && THREADS=$(( $(nproc) / JOBS )); export THREADS   # auto: follows the machine after a resize
log "start: queue [$QUEUE], $JOBS at a time, $THREADS threads each, $(nproc) cpus, $(free -g | awk '/Mem/{print $2}') GB"
printf '%s\n' $QUEUE | xargs -P "$JOBS" -I{} "$R/cloud/job.sh" {}
[ -e $H/state/stopping ] && { log "the machine is shutting down; the queue resumes at the next boot"; exit 0; }
left=""; failed=""
for q in $QUEUE; do n=${q%%:*}; [ -e $H/state/$n.done ] || left="$left $n"; [ -e $H/state/$n.failed ] && failed="$failed $n"; done
if [ -z "$left" ]; then
  touch $H/state/queue.finished; log "finished: results in $H/results"
  [ "${AUTO_STOP:-1}" = 1 ] && { log "stopping the instance in 15 minutes"; sudo shutdown -h +15; }
else
  log "ended with degrees not done:$left (failed:$failed); see logs/"
  [ -n "$failed" ] && [ "${AUTO_STOP:-1}" = 1 ] && { touch $H/state/queue.finished; log "stopping the instance in 30 minutes"; sudo shutdown -h +30; }
fi

exit 0
