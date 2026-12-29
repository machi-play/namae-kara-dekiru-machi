#!/usr/bin/env python3
"""深い森: no holes in the woods, no crowns over the street (later_list 400).
In a forest town about one open plot in seven draws no trees; one with woods all round reads as a hole in the forest. And a plot's one or two trees
stand anywhere in its middle at full size, so a crown on a plot beside a street reaches over the pavement into the road.
  (a) a bare plot the woods close round (no house or landmark beside it, at least three of its four sides and five eighths of the plots round it wooded,
      counting only plots on the island) is a plot of woods too: its trees come from the same rule as every tree plot, drawn from its own stream seeded by
      its place (the town's random stream is untouched, so nothing else moves). Lot uses, yards, fields, ponds, groves, forecourts, the railway and plots
      kept clear stay as they are.
  (b) on main: a tree on a woods plot steps back from every side (and corner) with a street, its pavement, a forecourt or the railway by its own crown's reach
      and 4 cm more. Sides facing lawn, water or other woods are not trimmed, so the woods keep their loose edge there.
      With fix_forest.py applied first (--src its output), wood() already keeps every crown inside its plot on those sides; there a street, its pavement,
      a forecourt or the railway now also keeps the 4 cm clearance wood() gives a house's plot.
usage: fix_forest2.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

# --- (a) one rule for a lot's trees, shared by the layout's tree pass and the woods' fill ---
A_LV = "const lv=T.fx.has('lights');"
B_LV = ("/* a lot's trees: one or two (pines on the mountain, and now and then below it), drawn from q */\n"
        "  const lotTrees=(q,c)=>{const n=q()<.45?2:1,tr=[];for(let k=0;k<n;k++)tr.push({u:.3+q()*.4,v:.3+q()*.4,s:.75+q()*.5,con:c.e>2||q()<(T.season==='冬'?.5:.22),col:pick(q,LEAF[T.season])});tr.sort((a,b)=>a.u+a.v-b.u-b.v);return {k:'t',tr}};\n"
        "  " + A_LV)
A_PT = "if(R()<pt){const n=R()<.45?2:1,tr=[];for(let k=0;k<n;k++)tr.push({u:.3+R()*.4,v:.3+R()*.4,s:.75+R()*.5,con:c.e>2||R()<(T.season==='冬'?.5:.22),col:pick(R,LEAF[T.season])});tr.sort((a,b)=>a.u+a.v-b.u-b.v);c.o={k:'t',tr};return}"
B_PT = "if(R()<pt){c.o=lotTrees(R,c);return}"
A_RET = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
B_RET = ("/* [foresttidy] 深い森: a bare plot the woods close round is woods too, so the forest shows no holes. Bare: open lawn holding nothing (no lot use or its way in, field, grove,\n"
         "     pond, forecourt, railway, flight or plot kept clear) with no house or landmark beside it. Closed round: at least three of its four sides, and five eighths of the plots\n"
         "     round it, are woods (plots off the island not counted). All plots are judged on the woods as laid out, then filled; each one's trees come from its own stream */\n"
         "  if(T.fx.has('forest')){const D8=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]],wd=n=>n.t==='grass'&&n.o?.k==='t',\n"
         "      bare=c=>c.t==='grass'&&!c.o&&!c.use&&!c.uw&&!c.clear&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore,\n"
         "      shut=c=>{let n4=0,w4=0,n8=0,w8=0;for(const [a,b] of D8){const n=C[c.i+a]?.[c.j+b];if(!n)continue;const side=!a||!b;if(side&&(n.o?.k==='b'||n.o?.k==='lm'))return false;n8++;if(side)n4++;if(wd(n)){w8++;if(side)w4++}}return w4>=2&&w4>=n4-1&&w8*8>=n8*5};\n"
         "    all.filter(c=>bare(c)&&shut(c)).forEach(c=>{delete c.flw;c.o=lotTrees(rng(T.seed^(c.i*7919+c.j*104729)^0x5eed),c)})}\n"
         "  " + A_RET)

# --- (b) on main: the crown's reach, shared by the island's edge and the street's ---
A_TREE = ("function tree(t,x,y,z,sd){/* the whole crown stays on the island: a tree near the edge steps in by its own crown's reach (the model it is drawn with; the round 'fat' crown reaches .31*s), so the island's edge never cuts a hole in it */"
          "{const s=Math.max(t.s,.92),k=t.con?(sd%2?'pineA':'pineB'):winter?'':sd%3?'oak':'fat',M=MODELS[k],lim=T.lay.N/2-Math.max(.27*s,M&&M.R?M.R*(t.con?.66:.74)*s/M.size.y:0)-.02;x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}")
B_TREE = ("/* a tree's crown reach from its trunk: by the model it is drawn with (the round 'fat' crown reaches .31*s) */\n"
          "    function crR(t,sd){const s=Math.max(t.s,.92),k=t.con?(sd%2?'pineA':'pineB'):winter?'':sd%3?'oak':'fat',M=MODELS[k];return Math.max(.27*s,M&&M.R?M.R*(t.con?.66:.74)*s/M.size.y:0)}\n"
          "    function tree(t,x,y,z,sd){/* the whole crown stays on the island: a tree near the edge steps in by its own crown's reach, so the island's edge never cuts a hole in it */"
          "{const lim=T.lay.N/2-crR(t,sd)-.02;x=Math.max(-lim,Math.min(lim,x));z=Math.max(-lim,Math.min(lim,z))}")
A_DRAW = "o.tr.forEach((t,k)=>tree(P.length===2?{...t,s:t.s*.86}:t,x0-.5+P[k][0],ty,z0-.5+P[k][1],(c.i*7+c.j*13+k*5)))}"
B_DRAW = ("o.tr.forEach((t0,k)=>{const t=P.length===2?{...t0,s:t0.s*.86}:t0,sd=c.i*7+c.j*13+k*5,p=P[k];\n"
          "          /* [foresttidy] in the woods of a 深い森 town no crown reaches over a street, its pavement, a forecourt or the railway: the tree steps back from each such side\n"
          "             (and from such a corner) by its crown's reach and 4 cm; between two such sides it stands in the middle. Sides facing lawn, water or woods keep their loose edge */\n"
          "          if(T.fx.has('forest')){const r=crR(t,sd)+.04,pv=(a,b)=>{const n=C[c.i+a]?.[c.j+b];return !!n&&(n.t==='road'||n.t==='bridge'||n.t==='plaza'||!!n.rail)};\n"
          "            [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>{if(!pv(a,b)||pv(a,0)||pv(0,b))return;const du=a>0?1-p[0]:p[0],dv=b>0?1-p[1]:p[1],d=Math.hypot(du,dv);if(d<r){const f=r/Math.max(.01,d);p[0]=a>0?1-du*f:du*f;p[1]=b>0?1-dv*f:dv*f}});\n"
          "            for(const i of [0,1]){const lo=pv(i?0:-1,i?-1:0)?r:0,hi=pv(i?0:1,i?1:0)?1-r:1;p[i]=lo>hi?.5:Math.min(hi,Math.max(lo,p[i]))}}\n"
          "          tree(t,x0-.5+p[0],ty,z0-.5+p[1],sd)})}")

FF = "FST=c=>!!c&&T.fx.has('forest')"   # fix_forest.py has drawn the woods plots: wood() keeps every crown inside its plot on a side with no woods
# --- (b) with fix_forest: a street, its pavement, a forecourt or the railway counts as solid there too, so crowns keep 4 cm clear of it as of a house's plot ---
A_PAD = "!n||!!n.o&&n.o.k!=='t'||!!n.use||topY(n)>topY(c)+.001?.04:0}"
B_PAD = "!n||n.t==='road'||n.t==='bridge'||n.t==='plaza'||!!n.rail||!!n.o&&n.o.k!=='t'||!!n.use||topY(n)>topY(c)+.001?.04:0}"

def apply(t):
    R = [(A_LV, B_LV), (A_PT, B_PT), (A_RET, B_RET)]
    R += [(A_PAD, B_PAD)] if FF in t else [(A_TREE, B_TREE), (A_DRAW, B_DRAW)]
    for a, _ in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
    for a, b in R:
        t = t.replace(a, b)
    return t, len(R)

p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    _, n = apply(t)
    print('check ok (%d anchors, %s)' % (n, 'with fix_forest' if FF in t else 'main'))
    sys.exit()
if not a.o:
    sys.exit('refusing: give -o OUT')
rp, root = os.path.realpath(a.o), os.path.realpath('/home/user/name-town')
if rp == root or rp.startswith(root + os.sep):
    sys.exit('refusing: never write inside /home/user/name-town/')
out, n = apply(t)
open(a.o, 'w', encoding='utf8').write(out)
print('wrote', a.o, '(%d anchors, %s)' % (n, 'with fix_forest' if FF in t else 'main'))
