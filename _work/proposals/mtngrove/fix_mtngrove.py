#!/usr/bin/env python3
"""fix_mtngrove: a 竹林 in a 山あい town no longer bites a flat block out of the mountain (later_list 297 「山の部分を削らない」).

  --variant 1  the grove's cells join the mountain's height field like open mountain ground; the bamboo stands on the slope
               (each culm and shoot on the lowest ground under its foot, 1.5 cm in), the mountain's trees keep clear of it as before
  --variant 2  in a 山あい town the grove is never put on the mountain (level 3 and up): it takes the lawn (level 1-2) nearest the
               mountain's foot; with no such lawn there is no grove
  --variant 3  as 2, but it takes the lawn farthest from the mountain, on the other side of the town

Every replacement must match exactly once.  --check only verifies the anchors.
usage: fix_mtngrove.py [--check] [--variant N] [--src IN] [-o OUT]
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
HERE = os.path.dirname(os.path.abspath(__file__))

BAM_OLD = """else if(o.k==='bam'){/* 竹林: a dense stand of tall, jointed culms with feathery tufts of leaves */const q=rng(o.sd),cul=winter?'#7aa35a':'#86b24e',lf=winter?'#7fae6a':T.season==='秋'?'#9fbf4a':'#5fa848';
        for(let k=0;k<16;k++){const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12,la=q()*6.283;
          const g=new THREE.CylinderGeometry(.011,.014,h,5);g.translate(0,h/2,0);g.rotateZ(lean);g.rotateY(la);g.translate(px,ty,pz);put(g,cul);
          for(let n=1;n<5;n++){const y=h*n/5,r=new THREE.CylinderGeometry(.016,.016,.012,5);r.translate(0,y,0);r.rotateZ(lean);r.rotateY(la);r.translate(px,ty,pz);put(r,shade(cul,.18),{},false)}
          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);bl.rotateZ(1.75+q()*.5);bl.rotateY(q()*6.283);bl.translate(0,yy,0);bl.rotateZ(lean);bl.rotateY(la);bl.translate(px,ty,pz);put(bl,(n+m)%3?lf:shade(lf,.14))}}
          }
        const q2=rng(o.sd+1);for(let k=0;k<5;k++){const tx=x0-.4+q2()*.8,tz=z0-.4+q2()*.8;if(!onSteps(tx,tz,.025))cone(.025,.06,4,tx,ty,tz,'#7a9a3a')}}
      """
BAM_NEW = """else if(o.k==='bam')bamStand(o,x0,z0,()=>ty);
      """
BAMFN_OLD = """if(T.ter==='山あい'){
      const MTN"""
BAMFN_NEW = """/* 竹林: a dense stand of tall, jointed culms with feathery tufts of leaves; yAt(x,z,r) the height a foot of radius r stands at (the cell's top, or [mtngrove] the mountain's slope under it) */
    const bamStand=(o,x0,z0,yAt)=>{const q=rng(o.sd),cul=winter?'#7aa35a':'#86b24e',lf=winter?'#7fae6a':T.season==='秋'?'#9fbf4a':'#5fa848';
        for(let k=0;k<16;k++){const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12,la=q()*6.283,ty=yAt(px,pz,.016);
          const g=new THREE.CylinderGeometry(.011,.014,h,5);g.translate(0,h/2,0);g.rotateZ(lean);g.rotateY(la);g.translate(px,ty,pz);put(g,cul);
          for(let n=1;n<5;n++){const y=h*n/5,r=new THREE.CylinderGeometry(.016,.016,.012,5);r.translate(0,y,0);r.rotateZ(lean);r.rotateY(la);r.translate(px,ty,pz);put(r,shade(cul,.18),{},false)}
          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);bl.rotateZ(1.75+q()*.5);bl.rotateY(q()*6.283);bl.translate(0,yy,0);bl.rotateZ(lean);bl.rotateY(la);bl.translate(px,ty,pz);put(bl,(n+m)%3?lf:shade(lf,.14))}}
          }
        const q2=rng(o.sd+1);for(let k=0;k<5;k++){const tx=x0-.4+q2()*.8,tz=z0-.4+q2()*.8;if(!onSteps(tx,tz,.025))cone(.025,.06,4,tx,yAt(tx,tz,.025),tz,'#7a9a3a')}};
    if(T.ter==='山あい'){
      const MTN"""

V1 = [
    # the grove's cells are open mountain ground (MSET): the field runs over them
    ("const open=(c,ls,st)=>(c.t==='grass'||c.tana)&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!TUN.has(c)&&!st(c)&&!ls.has(c)&&(!c.o||c.o.k==='t');",
     "/* [mtngrove] a 竹林 is open mountain ground too: the slope runs over it unbroken and the bamboo stands on it */const open=(c,ls,st)=>(c.t==='grass'||c.tana)&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.rail&&!c.fallc&&!TUN.has(c)&&!st(c)&&!ls.has(c)&&(c.o?.k==='bam'||!c.grv&&(!c.o||c.o.k==='t'));"),
    # the door flights treat it as open mountain as well
    ("mo=q=>T.ter==='山あい'&&q.e>=3&&q.t==='grass'&&!q.wet&&!q.pond&&!q.fld&&!q.bsn&&!q.grv&&!q.rail&&!q.fallc&&!TUN.has(q)&&!STAIRS.has(q)&&(!q.o||q.o.k==='t')&&",
     "mo=q=>T.ter==='山あい'&&q.e>=3&&q.t==='grass'&&!q.wet&&!q.pond&&!q.fld&&!q.bsn&&!q.rail&&!q.fallc&&!TUN.has(q)&&!STAIRS.has(q)&&(q.o?.k==='bam'||!q.grv&&(!q.o||q.o.k==='t'))&&"),
    # the mountain's trees keep out of the grove, as they kept out of its block before
    ("const keep=(x,z,R)=>{const D=R+.06,i=Math.floor(x+N/2),j=Math.floor(z+N/2),o=(a,b)=>{const n=C[i+a]?.[j+b];return !(n&&MSET.has(n))};",
     "/* [mtngrove] the ground a mountain tree may stand on: the open field, not the grove in it */const tGround=n=>!!n&&MSET.has(n)&&!n.grv;\n      const keep=(x,z,R)=>{const D=R+.06,i=Math.floor(x+N/2),j=Math.floor(z+N/2),o=(a,b)=>!tGround(C[i+a]?.[j+b]);"),
    ("if(!MSET.has(C[i]?.[j]))return false;", "if(!tGround(C[i]?.[j]))return false;"),
    ("if((a||b)&&!(n&&MSET.has(n))&&dRect", "if((a||b)&&!tGround(n)&&dRect"),
    # one drawing of the grove, on the flat or on the slope
    (BAM_OLD, BAM_NEW),
    (BAMFN_OLD, BAMFN_NEW),
    ("if(!c.tana)flushCell();RVT=RVGR;fuji(c,q);flushCell();RVT=0}}",
     "if(!c.tana)flushCell();RVT=RVGR;if(c.grv)bamStand(c.o,WX(c.i)+.5,WX(c.j)+.5,(x,z,r)=>footY(x,z,r)-.015);else fuji(c,q);flushCell();RVT=0}}"),
    # the comment on kept blocks
    ("Every other mountain cell\n       (a tunnel's hill, a paddy, a grove) keeps its block",
     "Every other mountain cell\n       (a tunnel's hill, an orchard) keeps its block"),
    ("/* hills stay green; the mountain's blocks (a tunnel's hill, a paddy, a grove) take the mountain's colours */",
     "/* hills stay green; the mountain's blocks (a tunnel's hill, an orchard) take the mountain's colours */"),
]

V2 = [
    ("const cand=all.filter(ok).map(c=>[c,score(c)+q()*1.2]).sort((a,b)=>b[1]-a[1]);if(!cand.length)return;",
     "const cand=all.filter(ok).map(c=>[c,score(c)+q()*1.2]).filter(e=>e[1]>-1e8).sort((a,b)=>b[1]-a[1]);if(!cand.length)return;"),
    ("if(T.fx.has('bamboo'))grove(0xba3b00,7,c=>c.e+(c.o?.k==='t'?1:0),",
     "/* [mtngrove] in a 山あい town the 竹林 grows on the lawn at the mountain's foot (level 1-2, the nearest to the slope), never on the mountain itself, which keeps its whole slope; with no such lawn there is none */\n"
     "  const MTF=T.ter==='山あい'?all.filter(c=>c.e>=3&&!isW(c)&&c.t!=='road'):null,dMt=c=>Math.min(99,...MTF.map(m=>Math.abs(m.i-c.i)+Math.abs(m.j-c.j)));\n"
     "  if(T.fx.has('bamboo'))grove(0xba3b00,7,MTF?c=>c.e>=3?-1e9:-2*dMt(c)+(c.o?.k==='t'?1:0):c=>c.e+(c.o?.k==='t'?1:0),"),
    # the slope comes down on to the grove's ground as on to plain lawn (no retaining wall cut into the foot behind it)
    ("softC=c=>c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.fallc&&",
     "softC=c=>c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&(!c.grv||c.o?.k==='bam')&&!c.fallc&&"),
    ("Every other mountain cell\n       (a tunnel's hill, a paddy, a grove) keeps its block",
     "Every other mountain cell\n       (a tunnel's hill, an orchard) keeps its block"),
    ("/* hills stay green; the mountain's blocks (a tunnel's hill, a paddy, a grove) take the mountain's colours */",
     "/* hills stay green; the mountain's blocks (a tunnel's hill, an orchard) take the mountain's colours */"),
]

# v3: as v2, but the grove takes the lawn farthest from the mountain (across the valley), so the slope and the bamboo stand on opposite sides of the town
V3 = [(a, b.replace("grows on the lawn at the mountain's foot (level 1-2, the nearest to the slope), never on the mountain itself",
                    "grows on the lawn on the far side of the valley from the mountain (level 1-2, the farthest from the slope), never on the mountain itself")
         .replace("-2*dMt(c)+(c.o?.k==='t'?1:0)", "2*dMt(c)+(c.o?.k==='t'?1:0)")) for a, b in V2]

VARIANTS = {1: V1, 2: V2, 3: V3}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(VARIANTS))
    ap.add_argument('--src', default=os.path.join(HERE, 'index_orig.html'))
    ap.add_argument('-o', '--out', default=os.path.join(HERE, 'index_fixed.html'))
    a = ap.parse_args()
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app')
    h = open(a.src, encoding='utf-8').read()
    bad = 0
    for old, new in VARIANTS[a.variant]:
        n = h.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:80]!r}')
            bad += 1
            continue
        h = h.replace(old, new)
    if bad:
        sys.exit(1)
    if a.check:
        print(f'variant {a.variant}: all {len(VARIANTS[a.variant])} anchors match exactly once')
        return
    open(a.out, 'w', encoding='utf-8').write(h)
    print(f'variant {a.variant} -> {a.out}')


if __name__ == '__main__':
    main()
