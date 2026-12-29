cd /home/user/proposals/sunflower/roseedge/t
while pgrep -f '[h]eadless_shell|[c]hrome-linux' >/dev/null; do sleep 1; done
W=$PWD/../w
timeout 900 node scan.js $W/i_e1a1.html '冬薔薇|2000-01-15,雪薔薇|2000-01-15,薔薇|2000-01-15,冬ばら|2000-01-15' 2>&1 | cut -c1-300
for x in base e1a1 e1a2 e2a1 e1a2_n1 e1a2_n2 e1a2_n3 e2a1_n1 e2a1_n2 e2a1_n3; do f=$x; [ -f $W/i_$x.html ] || f=${x%_*}; timeout 1500 node shot.js $W/i_$x.html j3_$x.json o3; done 2>&1 | cut -c1-300
timeout 600 node shot.js $W/i_e1a2.html j3_e1a2_nb.json o3 2>&1 | cut -c1-300
