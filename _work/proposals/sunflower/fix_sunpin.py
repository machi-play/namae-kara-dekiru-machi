#!/usr/bin/env python3
"""ひまわり 案1: the guide's pin and card for 庭先のひまわり (user: 「吹き出しがちゃんとそこを示すように」).
Applied on top of fix_sunflower_sun.py (which it applies first, unless --no-sun).
 - pin: a flower that grows as single plants (GDK: the sunflowers, and as well the main file's hydrangea, peony, orchid, ume ...) takes the town's flowers away
   (no c.fld / c.flw), so the name card's chip fell through to mid(), the town's middle cell, usually a house. Now each garden lot keeps the box of what its
   kind drew there (c.gdB, collected in put() while gdnDraw runs), and the chip's card (and the opening guide's stop) points at the top of one plant of the
   garden lot nearest the middle: of its upper parts (a sunflower's head, a bush's crown) the one nearest the middle of its plants (c.gdP); the tail reaches it. With nothing drawn (sunflowers in winter) it points at the garden lot itself
 - card: 庭先のひまわり gets its own card (gdn_sun) instead of the flower field's; the chip and a tap on a sunflower open it. Other garden kinds keep the 花畑 card
usage: fix_sunpin.py --check | [--src IN] [--no-sun] -o OUT   (never writes inside /home/user/name-town/)"""
import os, sys, argparse
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import gardencore as G
import fix_sunflower_sun as SUN
rep = G.rep
TOWN = '/home/user/name-town'

# 庭先のひまわり: two short sentences for each season (案1; 案2 and 案3 are in the report)
CARD_SUN = ("gdn_sun:{t:'庭先のひまわり',l:[['!冬','日あたりのよい家のかべぎわに、ひまわりが一列にならんでいます。'],"
            "['夏','せの高い花が、みんなそろって朝日のほうを向いています。'],"
            "['秋','秋になると、花は茶色くなって、おもたそうに下を向きます。'],"
            "['春','春はまだ、葉っぱをひろげた小さななえです。'],"
            "['冬','冬のあいだ、ひまわりはおやすみです。']]},\n")

def apply(t, sun=True):
    if sun:
        t = SUN.apply(t)
    # the box of what is drawn while GBX is set
    t = rep(t, "const greenish=c=>",
            "let GBX=null;/* [sunpin] while a garden lot is drawn: the box of all it adds */const greenish=c=>")
    t = rep(t, "b.g.push(clean(g));if(RVT)",
            "if(GBX){g.computeBoundingBox();GBX.B.union(g.boundingBox);GBX.L.push(g.boundingBox.clone())}b.g.push(clean(g));if(RVT)")
    t = rep(t, "K.draw(GDS_.get(c),x0,ty,z0,rng(c.i*977+c.j*131+7))}",
            "GBX={B:new THREE.Box3(),L:[]};try{K.draw(GDS_.get(c),x0,ty,z0,rng(c.i*977+c.j*131+7))}finally{c.gdB=GBX.B.isEmpty()?null:GBX.B;c.gdP=null;/* the pin: the top of the part nearest the middle among the upper parts (a sunflower's head, a bush's crown) */if(c.gdB){const B=c.gdB,m=B.getCenter(new THREE.Vector3()),hy=B.min.y+.8*(B.max.y-B.min.y);let bd=1e9;GBX.L.forEach(b=>{if(b.max.y<hy)return;const e=b.getCenter(new THREE.Vector3()),d=Math.hypot(e.x-m.x,e.z-m.z);if(d<bd){bd=d;c.gdP=[e.x,b.max.y,e.z]}})}GBX=null}}")
    # the chip's pin: on the plants of a garden lot (the one nearest the middle), near the top over their middle; else the garden lot
    t = rep(t, "if(f.includes('flowers')||e.sflk)return at(cells(c=>c.fld))",
            "/* [sunpin] a flower grown as single plants: on its plants */if((f.includes('flowers')||e.sflk)&&T.gk){const c=rep(cells(c=>c.gdB));"
            "if(c){const P=c.gdP||c.gdB.getCenter(new THREE.Vector3()).setY(c.gdB.max.y).toArray(),V0=new THREE.Vector3(...P),g=fixed(P);g.bb=()=>new THREE.Box3(V0.clone(),V0.clone()).applyMatrix4(world.matrixWorld);return g}"
            "const g=at(cells(c=>c.gdn));if(g)return g}\n      if(f.includes('flowers')||e.sflk)return at(cells(c=>c.fld))")
    # its card
    t = rep(t, "      flowers:{t:'花畑',l:[", "      " + CARD_SUN + "      flowers:{t:'花畑',l:[")
    t = rep(t, "for(const k of ['birds','boats','flowers',",
            "if((f.includes('flowers')||e.sflk)&&!f.includes('birds')&&!f.includes('boats')&&T.gk&&CARD['gdn_'+T.gk])return 'gdn_'+T.gk;/* [sunpin] */\n      for(const k of ['birds','boats','flowers',")
    t = rep(t, "if(c.fld||c.flw){const f=R3.flOf(c);if(f)return 'fl_'+f}",
            "if(c.fld||c.flw){const f=R3.flOf(c);if(f)return 'fl_'+f}\n      /* [sunpin] a plant of a garden that has its own card */if(c.gdB&&T.gk&&CARD['gdn_'+T.gk]&&c.gdB.clone().expandByScalar(.02).containsPoint(p))return 'gdn_'+T.gk;")
    t = rep(t, "/^fl_/.test(k)?'flowers':", "/^fl_/.test(k)?'flowers':/^gdn_/.test(k)?'flowers':")
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=G.MAIN)
    p.add_argument('-o')
    p.add_argument('--no-sun', action='store_true', help='only the pin and card parts, on IN as it is')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t, not a.no_sun)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t, not a.no_sun))
    print('wrote', o)
