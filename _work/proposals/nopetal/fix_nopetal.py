#!/usr/bin/env python3
"""nopetal: a tap on a cherry tree no longer sheds petals (later_list 483: 「桜の花びらはそれ自体なくして」).

Removes the spring petal flurry (rxPetals and its petal plane), its call from the tap reaction, and the pink test in
rxTree that only it used. The winter tap on a tree (the clump of snow) is unchanged; in other seasons a tap on a tree
gets no reaction, as in summer and autumn today.
usage: fix_nopetal.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
B0 = "    /* 桜（春）: a flurry of petals drifts down from the crown"
B1 = "    /* 雪の木（冬）: a clump of snow drops from the branches"
R = [
 ("(a group): {x,z,y (its crown), g (ground), pink} in the world's frame */", "(a group): {x,z,y (its crown), g (ground)} in the world's frame */"),
 ("h=world.worldToLocal(b.max.clone()).y;let pk=false;const hsl={};tg.traverse(m=>{const c=m.material&&m.material.color;if(c){c.getHSL(hsl);if((hsl.h>.85||hsl.h<.02)&&hsl.s>.4&&hsl.l>.55)pk=true}});return {x:p.x,z:p.z,y:h,g:p.y,pink:pk}}",
  "h=world.worldToLocal(b.max.clone()).y;return {x:p.x,z:p.z,y:h,g:p.y}}"),
 ("N=T.lay.N,C=T.lay.C,ii=Math.floor(lp.x+N/2),jj=Math.floor(lp.z+N/2),pal=LEAF[T.season]||[];let best=null,bd=.36;",
  "N=T.lay.N,C=T.lay.C,ii=Math.floor(lp.x+N/2),jj=Math.floor(lp.z+N/2);let best=null,bd=.36;"),
 ("best={x,z,g:c.e*.3,y:c.e*.3+.62*s,pink:T.season==='春'&&!t.con&&(t.col===pal[0]||t.col===pal[1])}", "best={x,z,g:c.e*.3,y:c.e*.3+.62*s}"),
 ("if(T.season==='春'||T.season==='冬'){const tr=", "if(T.season==='冬'){const tr="),
 ("if(tr){if(T.season==='冬'){rxSnow(tr);return {n:'雪の木',bb:rxTB(tr)}}if(tr.pink){rxPetals(tr);return {n:'桜',bb:rxTB(tr)}}}}",
  "if(tr){rxSnow(tr);return {n:'雪の木',bb:rxTB(tr)}}}"),
]
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args(); t = open(a.src, encoding='utf8').read()
bad = [(o[:60], t.count(o)) for o, _ in R + [(B0, ''), (B1, '')] if t.count(o) != 1]
i0, i1 = t.find(B0), t.find(B1)
if bad or not 0 <= i0 < i1:
    for o, c in bad: print('anchor x%d: %s' % (c, o))
    sys.exit(1)
if a.check: print('check ok: %d anchors' % (len(R) + 2)); sys.exit()
if not a.o: sys.exit('-o is required')
if os.path.realpath(a.o).startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep): sys.exit('refusing to write into the main app folder')
t = t[:i0] + t[i1:]
for o, n in R: t = t.replace(o, n)
for w in ('rxPetals', 'RXPT', 'pink:', '.pink'):
    if w in t: sys.exit('left over: ' + w)
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
