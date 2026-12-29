cd /home/user/proposals/sunflower/roseedge/t
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
W=$PWD/../w; for x in e1a1 e1a2 e2a1; do timeout 500 node shot.js $W/i_$x.html j2_$x.json o2; done 2>&1 | cut -c1-300
