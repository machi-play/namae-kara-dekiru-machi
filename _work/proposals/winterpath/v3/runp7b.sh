#!/bin/bash
# v7 path gate (64 towns), winter and spring in parallel; the path meshes marked wp in the instrumented copy
cd /home/user/proposals/winterpath/v3; export NODE_PATH=$(npm root -g); D=/home/user/proposals/winterpath/v3
node pgate.js $D/i7.html 60 $D/p7w.json - 冬 > p7w.log 2>&1 &
node pgate.js $D/i7.html 60 $D/p7s.json - 春 > p7s.log 2>&1 &
wait
node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $D/app_v7.html 30 7 > gate_v7.log 2>&1
