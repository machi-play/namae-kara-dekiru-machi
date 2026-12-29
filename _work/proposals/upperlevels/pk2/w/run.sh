#!/bin/bash
# one browser at a time: wait before each launch
cd /home/user/proposals/upperlevels/pk2/w
W(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 2; done; }
export NODE_PATH=$(npm root -g)
W; node shot2.js sheetjobs.json v0.html:shots/v0 v1.html:shots/v1 v2.html:shots/v2 > shot.log 2>&1
W; node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js /home/user/proposals/upperlevels/pk2/w/v1.html 30 7 > gate1.log 2>&1
W; node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js /home/user/proposals/upperlevels/pk2/w/v2.html 30 7 > gate2.log 2>&1
for k in 0 1 2; do W; node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js /home/user/proposals/upperlevels/pk2/page/v$k.html > dk$k.log 2>&1; done
W; node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js /home/user/proposals/upperlevels/pk2/w/c2.html 30 7 > gatec2.log 2>&1
echo done
