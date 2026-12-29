#!/bin/bash
# tools/cop.sh v : dump the temple towns for variant v and list coplanar pairs touching the temple's lines
cd /home/user/proposals/templeflicker/work2; export NODE_PATH=$(npm root -g); v=$1
T=/tmp/claude-0/s/053378638906/scratchpad/pen_all/tools;Q=/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools
rm -rf cop$v cp$v.json; node $T/dump.js jobs6.json $PWD/cop$v $PWD/v${v}_inst.html > dump$v.log 2>&1
s=$(grep -n "else if(k==='temple')" v${v}_inst.html | cut -d: -f1); e=$(grep -n "else if(k==='station')" v${v}_inst.html | cut -d: -f1)
node $Q/copan.js cop$v $(seq -s, $s $((e-1))) cp$v.json
