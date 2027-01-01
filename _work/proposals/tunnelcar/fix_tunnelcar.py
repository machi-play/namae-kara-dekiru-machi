#!/usr/bin/env python3
"""[tunnelcar] A car far from any tunnel could turn black (after tunnelfade): the shader mixes a car
toward the dead end's wall colour by uTc.a wherever the car lies deeper than the last portal's end
along that portal's axis, and uTc kept its last value (or its initial alpha of 1) once the car had
left. Now uTc's alpha starts at 0 and is set to 0 whenever no portal is near.
Usage: fix_tunnelcar.py --src IN (--check | -o OUT)"""
import argparse, os, sys
R = [("uTc:{value:new THREE.Vector4()}", "uTc:{value:new THREE.Vector4(0,0,0,0)/* [tunnelcar] no end-wall tint until a portal sets it */}"),
     ("if(!best){U.uTn.value=0;", "if(!best){U.uTn.value=0;U.uTc.value.w=0;/* [tunnelcar] */")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for k, _ in R:
        if t.count(k) != 1: sys.exit('anchor x%d: %s' % (t.count(k), k[:40]))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    for k, v in R: t = t.replace(k, v)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
