#!/bin/bash
cd /home/user/proposals/merge49; export NODE_PATH=$(npm root -g)
W(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done; }
F=/home/user/proposals/merge49/$1
W; timeout 3000 node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $F 30 7 > gate_$1.txt 2>&1
echo "GATE EXIT $?" >> gate_$1.txt
W; timeout 900 node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js $F > dk_$1.txt 2>&1
echo "DK EXIT $?" >> dk_$1.txt
