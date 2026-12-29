cd /home/user/proposals/sunflower/roseedge/t
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
W=$PWD/../w; for x in cur:base e1a1:e1a1 e2a1:e2a1; do timeout 400 node shot.js $W/i_${x#*:}.html j_${x%%:*}.json o1; done 2>&1 | cut -c1-300
