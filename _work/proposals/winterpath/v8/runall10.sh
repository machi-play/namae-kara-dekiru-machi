#!/bin/bash
# v9 (castle lawn level), v10, v11 (onsen entrance): overlap gate and path gate, winter and spring, two at a time; app gate at 30 towns
cd /home/user/proposals/winterpath/v8; export NODE_PATH=$(npm root -g); D=$PWD
for v in 9 11 10; do
  node stairs.js $D/i$v.html 60 $D/s${v}w.json - 冬 > s${v}w.log 2>&1 &
  node stairs.js $D/i$v.html 60 $D/s${v}s.json - 春 > s${v}s.log 2>&1 &
  wait
  node ../v3/pgate.js $D/i$v.html 60 $D/p${v}w.json - 冬 > p${v}w.log 2>&1 &
  node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $D/app_v$v.html 30 7 > gate_v$v.log 2>&1 &
  wait
done
echo ALLDONE
