#!/bin/sh
# film the bridge show of each variant (6 frames across it), current main
P=/home/user/proposals/bridge3/pk; W=/home/user/proposals/bridge3/work
/tmp/claude-0/s/053378638906/scratchpad/fg/waitc.sh
for vt in "5 [0.2,0.8,1.5,2.2,2.8,3.4]" "6 [0.1,0.5,0.9,1.3,1.7,2.3]" "7 [0.2,0.9,1.6,2.3,3.0,3.8]" "8 [0.0,0.4,0.7,0.85,1.0,1.5]"; do set -- $vt
  CROP=420 DSF=2 TS="$2" NODE_PATH=$(npm root -g) timeout 2400 node $W/film.js $P/b$1.html $P/f t$1 陽翔 5 結愛 8 2>&1 | grep -v "t+"; rm -f $P/b$1_h.html; done
