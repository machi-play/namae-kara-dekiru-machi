cd /home/user/proposals/sunflower/roseedge/t
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
W=$PWD/../w; for x in e1a1 e2a1 e1a2_n1 e1a2_n2 e1a2_n3 e1a2 e2a1_n1 e2a1_n3; do timeout 900 node shot.js $W/i_$x.html j5_$x.json o5; done 2>&1 | cut -c1-300
P=/home/user/proposals/sunflower/roseedge/page
for v in v1 v2 v3; do echo GATE $v; NODE_PATH=$(npm root -g) timeout 3000 node /tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/gate.js $P/$v.html 30 7 2>&1 | tail -4; rm -f $P/${v}_gate.html; done
for v in v0 v1 v2 v3; do echo DK $v; NODE_PATH=$(npm root -g) timeout 300 node /tmp/claude-0/s/053378638906/scratchpad/dm/dkchk.js $P/$v.html 2>&1 | tail -2; done
