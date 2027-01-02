#!/bin/bash
cd /home/user/proposals/merge48; export NODE_PATH=$(npm root -g)
W(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done; }
F=/home/user/proposals/merge48/$1
W; timeout 3000 node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $F 30 7 > gate_$1.txt 2>&1
W; timeout 900 node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js $F > dk_$1.txt 2>&1
echo DONE >> gate_$1.txt
W; cd /tmp/claude-0/s/053378638906/scratchpad/m48 && timeout 1200 node /tmp/claude-0/s/053378638906/scratchpad/fg/pshot.js farm.json shots > farm.log 2>&1
echo SHOTS >> /home/user/proposals/merge48/gate_$1.txt
