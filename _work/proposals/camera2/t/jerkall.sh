#!/bin/bash
# runs the jerk sweep for the listed "phone:variant:town" jobs, one after another, into jerk_results.txt
cd /home/user/proposals/camera2/t; export NODE_PATH=$(npm root -g)
for j in "$@"; do IFS=: read ph v tw <<<"$j"; timeout 1500 node jerk.js $ph v$v $tw 2>&1 | grep -a "^desk\|^phone\|Error" | head -3 >> jerk_results.txt || echo "fail $j" >> jerk_results.txt; done
echo ALLDONE "$@" >> jerk_results.txt
