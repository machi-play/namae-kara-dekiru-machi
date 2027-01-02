#!/usr/bin/env python3
"""深い森: no park inside the woods, no woods on the way to a house, no scraps of forest among the houses
(review: 「森の中に公園を置かないで」, a 児童公園 on a lot with woods all round; 「家に至るまでの道を森にしないで」, a line drawn from a flight of steps through woods plots to a row of houses).
What it was: layout() puts a 児童公園 or a 運動場 on open lawn before the forest is thought of, and in a forest town nearly every other open plot then gets trees, so the
park can end up walled in by woods; and every tree plot is drawn as dense woods (fix_forest.py), also the plots between a front door or a flight of steps and the street.
Only the drawing changes (layout() and every random draw are as they were). In a forest town, when the town is drawn:
  ways: from the plot each front door opens onto, the easiest walk to a street is found over the ground people walk on (level ground or a flight of steps; open lawn
        and streets count 1 a plot, a house's plot 2, a tree plot 3 unless an earlier door's way already runs over it, so it keeps to open ground and the ways join where they can). The tree plots on it, and the tree plots at the top and
        the foot of every flight, are open lawn (c.fway): no woods and no trees on them.
  scraps: (review: 「逆に周りに木がないのに森を置こうとするのをやめて」, lone clumps of forest trees on spare lots between houses circled) fix_forest.py draws every tree
        plot of a forest town as woods, also a single spare lot among houses. Now only a forest mass is woods: tree plots (those on a way left out) joined edge to
        edge in a group of 4 or more. The plots of a smaller group (c.fsm) are drawn as in any town: the one or two ordinary trees layout() gave the plot.
  parks: a 児童公園 or a 運動場 inside the woods is given up. Inside: tree plots on every side but one (two for the 運動場's four plots; plots off the island not
        counted, at least two sides of trees), and the open plot kept free in front of it (its way in) has tree plots on every other side but one at most too; a park
        whose way in opens onto open ground or a street stays. Given up:
        its plots are woods (c.fpk; the trees of wood(), from the plot's own stream), nothing of it is drawn, and a tap there finds the forest, not the park
        (c.useOff, the app's own mark for a lot use that is not drawn). The open plot in front of it is woods too, unless a house or a landmark stands beside it.
        A 祠 is treated as a park (review: 「祠とかも森の中に置かないで」). A 家庭菜園, a yard, a car park, a bicycle port and a bus stop stay as they are.
Applies after the forest chain without fix_forestside.py:  body -> fix_forest.py --variant N -> fix_forest2.py -> fix_forestfloor.py -> fix_forestpark.py
usage: fix_forestpark.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_SET = "const DNDOOR=new Set();"
B_SET = ("/* [forestpark] 深い森: the tree plots on the way from a front door to a street, and at the top and the foot of a flight of steps, are open lawn (c.fway), a scrap of fewer than 4 tree plots keeps the town's ordinary trees (c.fsm), and a 児童公園, 運動場 or 祠 the woods close in is woods (c.fpk) */"
         "if(T.fx.has('forest')){const D4=[[1,0],[-1,0],[0,1],[0,-1]],at=(c,a,b)=>C[c.i+a]?.[c.j+b],rd=c=>c.t==='road'&&!c.rail,tp=c=>c.t==='grass'&&c.o?.k==='t',\n"
         "      /* the flights: a landmark's (STAIRS) and the town's (LSTAIR), each from its top plot to its foot's */\n"
         "      FLT=[...[...STAIRS].filter(([c])=>typeof c==='object').map(([c,f])=>[c,at(c,f.a,f.b)]),...LSTAIR.map(({c,a,b})=>[c,at(c,a,b)])].filter(f=>f[1]),\n"
         "      wk=c=>!isW(c)&&!c.use&&!c.bsn&&!c.wet&&!c.rail&&!c.pond&&c.t!=='field'&&c.o?.k!=='lm',\n"
         "      way=s=>{if(!wk(s))return;if(tp(s))s.fway=1;const d=new Map([[s,0]]),pv=new Map(),dn=new Set();for(;;){let u=null;d.forEach((x,c)=>{if(!dn.has(c)&&(!u||x<d.get(u)))u=c});if(!u)return;\n"
         "          if(rd(u)){for(let c=u;c;c=pv.get(c))if(tp(c))c.fway=1;return}dn.add(u);\n"
         "          D4.forEach(([a,b])=>{const v=at(u,a,b);if(!v||dn.has(v)||!wk(v)||Math.abs(topY(v)-topY(u))>.05&&!FLT.some(f=>f[0]===u&&f[1]===v||f[0]===v&&f[1]===u))return;\n"
         "            const x=d.get(u)+(tp(v)&&!v.fway?3:v.o?.k==='b'?2:1);if(!(d.get(v)<=x)){d.set(v,x);pv.set(v,u)}})}};\n"
         "    L.all.forEach(c=>{delete c.fway;delete c.fpk;delete c.fsm});L.all.forEach(h=>{if(h.o?.k!=='b')return;const n=at(h,...doorOf(h));if(n)way(n)});FLT.forEach(f=>f.forEach(c=>{if(tp(c))c.fway=1}));\n"
         "    /* no scraps of forest: tree plots (off the ways) joined edge to edge in a group of fewer than 4 are no woods (c.fsm): they keep the town's ordinary trees */\n"
         "    {const sn=new Set();L.all.forEach(c=>{if(sn.has(c)||!tp(c)||c.fway)return;const G=[c];sn.add(c);for(let k=0;k<G.length;k++)D4.forEach(([a,b])=>{const n=at(G[k],a,b);if(n&&!sn.has(n)&&tp(n)&&!n.fway){sn.add(n);G.push(n)}});\n"
         "      if(G.length<4)G.forEach(g=>{g.fsm=1})})}\n"
         "    /* shut(S,Q,k): the plots S have woods plots (tree plots that are no scrap; or the plots Q) on every side but k at most, and on two at least (plots off the island are no side) */\n"
         "    const shut=(S,Q,k)=>{let n4=0,w4=0;S.forEach(c=>D4.forEach(([a,b])=>{const n=at(c,a,b);if(!n||isW(n)||S.includes(n))return;n4++;if(tp(n)&&!n.fsm||Q.includes(n))w4++}));return w4>=2&&w4>=n4-k};\n"
         "    L.all.forEach(c=>{const u=c.use;if(!u||u.k!=='park'&&u.k!=='hok'&&!(u.k==='gnd'&&u.a))return;const Q=u.k==='gnd'?[c,at(c,1,0),at(c,0,1),at(c,1,1)]:[c],F=L.all.filter(n=>n.uw?.includes(c));\n"
         "      if(!shut(Q,[],Q.length>1?2:1)||!F.every(n=>shut([n],Q,1)))return;Q.forEach(q=>{q.fpk=1;q.useOff=1});\n"
         "      F.forEach(n=>{if(n.t==='grass'&&!n.o&&!n.use&&!FLT.some(f=>f.includes(n))&&!D4.some(([a,b])=>['b','lm'].includes(at(n,a,b)?.o?.k)))n.fpk=1})})}\n"
         "    ") + A_SET
A_FST = "c.t==='grass'&&c.o?.k==='t',FSE=c=>"
B_FST = "c.t==='grass'&&(c.o?.k==='t'&&!c.fway&&!c.fsm||!!c.fpk)/* [forestpark] not a way's plot, not a scrap; a park given up */,FSE=c=>"
A_TREE = "else if(o.k==='t'){/* a crown never reaches over a neighbouring house"
B_TREE = "else if(o.k==='t'&&!c.fway/* [forestpark] a way's plot is open lawn */){/* a crown never reaches over a neighbouring house"
A_LOT = "if((DK=dnDraw(c,x0,ty,z0))!==true&&!winter){"
B_LOT = "if(c.fpk)/* [forestpark] */wood(c,x0,ty,z0);else " + A_LOT
A_TAP = "if(ok==='t'&&T.fx.has('forest'))return 'forest';"
B_TAP = "if(ok==='t'&&!c.fway/* [forestpark] */&&T.fx.has('forest'))return 'forest';"
A_CAM = "if(f.includes('forest'))return atTop(cells(c=>c.o&&c.o.k==='t'))||mid();"
B_CAM = "if(f.includes('forest'))return atTop(cells(c=>c.o&&c.o.k==='t'&&!c.fway/* [forestpark] */))||mid();"
PAIRS = [(A_SET, B_SET), (A_FST, B_FST), (A_TREE, B_TREE), (A_LOT, B_LOT), (A_TAP, B_TAP), (A_CAM, B_CAM)]

def patch(t):
    if '[forestpark]' in t:
        sys.exit('already applied')
    if 'function wood(' not in t:
        sys.exit('refusing: apply fix_forest.py first (wood() not found)')
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]}')
        t = t.replace(a, b)
    return t

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print(f'ok: {len(PAIRS)} anchors found exactly once'); sys.exit(0)
    if not a.o:
        sys.exit('give -o OUT, or --check')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write into ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)
