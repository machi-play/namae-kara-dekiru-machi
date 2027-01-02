#!/usr/bin/env python3
"""[introspin] The demo town on the opening screen's card.
1. Its turn starts only once the town is drawn smoothly: the first frames after it is made are long (the graphics card
   takes in every shape and picture then), and a turn begun at once stood still and then jumped on. Now the turn waits,
   still, until three frames in a row have come within 1/20 s (or 1.5 s have passed, on a machine that never draws that fast), then eases in as before. Only a turn starting from rest
   waits; one under way is not stopped by a long frame.
2. It starts with an edge of the island toward the eye (not a corner). A town being made starts from the corner as before.
Usage: fix_introspin.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [
 ("let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0,lastT=0,spinK=0,spinV=0,held=false;",
  "let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0,lastT=0,spinK=0,spinV=0,held=false,calm=0,rest=0/* [introspin] while the turn rests: the frames in a row within 1/20 s, and the time waited */;"),
 ("spinK=controls.autoRotate?Math.min(1,spinK+dt/1.5):0;",
  "if(spinK||!controls.autoRotate)calm=rest=0;else{calm=dt>0&&dt<.05?calm+1:0;rest+=dt}spinK=controls.autoRotate?(spinK||calm>=3||rest>=1.5?Math.min(1,spinK+dt/1.5):0)/* [introspin] a turn starts once the frames come evenly (on a slow machine, after 1.5 s) */:0;"),
 ("function resetPose(cam,need){const az=Math.PI/4,",
  "function resetPose(cam,need){const az=R3.still?0/* [introspin] the demo town starts edge on */:Math.PI/4,"),
]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for old, new in E:
        if t.count(old) != 1: sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
        t = t.replace(old, new)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
