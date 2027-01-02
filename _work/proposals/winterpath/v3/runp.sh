#!/bin/bash
# path gate lanes: v3 winter (baseline geometry), v5/v6 winter and spring
cd /home/user/proposals/winterpath/v3; export NODE_PATH=$(npm root -g); D=/home/user/proposals/winterpath/v3
(node pgate.js $D/i3.html 60 $D/p3w.json - 冬 > p3w.log 2>&1; node pgate.js $D/i5.html 60 $D/p5s.json - 春 > p5s.log 2>&1) &
(node pgate.js $D/i5.html 60 $D/p5w.json - 冬 > p5w.log 2>&1; node pgate.js $D/i6.html 60 $D/p6w.json - 冬 > p6w.log 2>&1; node pgate.js $D/i6.html 60 $D/p6s.json - 春 > p6s.log 2>&1) &
wait
