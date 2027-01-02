#!/usr/bin/env python3
"""[upperlevels] 段々の住宅地: in a 丘の上 town the upper terraces are lived on too.
A lawn plot at the edge of a terrace (level 2 and up), over open ground one level lower, gets a house facing the drop; a flight of steps joins
the levels (as everywhere two levels both have buildings). Own random stream (seed ^ 0x7e2a5): the rest of the town is unchanged.

  --variant 1  案A    : each eligible plot gets a house with chance .55 (exactly the prototype's 案A)
  --variant 2  中間   : the same draws as 案A; every other one of 案A's houses is built (1st, 3rd, ... in 案A's order), and none beside
                         another along the edge, so about half as many, every one of them one of 案A's houses (same place, same look)

usage: fix_upper.py [--check] [--variant 1|2] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html; also SRC [DST] bare)
Every replacement must match exactly once or nothing is written; never writes under /home/user/name-town."""
import sys, os, argparse
ap = argparse.ArgumentParser()
ap.add_argument('pos', nargs='*')
ap.add_argument('--src', default=None)
ap.add_argument('-o', '--out', default=None)
ap.add_argument('--variant', type=int, default=1, choices=[1, 2])
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
srcp = a.src or (a.pos[0] if a.pos else '/home/user/name-town/index.html')
outp = a.out or (a.pos[1] if len(a.pos) > 1 else None)
src = open(srcp, encoding='utf-8').read()

HALF = {1: 'false', 2: 'true'}[a.variant]
OLD = "  const wf=fall?wfPlan(C,N,fall):null;\n"
NEW = OLD + r"""  /* [upperlevels] 段々の住宅地: on a hill town the upper terraces are lived on too. A lawn plot at the edge of a terrace, over open ground one level lower, gets a house facing the drop
     (a flight of steps joins the levels, as everywhere two levels both have buildings). Own random stream: the rest of the town is unchanged.
     案A: an eligible plot gets its house when its draw is below .55. HALF (中間): the same draws, and only every other one of 案A's houses is built (the 1st, 3rd, ...),
     never one beside another along the edge (that one is left out too), so the face keeps room for the flight: the same houses in the same places, about half of them */
  if(T.ter==='丘の上'&&!T.fx.has('forest')){const q=rng(T.seed^0x7e2a5),HALF=__HALF__,D4=[[1,0],[-1,0],[0,1],[0,-1]],free=c=>c&&c.t==='grass'&&!c.clear&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.fallc&&!c.rail&&(!c.o||c.o.k==='t'),
      A=new Set(),side=c=>D4.some(([a,b])=>A.has(C[c.i+a]?.[c.j+b]));let nA=0;
    all.filter(c=>c.e>=2&&free(c)&&!D4.some(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&(n.t==='road'||n.t==='bridge'||n.o?.k==='b'||n.o?.k==='lm')})).forEach(c=>{
      const dn=D4.find(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return free(n)&&n.e===c.e-1&&!n.o});if(!dn||q()>.55)return;
      const o={k:'b',apt:false,fl:1+(q()<.3?1:0),ridge:dn[0]?'j':'i',wall:pick(q,T.pal.w),roof:pick(q,T.pal.r),a:.3+q()*.07,b:.3+q()*.07,ws:Math.floor(q()*1e9),lv,chim:false,shop:false,aw:'#ff5a3c'};
      if(HALF&&((nA++)%2||side(c)))return;A.add(c);c.o=o;delete c.flw})}
""".replace('__HALF__', HALF)

EDITS = [(OLD, NEW)]
bad = [o[:70] for o, n in EDITS if src.count(o) != 1]
if bad:
    sys.exit('anchor not found exactly once: ' + ' | '.join(bad))
if a.check:
    print('check ok: %d anchors (variant %d)' % (len(EDITS), a.variant)); sys.exit(0)
for o, n in EDITS:
    src = src.replace(o, n)
out = outp or srcp
ro = os.path.realpath(out)
if ro == '/home/user/name-town' or ro.startswith('/home/user/name-town/'):
    sys.exit('refusing to write under /home/user/name-town')
open(out, 'w', encoding='utf-8').write(src)
print('wrote', out, 'variant', a.variant)
