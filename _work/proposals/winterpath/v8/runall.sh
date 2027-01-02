#!/bin/bash
# final v8 checks: overlap/landing gate and path gate, winter and spring (two at a time)
cd /home/user/proposals/winterpath/v8; export NODE_PATH=$(npm root -g); D=$PWD
node stairs.js $D/i8.html 60 $D/s8w.json - 冬 > s8w.log 2>&1 &
node stairs.js $D/i8.html 60 $D/s8s.json - 春 > s8s.log 2>&1 &
wait
node ../v3/pgate.js $D/i8.html 60 $D/p8w.json - 冬 > p8w.log 2>&1 &
node ../v3/pgate.js $D/i7.html 60 $D/p7fw.json - 冬 > p7fw.log 2>&1 &
wait
node ../v3/pgate.js $D/i8.html 60 $D/p8s.json - 春 > p8s.log 2>&1 &
node ../v3/pgate.js $D/i7.html 60 $D/p7fs.json - 春 > p7fs.log 2>&1 &
wait
node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $D/app_v8.html 30 7 > gate_v8.log 2>&1
echo ALLDONE
