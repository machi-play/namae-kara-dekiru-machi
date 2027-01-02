#!/usr/bin/env python3
"""[standroof] The apple orchard's stand (直売所): its walls end flat at .15 while the tin roof slopes over them
(its underside from .134 at the low eave to .182 at the high one, over the walls from .142 to .174), so at the high
side an open wedge up to 24 mm showed between the wall's top and the roof, with the sky through it.
Now a block of the walls' timber, sloped as the roof and lying against its underside, closes the wedge: it stands
1 mm inside the walls' faces all round and sinks into the wall box below.
Usage: fix_standroof.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "put(new THREE.BoxGeometry(.4,.014,.3).rotateX(-.16).rotateY(RYA).translate(hx+ox*.15,GY+.165,hz+oz*.15),'#8a4b3a');"
B = A + "/* [standroof] the walls go up to the sloping roof */put(new THREE.BoxGeometry(.338,.05,.198).translate(0,-.032,.0146).rotateX(-.16).rotateY(RYA).translate(hx+ox*.15,GY+.165,hz+oz*.15),'#a9784a');"
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
