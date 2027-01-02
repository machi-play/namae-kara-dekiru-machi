#!/usr/bin/env python3
"""「まちを送る」: no snow flake lies on the moon, the Big Dipper, the comet or the shooting star (fireworks: see fix_sharefire.py, which adds its shells
to the same list; the first star: fix_firststar.py). Flakes that would are left out, the others stay where they are. Apply after fix_sharesky.py.
usage: fix_snowsky.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "inb(x,y,r+4)||sn.some("
B = ("inb(x,y,r+4)||/* [snowsky] nor on the moon, the Dipper, the comet, the shooting star */moon&&Math.hypot(x-(dip?104:W-104),y-306)<66+r||"
     "[...sq,...(ss.length?[ss]:[])].some(([a,b,e,f])=>x>a-r-10&&x<e+r+10&&y>b-r-10&&y<f+r+10)||sn.some(")
p = argparse.ArgumentParser()
p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if t.count(A) != 1:
    sys.exit('anchor x%d' % t.count(A))
if a.check:
    print('ok'); sys.exit(0)
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('need -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(t.replace(A, B)); print('wrote', a.o)
