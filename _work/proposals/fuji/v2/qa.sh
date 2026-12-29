#!/bin/sh
# QA of fix_fuji_v2: geometry dumps of 20 藤 towns (main and patched), coplanar/penetration of the 藤 parts, then the gates. One job at a time.
W=/home/user/proposals/fuji/work; V=/home/user/proposals/fuji/v2; S=/tmp/claude-0/s/053378638906/scratchpad/fjv2; G=/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js
cd /tmp/claude-0/s/053378638906/scratchpad/t3
for k in orig patched; do
  src=$V/index_orig.html; [ $k = patched ] && src=$V/patched.html
  node $W/inst5.js $src $S/${k}_inst.html || exit 1
  rm -rf $S/dump_$k; timeout 3000 nice node $W/tools/dump.js $S/${k}_inst.html $W/cjobs20.json $S/dump_$k > $S/dump_$k.log 2>&1
  timeout 3000 nice node $W/tools/fjcop5.js $S/dump_$k $S/cop_$k.json > $S/cop_$k.log 2>&1; echo cop $k
done
rm -f $S/gatefj.json; timeout 3000 nice node $W/tools/gate.js $S/patched_inst.html $W/cjobs20.json $S/gatefj.json > $S/gatefj.log 2>&1; echo gatefj
while pgrep -f "^node /tmp/.*gate.js" >/dev/null; do sleep 30; done
cp $V/patched.html $S/gsky.html; NODE_PATH=$(npm root -g) timeout 4000 node $G $S/gsky.html 30 7 > $S/gate_sky.log 2>&1; echo sky
echo QADONE
