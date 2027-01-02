#!/bin/bash
cd /home/user/proposals/trackends/work2
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep .2; done
NODE_PATH=$(npm root -g) timeout 6000 node shot3.js j_all.json > all.log 2>&1
