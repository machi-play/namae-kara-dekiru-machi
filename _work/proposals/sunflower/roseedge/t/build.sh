cd /home/user/proposals/sunflower/roseedge/w
python3 ../../fix_rose.py --variant 3 -o base.html >/dev/null
for e in 1 2; do python3 ../fix_roseedge.py --variant $e --src base.html -o e$e.html >/dev/null; for a in 1 2; do python3 ../fix_rosearch.py --variant $a --src e$e.html -o e${e}a$a.html >/dev/null; done; done
cd ../../work; for f in base e1a1 e1a2 e2a1 e2a2; do node -e "require('./instr2.js')('../roseedge/w/$f.html','../roseedge/w/i_$f.html')"; done
cd ../roseedge/w; for n in 1 2 3; do for f in e1a2 e2a1; do sed "s/rose:{area:4,/rose:{area:$n,/" i_$f.html > i_${f}_n$n.html; done; done
python3 ../t/mkpage.py
