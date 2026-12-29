#!/bin/bash
# cmp.mp4: 現在 | 案1 | 案2, the whole run above and the leading car close up below, at real speed (25 fps), from rec.js's frames in $1/v0..v2
F=$1;O=/home/user/proposals/trainrun/cmp.mp4;FT=/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf
L=("現在" "案1 ふつうの電車らしく" "案2 案1＋ゆれ")
in=();fc=""
for k in 0 1 2; do in+=(-framerate 25 -i $F/v$k/w%04d.png -framerate 25 -i $F/v$k/c%04d.png)
 fc+="[$((2*k))][$((2*k+1))]vstack,pad=640:770:0:50:white,drawtext=fontfile=$FT:text='${L[$k]}':fontsize=28:fontcolor=black:x=(w-tw)/2:y=12,drawbox=x=0:y=0:w=4:h=ih:color=white:t=fill[c$k];"; done
fc+="[c0][c1][c2]hstack=3,drawtext=fontfile=$FT:text='全体':fontsize=20:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=6:x=10:y=60,drawtext=fontfile=$FT:text='先頭の車両（とまる所）':fontsize=20:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=6:x=10:y=420,format=yuv420p"
ffmpeg -loglevel error -y "${in[@]}" -filter_complex "$fc" -c:v libx264 -crf 20 -preset slow $O && echo wrote $O
