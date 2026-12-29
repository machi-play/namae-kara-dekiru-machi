#!/bin/bash
cd /home/user/proposals/trackends/work2
export NODE_PATH=$(npm root -g)
w(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep .2; done; }
w; timeout 5000 node shot3.js j_fin.json > fin.log 2>&1
for v in 1 2; do w; timeout 4000 node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js /home/user/proposals/trackends/work2/gv$v.html 30 7 > gate_v$v.log 2>&1; done
for v in 0 1 2; do w; timeout 300 node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js /home/user/proposals/trackends/page/v$v.html > dk_v$v.log 2>&1; cp /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.png dk_v$v.png; done
echo done > fin.done
