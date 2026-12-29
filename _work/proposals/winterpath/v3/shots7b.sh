#!/bin/bash
# 316 sheet: v7 close views again (winter stones darker) and the wider view (cam wide) per landmark
cd /home/user/proposals/winterpath/v3; export NODE_PATH=$(npm root -g); H=/home/user/proposals/winterpath/winterpath.html; O=/home/user/proposals/winterpath/v3/img7
node shots.js $H $O 0,2,3,4,8,9 7 冬,春 path > shots7.log 2>&1
node shots.js $H $O 0,2,3,4,8,9 7 冬,春 wide > shots7a.log 2>&1
