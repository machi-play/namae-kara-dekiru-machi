#!/bin/bash
# close-ups for image 335: v7 (before) and v8 (after), winter and spring, at each landmark's foot where its path meets its steps
cd /home/user/proposals/winterpath/v8; export NODE_PATH=$(npm root -g); P=/home/user/proposals/winterpath/winterpath.html
node cam.js $P $PWD/img 10 4.5,0.32,-0.53 0.6 .5 0.7 7,8 冬,春 tower
node cam.js $P $PWD/img 0 6,0.32,-0.03 0.6 .5 0.7 7,8 冬,春 temple
node cam.js $P $PWD/img 2 5.5,0.32,-0.53 0.6 .5 0.7 7,8 冬,春 castle
node cam.js $P $PWD/img 4 6,0.32,-0.03 0.6 .5 0.7 7,8 冬,春 clock
node cam.js $P $PWD/img 6 5.5,0.32,-0.53 0.6 .5 0.7 7,8 冬,春 fountain
node cam.js $P $PWD/img 3 -1.47,0.32,-1.5 0.6 .5 5.41 7,8 冬,春 onsen
node cam.js $P $PWD/img 5 -1.47,0.32,-2.5 0.6 .5 5.41 7,8 冬,春 library
node cam.js $P $PWD/img 8 -1.47,0.32,-2.5 0.6 .5 5.41 7,8 冬,春 park
node cam.js $P $PWD/img 11 -0.2,0.4,-3.85 1.6 .75 4.712 7,8 冬,春 zoo
echo done
