#!/usr/bin/env python3
"""The lake's pier: its planks lay on nothing (posts only every 16 cm, no beam; the planks at the shore 4 mm over the ground), and the last plank lay inside the head platform with its top in the platform's top (two colours in one plane: it flickered).
Two stringer beams now run under the planks on the two rows of posts, from the shore to under the head platform: their tops 2 mm inside the planks' and the platform's undersides (no shared face), the posts' heads inside the beams.
A plank now stops at the platform's edge; a stub shorter than 12 mm is left out.
usage: fix_attach_jetty.py --check [--src IN] | --src IN -o OUT"""
import argparse, pathlib, sys
EDITS = [("for(let s=.02;s<len;s+=.045)box(.036,.018,.11,rx+ux*s,dy,rz+uz*s,s/.045%2<1?'#b08a5e':'#a47e54',{},ry);", "for(let s=.02;s<len;s+=.045){/* a plank stops at the head platform's edge (a stub under 12 mm is left out): none lies in the platform */const b=Math.min(s+.018,len-.02),m=(s-.018+b)/2;if(b-s>-.006)box(b-s+.018,.018,.11,rx+ux*m,dy,rz+uz*m,s/.045%2<1?'#b08a5e':'#a47e54',{},ry)}[-1,1].forEach(e=>box(len+.16,.013,.014,rx+ux*(len+.16)/2-uz*e*.05,dy-.011,rz+uz*(len+.16)/2+ux*e*.05,'#6b4f36',{},ry));")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/home/user/namae-kara-dekiru-machi/index.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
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
