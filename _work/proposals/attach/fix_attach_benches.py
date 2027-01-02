#!/usr/bin/env python3
"""Benches whose back hovered over the seat (nothing joined it to the seat or the legs), found by detect_floating.js:
- the park's benches (landmark 公園): the two back posts began 12 mm over the legs and 8 mm behind the seat slats. The end legs now run back under the posts and the posts stand 2 mm inside them.
- the tower plaza's and the lookout park's benches: the back board began 6 mm over the seat. It now starts 2 mm inside the seat (its top stays where it was).
- the small park lots' bench (児童公園): the back board began 3 mm over the seat; now 2 mm inside it (top unchanged).
- the hospital garden's benches: the back began 1 mm over the seat and the legs came 1 mm out through the seat's top. The legs now end 1 mm under the seat's top, the back starts 2 mm inside the seat (top unchanged).
(The zoo's benches are fixed in zoosign/.)
usage: fix_attach_benches.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [
    ('pt(.016,.06,.05,PC.woodLeg,e*.095,0,.002);pt(.014,.07,.012,PC.wood,e*.095,.072,-.044)});',
     'pt(.016,.06,.078,PC.woodLeg,e*.095,0,-.012);pt(.014,.084,.012,PC.wood,e*.095,.058,-.044)});'),
    ("M(.2,.014,.055,'#b5824e',0,.05,0);M(.2,.04,.012,'#b5824e',0,.07,-.026);[-1,1].forEach(e=>M(.014,.05,.05,'#3a3d42',e*.08,0,0))};",
     "M(.2,.014,.055,'#b5824e',0,.05,0);M(.2,.048,.012,'#b5824e',0,.062,-.026);[-1,1].forEach(e=>M(.014,.05,.05,'#3a3d42',e*.08,0,0))};"),
    ('M(.2,.014,.055,wood,0,.05,0);M(.2,.04,.012,wood,0,.07,-.026);',
     'M(.2,.014,.055,wood,0,.05,0);M(.2,.048,.012,wood,0,.062,-.026);'),
    ("bx(.15,.04,.01,x-Math.cos(a)*.025,gy+.055,z-Math.sin(a)*.025,'#a47e54');",
     "bx(.15,.045,.01,x-Math.cos(a)*.025,gy+.05,z-Math.sin(a)*.025,'#a47e54');"),
    ("M(.2,.014,.055,'#b5824e',0,.055,0);M(.2,.04,.012,'#b5824e',0,.07,-.026);[-1,1].forEach(e=>M(.012,.05,.05,'#5b6066',e*.08,.02,0))};",
     "M(.2,.014,.055,'#b5824e',0,.055,0);M(.2,.043,.012,'#b5824e',0,.067,-.026);[-1,1].forEach(e=>M(.012,.048,.05,'#5b6066',e*.08,.02,0))};"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/tmp/claude-0/s/639608065090/scratchpad/build/ea.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = pathlib.Path(a.src).read_text(encoding='utf8')
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok: %d anchors, each exactly once' % len(EDITS)); sys.exit(0)
if not a.o:
    sys.exit('-o OUT needed')
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
