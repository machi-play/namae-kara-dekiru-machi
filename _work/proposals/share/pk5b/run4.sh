#!/bin/bash
cd /home/user/proposals/share/pk5b
while ! grep -q '^done' shots/run3.log; do sleep 10; done
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 5; done
date; NODE_PATH=$(npm root -g) timeout 5400 node cap.js jobs_main2.json > shots/cap4.log 2>&1; date; echo done
