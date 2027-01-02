cd /home/user/proposals/sunflower/roseedge/t
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
W=$PWD/../w; rm -f o4/vid_*; for x in base e1a1 e2a1; do timeout 1500 node shot.js $W/i_$x.html j4_$x.json o4; done 2>&1 | cut -c1-300
timeout 900 node scan.js $W/i_e1a2.html '薔薇|2000-05-01,ばら|2000-05-01,野薔薇|2000-05-01,薔薇子|2000-05-01,薔薇|1995-03-10' 2>&1 | cut -c1-300
timeout 900 node scan.js $W/i_e2a1.html '薔薇|2000-05-01,ばら|2000-05-01,野薔薇|2000-05-01' 2>&1 | cut -c1-300
for n in 1 2 3; do timeout 900 node scan.js $W/i_e1a2_n$n.html '薔薇|2000-05-01,ばら|2000-05-01,野薔薇|2000-05-01' 2>&1 | cut -c1-300; done
