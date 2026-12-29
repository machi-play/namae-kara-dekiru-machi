#!/bin/bash
# v9 checks: overlap/landing gate and path gate (coplanar, floating), winter and spring (two at a time), and the app gate
cd /home/user/proposals/winterpath/v8; export NODE_PATH=$(npm root -g); D=$PWD
node stairs.js $D/i9.html 60 $D/s9w.json - 冬 > s9w.log 2>&1 &
node stairs.js $D/i9.html 60 $D/s9s.json - 春 > s9s.log 2>&1 &
wait
node ../v3/pgate.js $D/i9.html 60 $D/p9w.json - 冬 > p9w.log 2>&1 &
node ../v3/pgate.js $D/i9.html 60 $D/p9s.json - 春 > p9s.log 2>&1 &
wait
node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $D/app_v9.html 30 7 > gate_v9.log 2>&1
echo ALLDONE
