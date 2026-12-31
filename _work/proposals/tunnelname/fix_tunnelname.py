#!/usr/bin/env python3
"""[tunnelname] one name for both mouths of a road tunnel, and the numbers in order.

Before: a mouth took the number of a mouth already built into the same hill cell, else the next number. Two mouths facing each other through a hill more
than one cell thick (奈岩 2000-05-14: the street's west mouth at plot 4,7 and its east mouth at 8,7, three hill cells between) were counted as two tunnels,
and a tunnel built between them took the number in between: 奈岩トンネル (west), 第二 (the north road), 第三 (the same street's east mouth).
Now a mouth takes the number of the mouth at the other end of its line: the road end beyond the unbroken run of hill cells (each more than .3 over this
road, as a portal needs) with a portal facing back; only a mouth with none built yet takes the next number. So the first tunnel has no number, the next
is 第二, then 第三, in the order the road ends are built (as before), and one tunnel has one name. (A one-cell bore, whose mouths share their hill cell,
is the same rule.)  The railway's tunnel keeps its own plain name. No random draw is touched.

usage: fix_tunnelname.py --src IN --check | -o OUT"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("parts=[],k=(()=>{const q=TUNP.findIndex(p=>p.n===n);return q<0?tunK++:TUNP[q].k})();",
  "parts=[],/* [tunnelname] the number of the mouth at the other end of this line through the hill (the road end beyond the unbroken run of hill cells, its portal facing back) if that is built, else the next */"
  "k=(()=>{let m=n;while(m&&m.t!=='road'&&!isW(m)&&topY(m)>ty+.3)m=C[m.i+a]?.[m.j+b];const q=TUNP.find(p=>p.c===m&&p.a===-a&&p.b===-b);return q?q.k:tunK++})();"),
]
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
