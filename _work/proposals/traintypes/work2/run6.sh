#!/bin/bash
cd /home/user/proposals/traintypes/work2

W(){ while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done; }
export NODE_PATH=$(npm root -g)
W; timeout 3000 node shots.js ../page2/v5.html jobs_vid.json out_vid > vid.log 2>&1
echo done > run6.done
