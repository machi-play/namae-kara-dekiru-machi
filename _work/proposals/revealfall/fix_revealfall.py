#!/usr/bin/env python3
"""ぽよん（町ができるときの動き）で、植物・柵・街灯・駐車場の車・りんご園の人がおかしな落ち方をする 12 件を直す (review/fall_audit.md).

v1: 植物はその場で育つ - what a plant, a fence, a visitor or a lamp is made of is tagged as it is built (the reveal's RVT tags), instead of the reveal
    guessing a plant from its material:
    - plant ids (RVPL): every fruit tree of the orchards (apple, mikan, yuzu, biwa, anzu, sumomo, kurumi) with its fruit, blossom and bags, each culm of
      the bamboo grove, the pear trellis with its trees (one piece a cell), and each plant of a named-flower garden (peony, orchid, ume, hydrangea and the
      proposal kinds: rose, fuyo, ...: every bush / tree / clump / rose / plant / hedge / arch / fence a kind draws) grow in place from their own foot
      once the town has come down, as one piece, like the town's trees;
    - object ids (RVOB): the 児童公園's pipe fence (posts and both rails) comes down as one piece;
    - person ids (RVPP): the apple orchard's visitors pop up in place like the town's people;
    - the street lamp's parts (pole, head, globe) move as one about one foot, and its lit bulb (RVLB) with them; the 月極駐車場's cars (instanced car
      models) pop up in place like the other parked cars.
    A tagged piece is never kept still as a grass tuft or a low thing; real ground details (tufts, paving, beds' soil and kerbs) stay as they are.
    Every insertion keeps the file's line count (no new lines).
usage: fix_revealfall.py --check [--src IN] | [--variant 1] [--src IN] -o OUT   (never writes into /home/user/name-town/)
order with the rose proposal: main -> sunflower/fix_rose.py --variant 3 -> this script (or this script first; both work)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


# ---- build side: the tags ----
BUILD = [
    # the tag ranges and the helpers (one id per thing; nested plant calls keep the outer plant's id)
    ("const RVSN=65535,RVGR=65534;",
     "const RVSN=65535,RVGR=65534;/* [revealfall] ids for one thing each, so the reveal moves it as one piece whatever its material: RVPL+n a plant (grows in place),"
     " RVOB+n a made thing (comes down as one), RVPP+n a figure (pops up in place); RVLB a lamp's lit bulb (moves with its lamp). rvAs(b,f): f's parts get a new id of kind b"
     " (a plant drawn inside a plant keeps the outer one's) */let RVN=0;const RVPL=256,RVOB=20736,RVPP=41216,RVLB=65533,rvNew=b=>b+(RVN++%20480),"
     "rvAs=(b,f)=>{const r0=RVT;if(b<RVLB){if(b===RVPL&&r0>=RVPL&&r0<RVOB)return f();b=rvNew(b)}RVT=b;try{return f()}finally{RVT=r0}};"),
    ("R3.buildGen=function*(T){WT.yc=0;RVT=0;", "R3.buildGen=function*(T){WT.yc=0;RVT=0;RVN=0;"),
    # instanced models whose parts are one thing: the street lamp, the car models
    ("const PLANT=/^(oak|fat|pineA|pineB|bush|bushL|autumn|wt:)/;",
     "const PLANT=/^(oak|fat|pineA|pineB|bush|bushL|autumn|wt:)/;/* [revealfall] a lamp's and a car's parts move as one thing about one foot (one: the copy's batch) */const ONE=/^(lamp$|car_)/;let IGID=0;"),
    ("im.userData.plant=PLANT.test(e.k);",
     "im.userData.plant=PLANT.test(e.k);if(ONE.test(e.k)){im.userData.one=e.gid||(e.gid=++IGID);if(/^car_/.test(e.k))im.userData.car=1}"),
    # the street lamp's lit bulb
    ("if(lit){put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false}));",
     "if(lit){rvAs(RVLB,()=>put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false})));"),
    # りんご園: each tree with its blossom, fruit and bags; each visitor
    ("[.25,.75].forEach(u=>{const [x,z]=P(u+(q()-.5)*.02,v+(q()-.5)*.02),CL=oc(x,z,GY);CLs.push([x,z]);",
     "[.25,.75].forEach(u=>rvAs(RVPL,()=>{const [x,z]=P(u+(q()-.5)*.02,v+(q()-.5)*.02),CL=oc(x,z,GY);CLs.push([x,z]);"),
    ("if(autumn)fruitOn(CL,13,FC,.02,-.6,.5)})});", "if(autumn)fruitOn(CL,13,FC,.02,-.6,.5)}))});"),
    ("const visitor=(x,y0,z,ry,col,opt={})=>{", "const visitor=(x,y0,z,ry,col,opt={})=>rvAs(RVPP,()=>{"),
    ("ball(bx+.007,y0+.069,bz+.004,.011,opt.bk)}};", "ball(bx+.007,y0+.069,bz+.004,.011,opt.bk)}});"),
    # the other orchards: each tree with its crown, blossom and fruit (bare in winter)
    ("S.pts.forEach(([u,v])=>{const px=x0-.5+u,pz=z0-.5+v;", "S.pts.forEach(([u,v])=>rvAs(RVPL,()=>{const px=x0-.5+u,pz=z0-.5+v;"),
    ("if(inM(a,b))dots(n,col,.02)})})}", "if(inM(a,b))dots(n,col,.02)})}))}"),
    # 梨棚: the trellis and its trees, one piece a cell
    ("if(K==='nashi'){", "if(K==='nashi'){const r0n=RVT;RVT=rvNew(RVPL);"),
    ("top-.016-.019,z0-.36+q()*.72),o.fc)}", "top-.016-.019,z0-.36+q()*.72),o.fc);RVT=r0n}"),
    # 竹林: each culm with its leaves
    ("for(let k=0;k<16;k++){const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55",
     "const r0b=RVT;for(let k=0;k<16;k++){RVT=rvNew(RVPL);const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55"),
    ("        const q2=rng(o.sd+1);", "        RVT=r0b;const q2=rng(o.sd+1);"),
    # 児童公園: the pipe fence (both rails and the posts)
    ("[.035,.065].forEach(y=>{Bx(.868,.008,.008,0,g+y,-.43,FC,false);", "const r0f=RVT;RVT=rvNew(RVOB);[.035,.065].forEach(y=>{Bx(.868,.008,.008,0,g+y,-.43,FC,false);"),
    ("].forEach(([s,t])=>Cy(.006,.078,8,s,g,t,FC));", "].forEach(([s,t])=>Cy(.006,.078,8,s,g,t,FC));RVT=r0f;"),
    # named-flower gardens: each plant a kind draws
    ("function gdnDraw(c,x0,ty,z0){c.gdn=1;gdnKinds()[T.gk].draw(GDS_.get(c),x0,ty,z0,rng(c.i*977+c.j*131+7))}",
     "function gdnDraw(c,x0,ty,z0){c.gdn=1;const K=gdnKinds()[T.gk];/* [revealfall] each plant a kind draws (a bush, a tree, a clump, a rose, a plant, a hedge, an arch or a fence of roses) is one plant for the reveal */"
     "['bush','tree','clump','rose','plant','hedge','arch','fence'].forEach(n=>{const f=K[n];if(typeof f==='function')K[n]=function(...a){return rvAs(RVPL,()=>f.apply(this,a))}});"
     "K.draw(GDS_.get(c),x0,ty,z0,rng(c.i*977+c.j*131+7))}"),
]

# ---- reveal side: what the tags mean ----
REVEAL = [
    # pieces with an id join only their own thing (below), never by touching; a lamp's bulb joins nothing
    ("if(ta!==tb||ta===RVSN)continue;", "if(ta!==tb||ta===RVSN||ta>=RVPL&&ta<=RVLB)continue;"),
    ("    const cls=new Map();A.forEach((it,k)=>{",
     "    /* [revealfall] the pieces of one thing (one id) are one object, touching or not, however wide */{const fi=new Map();A.forEach((it,k)=>{const t=it.c?.tg||0;if(t<RVPL||t>=RVLB)return;const j=fi.get(t);if(j===undefined){fi.set(t,k);return}"
     "const ra=f(j),rb=f(k);if(ra!==rb){par[rb]=ra;box[ra].union(box[rb])}})}\n"
     "    const cls=new Map();A.forEach((it,k)=>{"),
    ("gr:c.its.every(it=>it.c?.tg===RVGR)})}",
     "gr:c.its.every(it=>it.c?.tg===RVGR),pl:c.its.every(it=>it.c?.tg>=RVPL&&it.c.tg<RVOB),pp:c.its.every(it=>it.c?.tg>=RVPP&&it.c.tg<RVLB),lb:c.its.every(it=>it.c?.tg===RVLB)})}"),
    # a lamp's or a car's parts: one object about the foot of the whole copy
    ("bb.copy(g.boundingBox).applyMatrix4(wm);const[g0,g1]=gRange(bb);",
     "bb.copy(g.boundingBox).applyMatrix4(wm);if(im.userData.one){const q=im.userData.one+'_'+i;let o=OG.get(q);if(!o)OG.set(q,o={bb:new THREE.Box3(),grp:[],car:!!im.userData.car});o.bb.union(bb);o.grp.push({im,i,wm,inv});any=1;continue}const[g0,g1]=gRange(bb);"),
    ("const iu=[],isave=[],fp=new Map();", "const iu=[],isave=[],fp=new Map(),OG=new Map();"),
    ("    {const ps=[...fp.values()],par=ps.map((_,k)=>k)",
     "    /* [revealfall] the copy as a whole stays (flat by a higher ground, under or over it) or moves, about its own foot */OG.forEach(o=>{const b=o.bb,[g0,g1]=gRange(b);if(b.max.y<=g1+.07||b.min.y<g0-.3||b.min.y>g1+2.6)return;iu.push({P:foot(b),grp:o.grp,one:1,car:o.car})});\n    {const ps=[...fp.values()],par=ps.map((_,k)=>k)"),
    ("units.forEach(u=>{u.plant=u.lo||u.gr||u.pv.children.length>0&&u.pv.children.every(plantObj)&&onG(u.P)});",
     "units.forEach(u=>{u.plant=u.lo||u.gr||(u.pl?onG(u.P):!u.pp&&u.pv.children.length>0&&u.pv.children.every(plantObj)&&onG(u.P))});"),
    # figures and parked cars on the ground pop up in place once the drop has passed them; a lamp's bulb takes its lamp's foot, order and move
    ("    /* people and parked cars on what drops pop up once it has settled;",
     "    /* [revealfall] a figure built in the town (a visitor) and a car of the car park pop up in place when the drop reaches them, as the people on what drops do;"
     " a lit bulb moves exactly as its lamp */units.forEach(u=>{if(u.pp)u.t0=u.k*S+D});iu.forEach(v=>{if(v.car)v.t0=v.k*S+D});"
     "units.forEach(u=>{if(!u.lb)return;let m=null,bd=.3;iu.forEach(v=>{if(!v.one||v.car)return;const d=Math.hypot(v.P.x-u.P.x,v.P.z-u.P.z);if(d<bd){bd=d;m=v}});if(m){u.P=m.P;u.k=m.k;u.plant=m.plant}});\n"
     "    /* people and parked cars on what drops pop up once it has settled;"),
    ("const pose=(M,u,t,o)=>{const P=u.P;",
     "const pose=(M,u,t,o)=>{const P=u.P;/* [revealfall] popping up in place about its own foot */if(u.t0!=null){const q=(t-u.t0)/.28;if(q<=0)return false;if(q>=1)return 2;const e=pop(q);"
     "o.makeTranslation(P.x,P.y,P.z).multiply(M.a.makeScale(e,e,e)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));return true}"),
]


def apply(t, v=1):
    for a, b in BUILD + REVEAL:
        # one-line anchors only gain text on their own line, except the two reveal blocks that start a new line; keep the line count: fold those back
        t = rep(t, a, b.replace('\n', ''))
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--variant', type=int, default=1, choices=[1])
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        u = apply(t, 1)
        assert u.count('\n') == t.count('\n')
        print('check ok', [1])
        return
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()
