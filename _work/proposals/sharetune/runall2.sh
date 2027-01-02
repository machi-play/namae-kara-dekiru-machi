cd /tmp/claude-0/s/639608065090/scratchpad/tune
run(){ NODE_PATH=$(npm root -g) node cap.js $1 "$2" $3 >> cap2.log 2>&1; }
( run tu '雲|2000-05-01' kumo; run tu '朝陽|2000-10-01|結衣|2000-09-01' asa; run tb '朝陽|2000-10-01|結衣|2000-09-01' asa; run tu '雪|2000-01-01' yuki ) &
( run tu '結愛|2000-07-01|陽翔|2000-05-01' yui; run tu '健|2000-05-01' ken; run tu '茜|2000-10-01|大翔|2000-09-01' yuu; run tb '茜|2000-10-01|大翔|2000-09-01' yuu ) &
( run tu '山田太郎左衛門|2000-07-01|鈴木花子姫|2000-05-01' yama; run tu '星夜|2000-08-01' yoru; run tb '星夜|2000-08-01' yoru; run tb '雪|2000-01-01' yuki ) &
wait; echo ALLDONE >> cap2.log
