#!/usr/bin/env python3
"""[nobeach] 大きな名所は砂浜に置かない (user: 「スタジアムとか動物園を浜辺に置かないでほしい」→「1 大きな名所は、砂浜に置けないようにする」).
Body: in a seaside town a landmark's site is the free 2x2 (zoo 3x3) nearest its target; sand counts as free, and "a row back from the sea" is only a
penalty. In a town for two the second person's landmark must stand on the sea side of the river, where there is often nothing but beach: a stadium,
a zoo, a school ... ends up on the sand with its paving at the waterline.
After: only the landmarks that belong by the sea (BEACHLM: the lighthouse, the shrine gate, the windmill, the clock tower) may stand on sand.
For every other landmark a site with sand in its plots, or whose forecourt cell would be sand, is a last resort (+8e5: after every reachable level
site on grass, before an unreachable one). In a town for two, when that person's side offers nothing but such a site, the landmark crosses to the
nearest reachable level site off the sand on the other side. The wide temple widens over grass only.
No random draw is added, removed or moved: the chooser draws nothing. A town whose sites stay the same is laid out exactly as before.
usage: fix_nobeach.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
R = [
 # the chooser: a score and a pick; the inland rule
 ("    let best=null,bd=1e9;const S=k==='zoo'&&!T.fx.has('small')?3:2,SQ=sq(S);\n    all.forEach(c=>{if(!ok(c.i,c.j,S))return;if(side&&side(c.i)===false)return;let d=(c.i-pi)**2+(c.j-pj)**2;\n",
  "    const S=k==='zoo'&&!T.fx.has('small')?3:2,SQ=sq(S),isRd=q=>q&&q.t==='road',ezOf=c=>Math.max(...SQ.map(([a,b])=>C[c.i+a][c.j+b].e)),\n"
  "      /* the forecourt of a site one cell back from its street: [dx,dz,far,gap] (gap: the cells to pave, far: the street cells beyond them), or null when it stands on a street or has none */\n"
  "      foreOf=(i,j,ez,Z)=>{const sd=sides(i,j,S,1,Z);if(sd.some(([dx,dz,cs])=>cs.some(([a,b])=>isRd(C[a]?.[b]))))return null;for(const [dx,dz,cs] of sd){const far=cs.map(([a,b])=>C[a+dx]?.[b+dz]),gap=cs.map(([a,b])=>C[a]?.[b]);\n"
  "          if(far.some(isRd)&&gap.every(q=>q&&(q.t==='grass'||q.t==='sand')&&q.e===ez&&!q.o)/* sand too: the lighthouse stands on the beach */)return [dx,dz,far,gap]}return null},\n"
  "      /* [nobeach] only the landmarks that belong by the sea stand on the beach; for any other a site with sand in its plots or under its forecourt is a last resort */\n"
  "      inland=!BEACHLM.includes(k),sandy=c=>SQ.some(([a,b])=>C[c.i+a][c.j+b].t==='sand')||!!foreOf(c.i,c.j,ezOf(c))?.[3].some(q=>q.t==='sand');\n"
  "    const score=c=>{let d=(c.i-pi)**2+(c.j-pj)**2;\n"),
 ("      if(!reach(c.i,c.j,Math.max(...SQ.map(([a,b])=>C[c.i+a][c.j+b].e)),S))d+=1e6;\n",
  "      if(!reach(c.i,c.j,ezOf(c),S))d+=1e6;\n"),
 ("      if(SQ.some(([a,b])=>C[c.i+a][c.j+b].e!==1))d+=1e8;\n      if(d<bd){bd=d;best=c}});\n    if(!best)return null;\n",
  "      if(SQ.some(([a,b])=>C[c.i+a][c.j+b].e!==1))d+=1e8;\n      if(inland&&sandy(c))d+=8e5;return d},\n"
  "      pick=f=>{let best=null,bd=1e9;all.forEach(c=>{if(!ok(c.i,c.j,S)||!f(c))return;const d=score(c);if(d<bd){bd=d;best=c}});return [best,bd]};\n"
  "    let [best]=pick(c=>!(side&&side(c.i)===false));\n"
  "    /* [nobeach] a town for two: a side that offers such a landmark nothing but the beach sends it across the river, to the nearest level site off the sand that reaches a street */\n"
  "    if(best&&side&&inland&&sandy(best)){const [o,od]=pick(c=>side(c.i)===false&&!sandy(c));if(o&&od<5e5)best=o}\n"
  "    if(!best)return null;\n"),
 # the forecourt block uses the same finder
 ("    {const sd=sides(i,j,S,1,Z&&[Si,Sj]),isRd=q=>q&&q.t==='road';\n      if(!sd.some(([dx,dz,cs])=>cs.some(([a,b])=>isRd(C[a]?.[b]))))for(const [dx,dz,cs] of sd){const far=cs.map(([a,b])=>C[a+dx]?.[b+dz]),gap=cs.map(([a,b])=>C[a]?.[b]);\n        if(far.some(isRd)&&gap.every(q=>q&&(q.t==='grass'||q.t==='sand')&&q.e===ez&&!q.o)/* sand too: the lighthouse stands on the beach */){",
  "    {const F=foreOf(i,j,ez,Z&&[Si,Sj]);\n      if(F){const [dx,dz,far,gap]=F;{"),
 ("if(re<ez){q.e=re;q.fst=[dx,dz]}});break}}}\n", "if(re<ez){q.e=re;q.fst=[dx,dz]}})}}}\n"),
 # the wide temple widens over grass only
 ("?!(free(q)&&q.e===ez):q?.t==='sea')fit=false}", "?!(free(q)&&q.e===ez&&q.t!=='sand'/* [nobeach] */):q?.t==='sea')fit=false}"),
 ("return !!q&&(q.t==='grass'||q.t==='sand')&&q.e===ez&&!q.o})))alt=", "return !!q&&q.t==='grass'&&q.e===ez&&!q.o})))alt="),
 ("const lmSz=r=>[r.Si||r.S||2,r.Sj||r.S||2];\n",
  "const lmSz=r=>[r.Si||r.S||2,r.Sj||r.S||2];\n/* [nobeach] the landmarks that may stand on the beach */const BEACHLM=['light','torii','mill','clock'];\n"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in R:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
for old, new in R:
    t = t.replace(old, new)
open(a.o, 'w', encoding='utf-8').write(t)
