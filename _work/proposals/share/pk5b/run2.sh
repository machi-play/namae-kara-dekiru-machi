#!/bin/bash
cd /home/user/proposals/share/pk5b
W(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 5; done; }
export NODE_PATH=$(npm root -g)
W; date; timeout 5400 node cap.js jobs.json > shots/cap2.log 2>&1; date
W; timeout 3600 node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js /home/user/proposals/share/pk5b/work/vNew.html 30 7 > work/gate.txt 2>&1
W; timeout 600 node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js /home/user/proposals/share/pk5b/page/vNew.html > work/dk.txt 2>&1
date; echo done
