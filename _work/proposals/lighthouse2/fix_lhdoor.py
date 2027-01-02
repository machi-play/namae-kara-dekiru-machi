#!/usr/bin/env python3
"""The lighthouse's door (review: 「取っての位置が高いのと少し不自然かも」). The one handle hung at .55 of the height, out in the middle of the right leaf.
Now each leaf has its own slim pull, side by side at the split, at .43 of the height (about a metre on a door for people), and two iron straps cross each leaf.
  python3 fix_lhdoor.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
x = "B(.008,.022,.008,.025,doorO+.014,.085,'#c9a650',{metalness:.6,roughness:.3});"
if t.count(x) != 1: sys.exit('anchor x%d' % t.count(x))
t = t.replace(x, "/* each leaf: two iron straps, and its own pull at the split, at a person's hand */[-1,1].forEach(s=>{[.028,.112].forEach(v=>B(.04,.007,.004,s*.031,doorO+.0115,v,'#3a2c26'));B(.005,.024,.007,s*.011,doorO+.0145,.063,'#d0ab52',{metalness:.2,roughness:.4})});")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
