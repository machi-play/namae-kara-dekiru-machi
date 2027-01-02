#!/bin/bash
# merge49: apply chain.txt in order, from merge48 (main); each step --check first, then write steps/sNN_name.html; log md5 per step
cd /home/user/proposals/merge49
cp /home/user/name-town/index.html m0.html
IN=m0.html; : > chain.log
echo "base m0.html $(md5sum m0.html|cut -c1-32) (merge48 main)" >> chain.log
n=0
while read -r name script args; do
  [ -z "$name" ] && continue; n=$((n+1)); OUT=$(printf 'steps/s%02d_%s.html' $n $name)
  if ! c=$(python3 $script $args --check --src $IN 2>&1); then echo "CHECK FAIL $name: $c" | tail -3 >> chain.log; echo "FAIL at $name"; tail -3 chain.log; exit 1; fi
  if ! w=$(python3 $script $args --src $IN -o $OUT 2>&1); then echo "WRITE FAIL $name: $w" | tail -3 >> chain.log; echo "FAIL at $name"; exit 1; fi
  echo "OK $name -> $OUT $(md5sum $OUT|cut -c1-32)" >> chain.log; IN=$OUT
done < chain.txt
cp $IN index.html; echo "final index.html $(md5sum index.html|cut -c1-32)" >> chain.log
