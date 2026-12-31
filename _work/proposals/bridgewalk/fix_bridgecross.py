#!/usr/bin/env python3
"""[bridgecross] 「歩く人も橋をわたるようにして」 (apply after fix_bridgewalk.py, which gives the bridge a footway on the pavements' line): the walkers' pavement runs were laid on
street cells only, so everyone turned round at a bridge's end. Now each bridge cell carries a pavement run along both footways, on the streets' own line (.41 from the road's
axis), in four pieces of a quarter cell; each piece's level is the footway's top at its lower end, so the walk follows the footway over the crest (the top rises with the deck:
.335 at the banks, .375 at the middle of a two-cell bridge). A walker coming to a bridge's end walks on over it and on along the street beyond; the bank's end of a pavement is
a middle of a run now, not a dead end. On the footway a walker keeps 3.2 cm (3.5) clear of things to its side, so two can pass there as on a street (6 cm to step aside
toward the railing, which stands 9 cm from the line).
What stays: how many walkers there are and where they start are worked out from the streets' runs only, as before (the walkers' own stream of draws: the same draws in the
same order; the town's stream is not touched), so a town with no bridge is exactly as it was, and in a town with a bridge every walker starts where it did and walks as it
did until one first comes to a bridge's end.
The two-person town's bridge comes down after the town: until it is in place (R3.brShut, as for the cars) nobody takes a walk onto it; a walker at its end turns round as before.
usage: fix_bridgecross.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if '[bridgewalk] the footway is the streets\' pavement carried over the bridge' not in t:
    sys.exit('apply fix_bridgewalk.py first: the bridge has no footway on the pavements\' line')
E = [("only at a dead end (a tunnel's mouth, a bridge -- no pavement on it --, the island's edge)",
      "only at a dead end (a tunnel's mouth, the island's edge; [bridgecross] over a bridge they walk on along its footway)"),
     ("        /* no walk reaches the island's edge: it ends 6 cm short of it */",
      "        /* [bridgecross] a bridge's footways carry the pavements on, on their line: four pieces to a cell each side (br), each with its own level (yp: the footway's top at the piece's lower end; the top follows the deck over the crest, at most 2 cm up along a piece). They come after every street's, so a town's other walks are listed as they were */\n"
      "        L.all.forEach(c=>{if(c.t!=='bridge'||c.dir==='x')return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,al=c.dir==='i',P=(u,o)=>al?[x0+u,z0+o]:[x0+o,z0+u],h=u=>brH(c,al?x0+u:x0,al?z0:z0+u);\n"
      "          [-1,1].forEach(s=>{for(let k=0;k<4;k++){const u0=-.5+k/4,u1=u0+.25;SG.push({p:P(u0,s*PL),q:P(u1,s*PL),k:'p',o:al?[0,s]:[s,0],c,br:1,yp:STEP+.035+Math.min(h(u0),h(u1))})}})});\n"
      "        /* no walk reaches the island's edge: it ends 6 cm short of it */"),
     ("const yp=topY(s.c)+.035;let w=walk(s.p,s.q,s.y0??yp,s.o,s.k==='p'?yp:undefined,RW,HD,s.k==='p',s.k==='x'?2:true);",
      "const yp=s.yp??topY(s.c)+.035;let w=walk(s.p,s.q,s.y0??yp,s.o,s.k==='p'?yp:undefined,s.br?.032/* [bridgecross] on a bridge's footway 3 mm closer to the railing, so there is the room to step aside that a street's pavement has */:RW,HD,s.k==='p',s.k==='x'?2:true);"),
     ("const pv=WS.filter(s=>s.k==='p'),tot=", "const pv=WS.filter(s=>s.k==='p'&&!s.br)/* [bridgecross] the streets' pavements only: how many walk and where they start is as it was */,tot="),
     ("const ok=(s,n)=>s.k!=='d'&&!(w.G&&s.k==='l')&&", "const ok=(s,n)=>s.k!=='d'&&!(s.br&&R3.brShut)/* [bridgecross] nobody onto a bridge that is not yet in place (the two-person town's comes down after the town) */&&!(w.G&&s.k==='l')&&")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
