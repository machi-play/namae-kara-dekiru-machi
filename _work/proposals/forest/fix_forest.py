#!/usr/bin/env python3
"""深い森 looks like a forest (later_list 296).
Today a forest town draws its tree plots like any lot: one or two lollipop trees each, on the bright lawn, so the woods read as a sparse orchard.
Each variant draws every tree plot of a forest town (fx 'forest') as a piece of woods, after a real Japanese forest:
  1 雑木林: a satoyama coppice of コナラ・クヌギ (with ヤマザクラ in spring, モミジ in autumn): up to six broadleaf trees of mixed heights per plot,
    scattered, crowns touching and overlapping; ササ and low shrubs under them; a 林縁 of shrubs where the woods meet the town; leaf-litter floor
  2 杉の植林: tall straight 杉 planted in rows a third of a plot apart, all about one age, a lower row where a full one would reach out of the woods;
    a few ferns between the rows; dark needle-litter floor
  3 鎮守の森: evergreen クスノキ・シイ; on most plots one big old tree over smaller ones, アオキ shrubs under them, the same 林縁; moss-green floor
Only the drawing changes: the town's layout, its random draws and every other plot are as before.
usage: fix_forest.py --variant 1|2|3 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

# --- the floor (every variant): the plot's top is darker under the trees, half as dark on a plot at the edge of the woods ---
A_CAP = "const capC=c=>{if(c.t==='sand')"
FLOOR = {1: ("leaf litter (落ち葉)", "{'春':'#76763e','夏':'#4f5a2c','秋':'#8a5a30'}", ".7"),
         2: ("needle litter (杉の落ち葉)", "{'春':'#6b5236','夏':'#6b5236','秋':'#6b5236'}", ".7"),
         3: ("moss (苔)", "{'春':'#4f7a3a','夏':'#45682f','秋':'#5a6a34'}", ".65")}
def cap(v):
    what, col, k = FLOOR[v]
    return ("/* [forest] 深い森: in a forest town every plot of lawn with trees is a piece of woods (wood()). FST: such a plot; FSE: the sides where the woods stop\n"
            "       (no woods plot on the same level next to it); WTR: the trunks standing so far, by plot, so trunks in plots side by side keep apart too */\n"
            "    const FST=c=>!!c&&T.fx.has('forest')&&c.t==='grass'&&c.o?.k==='t',FSE=c=>[[1,0],[-1,0],[0,1],[0,-1]].filter(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return !FST(n)||Math.abs(topY(n)-topY(c))>.001}),WTR=new Map();\n"
            f"    /* [forest] the floor under the trees: {what}, half as dark on a plot at the edge of the woods; snow in winter as everywhere */\n"
            f"    const capC=c=>FST(c)&&!winter?mix(capC0(c),{col}[T.season],FSE(c).length?{k}*.55:{k}):capC0(c),capC0=c=>{{if(c.t==='sand')")

# --- the plot: a woods plot is drawn by wood() ---
A_PLOT = "else if(o.k==='t'){/* a crown never reaches over a neighbouring house"
B_PLOT = "else if(o.k==='t'&&FST(c))wood(c,x0,ty,z0);\n      " + A_PLOT

# --- wood(): shared placement rules, then the variant's planting ---
A_WOOD = "    /* ---- landmarks ---- */"
HEAD = {
 1: "    /* [forest] 案1 雑木林 (a satoyama coppice of コナラ・クヌギ, ヤマザクラ in spring, モミジ in autumn): up to six broadleaf trees of mixed heights per plot, scattered (never a grid), crowns touching\n"
    "       and overlapping across plots; ササ and low shrubs under them, and a 林縁 of shrubs along each side where the woods meet the open town. Winter: the app's winter trees (bare and evergreen) */\n",
 2: "    /* [forest] 案2 杉の植林 (a cedar plantation): tall straight 杉 of one age in rows a third of a plot apart (the rows run on across plots); where a full tree would reach out of the woods\n"
    "       a lower one stands instead (the plantation's edge row), else none; a few ferns between the rows. Evergreen in every season; in winter the app's snow lies on the tiers */\n",
 3: "    /* [forest] 案3 鎮守の森 (evergreen クスノキ・シイ, a ケヤキ among them): on most plots one big old tree over smaller ones, アオキ shrubs under them, and a 林縁 of shrubs along each side\n"
    "       where the woods meet the open town; the new leaves light in spring, a few yellowing crowns in autumn, still green in winter (the app's snow lies on top) */\n",
}
COMMON = (
 "    /* every plant keeps out of the plots next to it except woods on its own level: no crown reaches over a road, a building, a landmark, a lot use, higher ground or the island's rim\n"
 "       (4 cm clear of the solid ones, and 30 cm of open ground along a building or a landmark, whose door may face the woods), trunks keep apart (also from the trunks of the plots\n"
 "       next to it), and nothing stands on a flight of steps */\n"
 "    function wood(c,x0,ty,z0){const q=rng(T.seed^(c.i*7919+c.j*104729)),S=T.season,E=FSE(c),open=(a,b)=>!E.some(e=>e[0]===a&&e[1]===b),\n"
 "        pad=(a,b,r)=>{const n=C[c.i+a]?.[c.j+b];return n&&n.o&&(n.o.k==='b'||n.o.k==='lm')?Math.max(.04,.3-r):!n||!!n.o&&n.o.k!=='t'||!!n.use||topY(n)>topY(c)+.001?.04:0},near=[],mine=[],low=[];\n"
 "      for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)near.push(...(WTR.get(C[c.i+a]?.[c.j+b])||[]));WTR.set(c,mine);\n"
 "      /* may a plant with crown reach r and foot radius tr stand at (u,v) of the plot (0..1 across it)? */\n"
 "      const fits=(u,v,r,tr)=>{for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const d=a>0?1-u:a<0?u:b>0?1-v:v;if(d<(open(a,b)?tr:r+pad(a,b,r)))return false}\n"
 "          for(const [a,b] of [[1,1],[1,-1],[-1,1],[-1,-1]]){const n=C[c.i+a]?.[c.j+b];if(!open(a,0)||!open(0,b)||FST(n)&&Math.abs(topY(n)-topY(c))<.001)continue;if(Math.hypot(a>0?1-u:u,b>0?1-v:v)<r+pad(a,b,r))return false}\n"
 "          return !onSteps(x0-.5+u,z0-.5+v,Math.max(tr,.06))},\n"
 "        /* trunks: crowns may overlap, but no trunk stands inside another tree's crown */\n"
 "        apart=(u,v,r)=>near.concat(mine).every(p=>Math.hypot(p[0]-(x0-.5+u),p[1]-(z0-.5+v))>=Math.max(.2,.62*(p[2]+r))),\n"
 "        /* low plants: off every trunk, and not one inside another */\n"
 "        clear=(u,v,r)=>near.concat(mine).every(p=>Math.hypot(p[0]-(x0-.5+u),p[1]-(z0-.5+v))>=r+.05)&&low.every(p=>Math.hypot(p[0]-u,p[1]-v)>=.6*(p[2]+r)),\n"
 "        TREE1,\n"
 "        low1=(m,u,v,f,col)=>{low.push([u,v,f/2]);inst(m,x0-.5+u,ty,z0-.5+v,q()*6.283,fitS(m,f),col)};\n"
)
EDGE = (
 "      /* the 林縁: shrubs along each side where the woods meet the open town (not along a building or a landmark, whose door may face that way) */\n"
 "      E.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(n&&n.o&&(n.o.k==='b'||n.o.k==='lm'))return;for(const t of [.2,.5,.8]){const f=.2+q()*.06,r=f/2,e=r+.045,w=t+(q()-.5)*.1,\n"
 "          u=a>0?1-e:a<0?e:w,v=b>0?1-e:b<0?e:w;if(fits(u,v,r,r)&&clear(u,v,r))low1('bushL',u,v,f,US)}});\n"
)
UNDER = (
 "      /* under the trees */\n"
 "      for(let k=0;k<14&&low.length<NLOW;k++){const m=q()<.5?'bush':'bushL',f=.2+q()*.14,u=q(),v=q();if(fits(u,v,f/2,f/2)&&clear(u,v,f/2))low1(m,u,v,f,US)}}\n"
)
BODY = {
 1: (
  "      const LF={'春':['#a6d26a','#8cc45a','#b7da7c','#78b552','#f2b8c9'],'夏':['#4f9a45','#3f8a3c','#5aa64e','#2f7035','#6aa84a'],'秋':['#c98a3a','#b0702e','#d9a441','#8f8a3a','#c2452d'],'冬':[]}[S],\n"
  "        US={'春':'#7fb653','夏':'#3d7d3a','秋':'#7f873a','冬':'#6f8a5e'}[S],NLOW=4;\n"
  "      for(let k=0,n=0;k<50&&n<7;k++){const m=q()<.55?'oak':'fat',h=.6+q()*.62,sc=fitS(m,0,h),r=Math.max(MODELS[m].R*sc,winter?.38*h:0),u=q(),v=q(),col=LF[q()<.1?4:Math.floor(q()*4)];\n"
  "        if(fits(u,v,r,.08)&&apart(u,v,r)){tree1(m,u,v,h,r,col,c.i*31+c.j*17+k);n++}}\n" + EDGE + UNDER),
 2: (
  "      const US=winter?'#5c7552':'#4a7a3a',NLOW=3;\n"
  "      for(let i=0;i<3;i++)for(let j=0;j<3;j++){const u=(i+.5)/3+(q()-.5)*.05,v=(j+.5)/3+(q()-.5)*.05,h0=1.1+q()*.2;\n"
  "        for(const f of [1,.72]){const h=h0*f,r=MODELS.sugi.R*fitS('sugi',0,h);if(fits(u,v,r,.06)&&apart(u,v,r)){tree1(u,v,h,r);break}}}\n"
  "      for(let k=0;k<10&&low.length<NLOW;k++){const f=.14+q()*.06,u=q(),v=q();if(fits(u,v,f/2,f/2)&&clear(u,v,f/2))low1('bush',u,v,f,US)}}\n"),
 3: (
  "      const LF={'春':['#2f6b3a','#3a7a42','#9fc65a','#b9d36e'],'夏':['#2f6b3a','#3a7a42','#285c34','#4d8a48'],'秋':['#2f6b3a','#3a7a42','#285c34','#b8902e'],'冬':['#38573e','#3f6145','#33503a','#46684a']}[S],\n"
  "        US=winter?'#2f5234':'#2c5a32',NLOW=2,BIG=q()<.75;\n"
  "      for(let k=0,n=0;k<40&&n<4;k++){const big=BIG&&!n&&k<12,m=big||q()<.5?'fat':'oak',h=big?1.4+q()*.5:.6+q()*.3,sc=fitS(m,0,h),r=MODELS[m].R*sc,u=q(),v=q(),col=LF[Math.floor(q()*4)];\n"
  "        if(fits(u,v,r,.08)&&apart(u,v,r)){tree1(m,u,v,h,r,col);n++}}\n" + EDGE + UNDER),
}
TREE1 = {1: "tree1=(m,u,v,h,r,col,sd)=>{const x=x0-.5+u,z=z0-.5+v;mine.push([x,z,r]);if(winter)WT.cell(h/.66,x,ty,z,sd);else inst(m,x,ty,z,q()*6.283,fitS(m,0,h),col)}",
         2: "tree1=(u,v,h,r)=>{const x=x0-.5+u,z=z0-.5+v;mine.push([x,z,r]);inst('sugi',x,ty,z,q()*6.283,fitS('sugi',0,h))}",
         3: "tree1=(m,u,v,h,r,col)=>{const x=x0-.5+u,z=z0-.5+v;mine.push([x,z,r]);inst(m,x,ty,z,q()*6.283,fitS(m,0,h),col)}"}
def wood(v):
    return HEAD[v] + COMMON.replace('TREE1', TREE1[v]) + BODY[v] + A_WOOD

# --- 案2 only: the 杉 model (KayKit-like tiers, like the app's pineB, narrow and dark), and it grows in the reveal like the other trees ---
A_MODEL = "    /* street light: curved arm toward -x */"
B_MODEL = ("    /* [forest] 杉 for a cedar plantation (案2): a straight trunk and five narrow dark tiers, about 1 tall; each tier a cone on a shallow cone underside (7 sides, no flat face) */\n"
           "    {const st=(r,h,y)=>new THREE.LatheGeometry([new THREE.Vector2(.001,0),new THREE.Vector2(r,-.035),new THREE.Vector2(.001,h)],7).translate(0,y+.035,0);\n"
           "      reg('sugi',[[cy(.03,.045,.5,6,0,0,0),'#6b4a33'],[st(.17,.3,.22),'#2e5b3c'],[st(.15,.28,.38),'#336340'],[st(.125,.26,.53),'#2e5b3c'],[st(.095,.22,.67),'#336340'],[st(.065,.2,.8),'#2e5b3c']])}\n"
           + A_MODEL)
A_PLANT = "const PLANT=/^(oak|fat|pineA|pineB|bush|bushL|autumn|wt:)/;"
B_PLANT = "const PLANT=/^(oak|fat|pineA|pineB|sugi|bush|bushL|autumn|wt:)/;"

def apply(t, v):
    R = [(A_CAP, cap(v)), (A_PLOT, B_PLOT), (A_WOOD, wood(v))]
    if v == 2:
        R += [(A_MODEL, B_MODEL), (A_PLANT, B_PLANT)]
    for a, _ in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
    for a, b in R:
        t = t.replace(a, b)
    return t

p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=[1, 2, 3])
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2, 3):
        apply(t, v)
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN):
    sys.exit('refusing: give -o, never the main file')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)
