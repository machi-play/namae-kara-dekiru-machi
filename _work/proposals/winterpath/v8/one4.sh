#!/bin/bash
# one4.sh town x,y,z d el az tag : v7/v8 x winter/spring, each in its own page load
cd /home/user/proposals/winterpath/v8; export NODE_PATH=$(npm root -g); P=/home/user/proposals/winterpath/winterpath.html
for s in 冬 春; do for v in 7 8; do node cam.js $P $PWD/img $1 $2 $3 $4 $5 $v $s $6 | grep -v "errors 0"; done; done
