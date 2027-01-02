#!/usr/bin/env python3
"""The windmill's battens end inside the sail (review: 「はみ出てて気になる」): they ran .01 past the cloth's outer edge; now they stop .008 short of it. At the spar they are as they were.
  python3 fix_millbatten.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
x = "new THREE.BoxGeometry(.26,.018,.03).translate(.15,.3+m*.2,.03)"
if t.count(x) != 1: sys.exit('anchor x%d' % t.count(x))
t = t.replace(x, "new THREE.BoxGeometry(.242,.018,.03).translate(.141,.3+m*.2,.03)")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
