#!/bin/bash
# On the instance: one screen of status (aws.sh status runs it over ssh).
H=$HOME/hit; . $H/env
echo "up $(uptime -p | sed 's/up //'); load $(cut -d' ' -f1-3 /proc/loadavg); $(nproc) cpus;" \
     "memory free $(awk '/MemAvailable/{printf "%.0f", $2/1048576}' /proc/meminfo) of $(free -g | awk '/Mem/{print $2}') GB;" \
     "disk free $(df -h --output=avail $HOME | tail -1 | tr -d ' ')"
systemctl is-active --quiet hitscan && echo "queue: running" || echo "queue: not running"
[ -e $H/state/queue.finished ] && echo "queue: FINISHED"
for q in $QUEUE; do
  n=${q%%:*}; st=waiting
  [ -e $H/logs/scan6_$n.log ] && st=running
  [ -e $H/state/$n.failed ] && st=FAILED
  [ -e $H/state/$n.done ] && st=done
  pid=$(pgrep -f "scan_fas[t].py 6 $n $n" | tail -1)
  rss=""; [ -n "$pid" ] && rss=" rss $(awk '/VmRSS/{printf "%.1f GB", $2/1048576}' /proc/$pid/status)"
  ck=$(ls -s --block-size=G $H/ckpt/hit_*_$n.ckpt 2>/dev/null | awk '{s+=$1} END{if (s) printf " ckpt %d GB", s}')
  echo "degree $n: $st (tries $(cat $H/state/$n.tries 2>/dev/null || echo 0))$rss$ck"
  [ $st = running ] && grep -E "^\s+\[Sq\^[0-9]+, |^\s+Sq\^[0-9]+: |^P_[0-9]|resumed|checkpoint|^===" $H/logs/scan6_$n.log | tail -2 | cut -c1-170 | sed 's/^/    /'
  [ $st = done ] && { grep -h "NONZERO\|zero in the domain\|ONTO\|not onto" $H/results/pair_$n.txt 2>/dev/null | cut -c1-200 | sed 's/^/    /'; }
done
tail -3 $H/queue.log 2>/dev/null
