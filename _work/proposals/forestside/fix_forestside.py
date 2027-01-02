#!/usr/bin/env python3
"""深い森 on one side of the island (later_list: 「森だけど、こんなに4隅に置かないでもいいかも。海とか山みたいに一つの方面が森ってだけでいい」).
Today a forest town gives almost every open plot all round the island trees, so woods stand in every corner. As the sea takes one side (always +i) and the
mountain one corner (i, j = 0), the woods now take one side of the island: a side drawn from the town's seed among those the sea or the mountain leaves free,
about the outer third deep, its edge toward the town wandering. There every plot is woods (a house drawn there gives way to trees, a bare plot is filled);
the rest of the town has the trees of any town (one tree a lot, never two lots side by side). The town's own random stream is untouched: the side, the edge,
the new trees and the thinning come from streams of their own (seed and plot), so every other draw of the town is as before.
  1 片側の森: the band is woods right up to its edge.
  2 片側の森＋林: the band's plots that look onto the town are a thin wood (林): about half open lawn, the others one tree each.
Apply after fix_forest2.py (it uses its lotTrees and its fill of bare plots), and after fix_forest.py when that is used:
  main -> [fix_forest.py] -> fix_forest2.py -> fix_forestside.py
usage: fix_forestside.py --variant 1|2 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

NEED = "const lotTrees=(q,c)=>"   # fix_forest2.py has been applied

# --- the band, its houses, (2) its thin edge; the trees outside it are thinned as in any town ---
A_KEPT = ("if(!T.fx.has('forest')){const kept=new Set();all.forEach(c=>{if(c.t!=='grass'||c.o?.k!=='t')return;")
HEAD = ("/* [forestside] 深い森 on one side: as the sea takes the +i side and the mountain the corner at i, j = 0, the woods take one side of the island, drawn from the\n"
        "     town's seed among the sides the sea or the mountain leaves free; about the outer third deep, the edge toward the town wandering (smooth noise along the side,\n"
        "     a knot every three plots, and a little more per plot). Plots there (c.fw) are woods: a house drawn there gives way to trees (all the town's draws are made,\n"
        "     so nothing else moves). The rest of the town keeps the trees of any town (below). Own random streams, by seed and by plot */\n"
        "  if(T.fx.has('forest')){const q=rng(T.seed^0xf0e57),SD=[[1,0],[-1,0],[0,1],[0,-1]].filter(([a,b])=>!(T.ter==='海辺'&&a>0)&&!(T.ter==='山あい'&&(a<0||b<0))),\n"
        "      [a,b]=SD[Math.floor(q()*SD.length)],K=Array.from({length:7},()=>q()),deep=s=>{const u=s/3,k=Math.floor(u),f=u-k;return N/3+(K[k]+(K[k+1]-K[k])*f*f*(3-2*f)-.5)*2.4};\n"
        "    all.forEach(c=>{if((a>0?N-1-c.i:a<0?c.i:b>0?N-1-c.j:c.j)+.5+(q()-.5)*.7<deep(a?c.j:c.i))c.fw=1});\n"
        "    all.forEach(c=>{if(c.fw&&c.o?.k==='b')c.o=lotTrees(rng(T.seed^(c.i*7919+c.j*104729)^0xf0e5),c)})")
EDGE = ("\n    /* 案2 林: the band's plots that look onto the town (a plot round them on land outside the band) are a thin wood (c.fw 2): about half are open lawn,\n"
        "       the others keep one tree, so the forest thins out into the town */\n"
        "    all.forEach(c=>{if(!c.fw||![[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([u,v])=>{const n=C[c.i+u]?.[c.j+v];return n&&!n.fw&&!isW(n)}))return;c.fw=2;\n"
        "      if(c.o?.k==='t'){if(rng(T.seed^(c.i*7919+c.j*104729)^0x11a5)()<.45)delete c.o;else c.o.tr=c.o.tr.slice(0,1)}})")
TAIL = ("}\n"
        "  {const kept=new Set();all.forEach(c=>{if(c.t!=='grass'||c.o?.k!=='t'||c.fw)return;")
def b_kept(v):
    return HEAD + (EDGE if v == 2 else '') + TAIL

# --- fix_forest2's fill: every bare plot of the band is woods; off the band only a bare plot the woods close round ---
A_FILL = "all.filter(c=>bare(c)&&shut(c))"
B_FILL = "all.filter(c=>bare(c)&&(c.fw===1||shut(c)))/* [forestside] the band's own plots (not its thin edge) are all woods */"
# --- on main: only the band's trees step back from the street (fix_forest2's draw); with fix_forest: only the band's woods are drawn as woods ---
A_DRAW = "if(T.fx.has('forest')){const r=crR(t,sd)+.04"
B_DRAW = "if(c.fw){const r=crR(t,sd)+.04"
A_FST = "const FST=c=>!!c&&T.fx.has('forest')&&c.t==='grass'&&c.o?.k==='t',"
B_FST = "const FST=c=>/* [forestside] the forest side's woods, not its thin edge */!!c&&c.fw===1&&c.t==='grass'&&c.o?.k==='t',"
# --- the story, the forest's place and a tapped tree's label follow the band ---
A_ST1 = "forest:{t:'森',l:['町のあちこちに、木がこんもりと茂っています。','深い森につつまれた、緑ゆたかな町なのです。']},"
B_ST1 = "forest:{t:'森',l:['町の片側に、木がこんもりと茂る森が広がっています。','森をせおった、緑ゆたかな町なのです。']},"
A_ST2 = "forest:{t:'森',l:['町のあちこちに、木がこんもりと茂っています。',['春'"
B_ST2 = "forest:{t:'森',l:['町の片側に、木がこんもりと茂る森が広がっています。',['春'"
A_AT = "if(f.includes('forest'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();"
B_AT = "if(f.includes('forest'))return at(cells(c=>c.fw===1&&c.o&&c.o.k==='t'))||mid();"
A_TAP1 = "T.ter==='山あい'&&c.e>=3))return T.fx.has('forest')?'forest':"
B_TAP1 = "T.ter==='山あい'&&c.e>=3))return c.fw?'forest':"
A_TAP2 = "if(ok==='t'&&T.fx.has('forest'))return 'forest';"
B_TAP2 = "if(ok==='t'&&c.fw)return 'forest';"

def apply(t, v):
    if NEED not in t:
        sys.exit('refusing: apply fix_forest2.py first (lotTrees not found)')
    R = [(A_KEPT, b_kept(v)), (A_FILL, B_FILL), (A_ST1, B_ST1), (A_ST2, B_ST2), (A_AT, B_AT), (A_TAP1, B_TAP1), (A_TAP2, B_TAP2)]
    R += [(A_FST, B_FST)] if 'const FST=' in t else [(A_DRAW, B_DRAW)]
    for a, _ in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
    for a, b in R:
        t = t.replace(a, b)
    return t, len(R)

p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=(1, 2))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
kind = 'with fix_forest' if 'const FST=' in t else 'main'
if a.check:
    for v in (1, 2):
        _, n = apply(t, v)
        print('check ok: variant %d (%d anchors, %s + fix_forest2)' % (v, n, kind))
    sys.exit()
if not a.variant:
    sys.exit('refusing: give --variant 1|2')
if not a.o:
    sys.exit('refusing: give -o OUT')
if os.path.realpath(a.o) == os.path.realpath(MAIN):
    sys.exit('refusing: never write the main app')
out, n = apply(t, a.variant)
open(a.o, 'w', encoding='utf8').write(out)
print('wrote', a.o, '(variant %d, %d anchors, %s + fix_forest2)' % (a.variant, n, kind))
