#!/bin/bash
cd /home/user/proposals/trackends/work2
while pgrep -f "run_e1.sh" >/dev/null; do sleep 3; done
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
NODE_PATH=$(npm root -g) timeout 5400 node shot3.js j_main.json > main.log 2>&1
