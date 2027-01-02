#!/bin/bash
# re-shoot after the bench move (train) and the 15:56 misc rebuild
cd /home/user/proposals/newparts
q1(){
node t3.js train.html C0 '{"town":"旅","time":"昼"}' station,xing0,panto,gap,endA,clockP,clockH,bus 6800
node t3.js train.html C1 '{"town":"旅","time":"昼"}' station,panto,gap,endA,endB,clockP,clockH,bus 6800
node t3.js train.html C1 '{"town":"旅","time":"昼"}' station 3000
node t3.js train.html C1 '{"town":"旅","time":"昼"}' station 11000
node t3.js train.html C1 '{"town":"旅","time":"夜"}' station,endA,endB,clockP 6800
node t5.js train.html C1 旅 昼 xing0
node t5.js train.html C2 旅 夜 xing0
node t3.js train.html C3 '{"town":"旅","time":"昼"}' xing0 25800
node t3.js train.html C3 '{"town":"旅","time":"昼"}' xing0 6800
node t3.js train.html C1 '{"town":"駅","time":"昼"}' station,xing0 25800
node t3.js train.html C0 '{"town":"旅","time":"夜"}' station,xing0 25800
echo done
}
q2(){
for v in D0 D1 D2 D3; do node t3.js misc.html A0$v '{"town":"山","time":"昼"};{"town":"花田","time":"昼"}' street,house,roof; done
echo done
}
S=/tmp/claude-0/s/053378638906/scratchpad
q1 > $S/q8.log 2>&1 &
q2 > $S/q9.log 2>&1 &
wait
