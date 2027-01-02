#!/bin/bash
cd /home/user/proposals/trackends/work2
while [ ! -f fin.done ]; do sleep 5; done
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep .2; done
NODE_PATH=$(npm root -g) timeout 2000 node shot3.js j_old2.json > old2.log 2>&1
