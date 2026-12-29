#!/bin/bash
# two queues of screenshots; each line: file hash sets cams ms
cd /home/user/proposals/newparts
q1(){
node t3.js train.html C0 '{"town":"旅","time":"昼"}' station,xing0,panto,gap,endA,clockP,clockH,bus 6800
node t3.js train.html C1 '{"town":"旅","time":"昼"}' panto,gap,endA,endB,clockP,clockH,bus 6800
node t3.js train.html C1 '{"town":"旅","time":"昼"}' station 3000
node t3.js train.html C1 '{"town":"旅","time":"昼"}' station 11000
node t3.js train.html C1 '{"town":"旅","time":"夜"}' station,endA,endB,clockP 6800
node t3.js train.html C1 '{"town":"旅","time":"昼"}' xing0 25800
node t3.js train.html C2 '{"town":"旅","time":"夜"}' xing0 25800
node t3.js train.html C3 '{"town":"旅","time":"昼"}' xing0 25800
node t3.js train.html C3 '{"town":"旅","time":"昼"}' xing0 6800
node t3.js train.html C1 '{"town":"駅","time":"昼"}' station,xing0 25800
node t3.js train.html C0 '{"town":"旅","time":"夜"}' station,xing0 25800
echo done
}
q2(){
node t3.js fire.html B0 '{"town":"炎川","season":"夏"};{"town":"炎川","season":"冬"}' all,launch
node t3.js fire.html B2 '{"town":"炎川","season":"夏"};{"town":"炎川","season":"冬"}' all,launch,boat
node t3.js fire.html B3 '{"town":"炎川","season":"夏"}' all,boat
node t3.js fire.html B1 '{"town":"炎海","season":"夏"};{"town":"炎海","season":"冬"}' all,launch
node t3.js misc.html A0D0 '{"town":"寺","time":"夕方"};{"town":"寺","time":"夜"}' pagoda,pagodaF
node t3.js misc.html A1D0 '{"town":"寺","time":"夕方"};{"town":"寺","time":"夜"}' pagoda,pagodaF
node t3.js misc.html A2D0 '{"town":"寺","time":"夕方"};{"town":"寺","time":"夜"}' pagoda,pagodaF
node t3.js misc.html A3D0 '{"town":"寺","time":"夜"}' pagoda,pagodaF
node t3.js misc.html A0D0 '{"town":"山","time":"昼"};{"town":"花田","time":"昼"}' street,house
node t3.js misc.html A0D1 '{"town":"山","time":"昼"};{"town":"花田","time":"昼"}' street,house
node t3.js misc.html A0D2 '{"town":"山","time":"昼"};{"town":"花田","time":"昼"}' street,house
node t3.js misc.html A0D3 '{"town":"山","time":"昼"};{"town":"花田","time":"昼"}' street,house
echo done
}
q1 > /tmp/claude-0/s/053378638906/scratchpad/q1.log 2>&1 &
q2 > /tmp/claude-0/s/053378638906/scratchpad/q2.log 2>&1 &
wait
