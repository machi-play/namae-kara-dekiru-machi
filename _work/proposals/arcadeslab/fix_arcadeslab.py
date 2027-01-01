#!/usr/bin/env python3
"""[arcadeslab] The shopping arcade's four gate posts (foot r .03 at z +-.95) reach z .98, but the plot's slab ended
at .96: a third of each foot hung 3 cm above the ground. Moving the gate in would put its red balls into the corner
shops' eaves, so the slab (and the lane's paving drawn on it) is made longer along the lane instead: 1.98 (edge .99,
1 cm past the feet, still inside the cell's 1.0). Its width is unchanged.
Usage: fix_arcadeslab.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("B(1.92,.03,1.92,'#ece4d6',0,0,0,{},false);",
      "/* [arcadeslab] the slab runs 1 cm past the gate posts' feet at both ends */B(1.92,.03,1.98,'#ece4d6',0,0,0,{},false);"),
     ("tx.repeat.set(2,7);const pl=new THREE.Mesh(new THREE.PlaneGeometry(LW*2,1.92)", "tx.repeat.set(2,7);const pl=new THREE.Mesh(new THREE.PlaneGeometry(LW*2,1.98)")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
