#!/bin/bash
# runsim.sh TAG LRV LRT TIME FXF towns laps : one wlog run into work/sim_TAG.log
cd /home/user/proposals/later_rail/work
LRV=$2 LRT=$3 TIME=$4 FXF=$5 node ../tools/wlog.js $PWD/sim_i.html $6 $7 > sim_$1.log 2>&1
