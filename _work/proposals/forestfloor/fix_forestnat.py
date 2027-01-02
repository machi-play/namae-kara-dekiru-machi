#!/usr/bin/env python3
"""深い森: no trees on a plot that faces a street, and a natural, uneven edge of the woods
(review: 「通りに面した場所には木を置かない」, single trees and scraps of woods between the houses along the streets circled; 「森の境界をある程度ギザギザというか自然にしたい」).
Only the drawing changes (layout() and every draw of the town's random stream are as they were). In a forest town:
  street fronts: a tree plot with a street (or a bridge, a forecourt) on one of its sides is open lawn (c.fway, and c.fst1: no tree of its own, no way over it is meant).
        Set before fix_forestpark.py looks for scraps and parks, so a strip left behind it is judged without it. A park given up beside a street is lawn on that plot too.
  the edge: where the woods stop, the plants keep off the plot line by a wave that runs on along the line from plot to plot (two sines by the place on the line, phase by the town's seed
        and the line). Beside open lawn the crowns now and then reach over the line (up to .3 of a plot), elsewhere they stand back up to .45; beside a house, a lot, a street or higher ground they only
        stand back. An outer corner of the woods is rounded. A strip one plot wide waves less. The island's rim is as fix_forestrim.py left it. The shrubs at the edge follow the wave, one in four left out.
Applies last: body -> fix_forest.py --variant N -> fix_forest2.py -> fix_forestfloor.py -> fix_forestpark.py -> fix_forestrim.py -> fix_forestnat.py
usage: fix_forestnat.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_WAY = "L.all.forEach(c=>{delete c.fway;delete c.fpk;delete c.fsm});"
B_WAY = ("/* [forestnat] a tree plot beside a street, a bridge or a forecourt is open lawn (c.fst1) */const stf=c=>D4.some(([a,b])=>{const n=at(c,a,b);return !!n&&(n.t==='road'&&!n.rail||n.t==='bridge'||n.t==='plaza')});\n"
         "    L.all.forEach(c=>{delete c.fway;delete c.fpk;delete c.fsm;delete c.fst1;if(tp(c)&&stf(c))c.fway=c.fst1=1});")
A_QPK = "Q.forEach(q=>{q.fpk=1;q.useOff=1});"
B_QPK = "Q.forEach(q=>{q.fpk=stf(q)?0:1;q.useOff=1});"
A_FPK = "['b','lm'].includes(at(n,a,b)?.o?.k)))n.fpk=1"
B_FPK = "['b','lm'].includes(at(n,a,b)?.o?.k))&&!stf(n))n.fpk=1"

A_FITS = "      /* may a plant with crown reach r and foot radius tr stand at (u,v) of the plot (0..1 across it)? */\n"
B_FITS = ("      /* [forestnat] how far off the plot line on side (a,b) the woods' edge runs at (u,v): a wave along the line, going on from plot to plot; below 0 (only beside open lawn on the same level) the crowns reach over it */\n"
          "      const wv=(a,b,u,v)=>{const n=C[c.i+a]?.[c.j+b];if(!n)return 0;const t=a?c.j+v:c.i+u,ph=T.seed%628/100+(a?c.i+(a>0)+.5:c.j+(b>0))*2.4,g=.5+.27*Math.sin(t*2.1+ph)+.23*Math.sin(t*5.3+ph*2.3),\n"
          "          w=n.t==='grass'&&!n.use&&!n.uw&&!n.pond&&!n.wet&&(!n.o||n.fst1)&&Math.abs(topY(n)-topY(c))<.001?g*.75-.3:g*.45;return w>0&&!open(-a,-b)?w*.4:w},\n"
          "        /* an outer corner of the woods, rounded */\n"
          "        rnd=(u,v,r)=>[[1,1],[1,-1],[-1,1],[-1,-1]].every(([a,b])=>{if(open(a,0)||open(0,b)||!C[c.i+a]||!C[c.i][c.j+b])return true;const du=.5-(a>0?1-u:u),dv=.5-(b>0?1-v:v);return du<=0||dv<=0||Math.hypot(du,dv)<=Math.max(.12,.56-r*.6)});\n") + A_FITS
A_D = "if(d<(open(a,b)?tr:C[c.i+a]?.[c.j+b]?r+pad(a,b,r):"
B_D = "if(d<(open(a,b)?tr:C[c.i+a]?.[c.j+b]?Math.max(tr,r+pad(a,b,r)+wv(a,b,u,v))/* [forestnat] */:"
A_R = "return !onSteps(x0-.5+u,z0-.5+v,Math.max(tr,.06))},"
B_R = "return rnd(u,v,r)&&!onSteps(x0-.5+u,z0-.5+v,Math.max(tr,.06))},"
# the shrubs along the edge follow the wave (the coppice and the shrine grove have them; the cedar plantation has none)
A_E = "const f=.2+q()*.06,r=f/2,e=r+.045,w=t+(q()-.5)*.1,"
B_E = "if(q()<.25)continue;const f=.2+q()*.06,r=f/2,w=t+(q()-.5)*.24,e=r+.045+Math.max(0,wv(a,b,w,w))/* [forestnat] */,"

def patch(t):
    if '[forestnat]' in t:
        sys.exit('already applied')
    for a, b, k in ((A_WAY, B_WAY, 1), (A_QPK, B_QPK, 1), (A_FPK, B_FPK, 1), (A_FITS, B_FITS, 1), (A_D, B_D, 1), (A_R, B_R, 1), (A_E, B_E, 0)):
        n = t.count(a)
        if n != 1 and (k or n):
            sys.exit(f'anchor x{n}: {a[:80]}')
        t = t.replace(a, b)
    return t

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok'); sys.exit(0)
    if not a.o:
        sys.exit('give -o OUT, or --check')
    if os.path.realpath(a.o).startswith(MAIN):
        sys.exit('refusing to write into ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)
