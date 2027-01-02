#!/bin/bash
cd /home/user/proposals/trackends/work2
while pgrep -f "run_b1.sh" >/dev/null; do sleep 3; done
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 2; done
NODE_PATH=$(npm root -g) timeout 2400 node shot3.js j_e0.json > e0.log 2>&1
