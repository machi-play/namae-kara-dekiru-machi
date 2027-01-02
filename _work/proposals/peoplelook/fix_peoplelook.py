#!/usr/bin/env python3
"""[peoplelook] the town's people look less angular, without costing more to draw.

Before: every person was built from its own new geometries (a 24x16 ball for the head, 720 triangles; an 8-sided capsule body; 6-sided legs and arms),
all drawn with the town's flat-shaded materials, so every facet showed: the body read as an octagon, the legs as hexagons, the head as a tiled ball.

Now the people are shaded smooth and their outlines are rounder (12-sided body and coat, 10-sided legs, 8-sided arms; the head a lighter 20x11 ball:
shaded smooth, it no longer needs 720 triangles to hide its facets), and each standing person's leg ends in a rounded foot pointing forward
(one geometry with the leg: no new mesh). The foot is the rounded end of the leg: the leg's own material, and its faces take the light as the
leg's sides do (level normals), so it shows no second, lighter tone; its sole turns up toward the toe so that no point of it is further from the
hip's axis than the hip is high: the toe never goes under the ground as the leg swings. A stallholder's white rubber boots get a boot's foot over it.
The park's children (kidsplay) get the same smooth look, rounder limbs and a rounded shoe inside their old box foot's bounds (their own shoe colour kept).

A part's geometry is made once and shared by everyone of the same size (street walkers, whose size varies, share unit parts and take their size as
the mesh's scale), and a colour's smooth material is the one cached material for all who wear it. No mesh, group, pivot, position or userData is
added, removed or renamed; no random draw is added, removed or reordered. The beach figures are left as they are (already smooth, barefoot).

Each anchor must be found exactly once, or the script stops and names it.
usage: fix_peoplelook.py --src IN --check  |  fix_peoplelook.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
T = '/* [peoplelook] */'
HELPER = """
  /* [peoplelook] the town's people are shaded smooth, so no facet shows on them (pM: a colour's smooth material, one for all who wear it), and are round in outline.
     A part is made once and shared by everyone of its size (pG: the geometry kept under a name; pBody, pCoat, pHead, pLeg, pArm at scale s).
     pFoot: a foot, the rounded end of a leg: a low dome (a wide, b high, c long, its middle z0 ahead of the leg) on a sole at y0, its toe forward (+z). Its faces take the light
     as the leg's sides do (level normals), so it shows the leg's own tone; hip (the hip's height over the sole, 0: a foot that does not swing): no point lies further from
     the hip's axis than that, the sole turning up toward the toe, so the toe never goes under the ground as the leg swings */
  const PGC=new Map(),pG=(k,f)=>{let g=PGC.get(k);if(!g){g=f();PGC.set(k,g)}return g},pM=c=>mat(c,{flatShading:false}),
    pFoot=(a,b,c,z0,y0,hip)=>{const g=BGU.mergeGeometries([new THREE.SphereGeometry(1,8,3,0,Math.PI*2,0,Math.PI/2).scale(a,b,c),new THREE.CircleGeometry(1,8).rotateX(Math.PI/2).scale(a,1,c)]).translate(0,y0,z0),P=g.attributes.position,N=g.attributes.normal;
      for(let i=0;i<P.count;i++){const x=P.getX(i)/a,z=(P.getZ(i)-z0)/c,l=Math.hypot(x,z);if(hip)P.setY(i,Math.max(P.getY(i),y0+hip-Math.sqrt(hip*hip-P.getZ(i)**2)));if(l>1e-6)N.setXYZ(i,x/l,0,z/l);else N.setXYZ(i,0,0,1)}return g},
    pBody=s=>pG('b'+s,()=>new THREE.CapsuleGeometry(.033*s,.045*s,3,12)),pCoat=s=>pG('c'+s,()=>new THREE.CapsuleGeometry(.036*s,.06*s,2,12)),
    pHead=s=>pG('h'+s,()=>new THREE.SphereGeometry(.032*s,20,11)),pLeg=s=>pG('l'+s,()=>BGU.mergeGeometries([new THREE.CylinderGeometry(.011*s,.012*s,.05*s,10),pFoot(.0125*s,.012*s,.015*s,.005*s,-.025*s,.05*s)])),
    pArm=s=>pG('a'+s,()=>new THREE.CapsuleGeometry(.009*s,.034*s,2,8));"""

LG = "lg=mat(mix(col,'#2b2e36',.55))"
LGN = "lg=pM(mix(col,'#2b2e36',.55))"
BODY = "new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col)"
HEAD = "SPH(.032*sc,10,8),mat('#f1c9a5')"
LEG = "new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6)"
STD = [(LG, LGN), (BODY, "pBody(sc),pM(col)"), (HEAD, "pHead(sc),pM('#f1c9a5')"), (LEG, "pLeg(sc)")]

def edits():
    E = []
    # the helpers, after the material cache
    a = "if(gk)gnd(m,gk);if(wtx)wallTx(m,wtx);MC.set(k,m)}return m};"
    E.append((a, [(a, a + HELPER)]))
    # the orchard's visitors (a smaller figure of its own shapes)
    E.append(("M=(geo,cl,px,py,pz,par=g)=>{const m=new THREE.Mesh(geo,mat(cl));m.position.set(px,py,pz);m.castShadow=m.receiveShadow=true;par.add(m);return m},J=(px,py,pz)=>",
              [("mat(cl)", "pM(cl)")]))
    E.append(("const j=J(e*.011,.052,0);M(new THREE.CylinderGeometry(.008,.009,.052,5),'#4a4540',0,-.026,0,j);return j});\n            M(new THREE.CylinderGeometry(.019,.024,.066,6),col,0,.081,0);const hd=J(0,.114,0);\n            M(ico(.022,1),'#f1c9a5',0,.023,0,hd);",
              [("new THREE.CylinderGeometry(.008,.009,.052,5)", "pG('vl',()=>new THREE.CylinderGeometry(.008,.009,.052,8))"),
               ("new THREE.CylinderGeometry(.019,.024,.066,6)", "pG('vb',()=>new THREE.CylinderGeometry(.019,.024,.066,10))"),
               ("ico(.022,1)", "pG('vh',()=>new THREE.SphereGeometry(.022,12,8))")]))
    E.append(("const m=M(new THREE.CylinderGeometry(.005,.0065,1.04,5).translate(0,.5,0),col,0,0,0,j),e=i*2-1;",
              [("new THREE.CylinderGeometry(.005,.0065,1.04,5).translate(0,.5,0)", "pG('va',()=>new THREE.CylinderGeometry(.005,.0065,1.04,7).translate(0,.5,0))")]))
    # a figure seated sideways (boats, rides): thighs and shins of its own lengths
    E.append(("p.rotation.y=ry;g.add(p);const " + LG + ",L=y-fy+.012*sc;\n          [-1,1].forEach(e=>{const th=new THREE.Mesh(new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateZ(Math.PI/2),lg);th.position.set(.022*sc,.012*sc,e*.014*sc);const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);",
              [(LG, LGN),
               ("new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateZ(Math.PI/2)", "pG('st'+sc,()=>new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,10).rotateZ(Math.PI/2))"),
               ("new THREE.CylinderGeometry(.011*sc,.012*sc,L,6)", "pG('ss'+sc+'|'+L,()=>new THREE.CylinderGeometry(.011*sc,.012*sc,L,10))")]))
    E.append(("const tg=new THREE.Group();p.add(tg);const b=new THREE.Mesh(" + BODY + ");b.position.y=.062*sc;const h=new THREE.Mesh(" + HEAD + ");h.position.y=.148*sc;tg.add(b,h);", STD[1:3]))
    # the rose garden's walker
    E.append(("p.userData.person=1;o.add(p);const " + LG + ",LG=[-1,1].map(e=>{const h=new THREE.Group();h.position.set(e*.014*sc,.028+.05*sc,0);\n          const l=new THREE.Mesh(" + LEG + ",lg);l.position.y=-.025*sc;l.castShadow=true;h.add(l);p.add(h);return h});\n        const b=new THREE.Mesh(" + BODY + ");b.position.y=.028+.085*sc;const hd=new THREE.Mesh(" + HEAD + ");", STD))
    # a seated figure's legs (thigh, shin, shoe) and the figure
    E.append(("th=new THREE.Mesh(new THREE.CapsuleGeometry(r,kz,3,8).rotateX(Math.PI/2),m),\n            sh=new THREE.Mesh(new THREE.CylinderGeometry(r,.011*sc,L,6),m),ft=new THREE.Mesh(new THREE.SphereGeometry(1,12,6,0,Math.PI*2,0,Math.PI/2).scale(.0125*sc,.012*sc,.02*sc),m);",
              [("new THREE.CapsuleGeometry(r,kz,3,8).rotateX(Math.PI/2)", "pG('kt'+sc,()=>new THREE.CapsuleGeometry(r,kz,3,8).rotateX(Math.PI/2))"),
               ("new THREE.CylinderGeometry(r,.011*sc,L,6)", "pG('ks'+sc+'|'+L,()=>new THREE.CylinderGeometry(r,.011*sc,L,10))"),
               ("new THREE.SphereGeometry(1,12,6,0,Math.PI*2,0,Math.PI/2).scale(.0125*sc,.012*sc,.02*sc)", "pG('kf'+sc,()=>pFoot(.0125*sc,.012*sc,.02*sc,0,0,0))")]))
    E.append(("p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const " + LG + ";\n        [-1,1].forEach(e=>p.add(...sitLeg(lg,e,sc,py-fy)));\n        const b=new THREE.Mesh(" + BODY + ");b.position.set(0,.062*sc,-.004*sc);const h=new THREE.Mesh(" + HEAD + ");", STD[:3]))
    # the shops' and stalls' people (and the staff built on them)
    E.append(("p.position.set(px,0,pz);const " + LG + ";\n        [-1,1].forEach(e=>{const l=new THREE.Mesh(" + LEG + ",lg);l.position.set(e*.014*sc,.028+.025*sc,0);l.castShadow=true;p.add(l)});\n        const b=new THREE.Mesh(" + BODY + ");b.position.y=.028+.085*sc;const h=new THREE.Mesh(" + HEAD + ");", STD))
    # a staff hand is a small ball: it needs no 24x16 mesh once it is shaded smooth
    E.append(("M(SPH(.0095*sc,10,8),skin,0,0,0,h);", [("SPH(.0095*sc,10,8)", "pG('hn'+sc,()=>new THREE.SphereGeometry(.0095*sc,10,8))")]))
    # white rubber boots: a boot's foot over the leg's own (a little larger all round, its sole a hair lower)
    E.append(("M(new THREE.CylinderGeometry(.0135*sc,.0135*sc,.03*sc,8),'#f4f5f2',e*.014*sc,.029+.015*sc,0,p,{roughness:.4})",
              [("new THREE.CylinderGeometry(.0135*sc,.0135*sc,.03*sc,8)", "pG('rb'+sc,()=>BGU.mergeGeometries([new THREE.CylinderGeometry(.0135*sc,.0135*sc,.03*sc,10),pFoot(.0145*sc,.014*sc,.018*sc,.005*sc,-.015*sc-.0012,0)]))")]))
    # the park's children (kidsplay): smooth, 8-sided limbs, a lighter head, a rounded shoe inside the old box foot's bounds
    E.append(("kid=col=>{const K=new THREE.Group();K.userData.person=1;const M=(geo,c,p=K)=>{const m=new THREE.Mesh(geo,mat(c));m.castShadow=true;p.add(m);return m},\n            cap=(r,l,c,p)=>M(new THREE.CapsuleGeometry(r,l,2,7),c,p),",
              [("mat(c)", "pM(c)"), ("new THREE.CapsuleGeometry(r,l,2,7)", "pG('kd'+r+'|'+l,()=>new THREE.CapsuleGeometry(r,l,2,8))")]))
    E.append(("M(SPH(.0175,12,10),SKIN,B).position.y=.055;", [("SPH(.0175,12,10)", "pG('kdh',()=>new THREE.SphereGeometry(.0175,20,11))")]))
    # their shins: slimmer at the ankle (3.4 mm, the knee end as before), so the shin's round end stays inside the shoe and never shows through its sole
    # (as a capsule of 5.3 mm it came out under and beside the 6 mm shoe: a patch of the trousers' colour on the sole, seen from below on the swing)
    E.append(("sh:two(()=>cap(.0053,.0165,sl?SKIN:pa))", [("cap(.0053,.0165,sl?SKIN:pa)", "M(pG('kds',()=>new THREE.LatheGeometry([...Array(8)].map((_,i)=>{const t=(i<4?i-3:i-4)*Math.PI/6,r=i<4?.0053:.0034;return new THREE.Vector2(r*Math.cos(t),(i<4?-1:1)*.00825+r*Math.sin(t))}),8)),sl?SKIN:pa)")]))
    # their shoes: rounded, inside the old box's bounds; the trousers' colour as everyone's (winter boots stay brown; under summer's bare shins the white shoes stay)
    E.append(("ft:two(()=>M(new THREE.BoxGeometry(.009,.006,.016),winter?'#5a4636':'#f4f4f0'))",
              [("new THREE.BoxGeometry(.009,.006,.016)", "pG('kdf',()=>pFoot(.0045,.006,.008,0,-.003,0))"), ("winter?'#5a4636':'#f4f4f0'", "winter?'#5a4636':sl?'#f4f4f0':pa")]))
    # their hair: as many sides as the head under it, so the head no longer shows through between the hair's facets
    E.append(("const h=M(new THREE.SphereGeometry(.0181,14,8,0,Math.PI*2,0,Math.PI*.56),'#2b2420',B);", [("new THREE.SphereGeometry(.0181,14,8,0,Math.PI*2,0,Math.PI*.56)", "pG('kdr',()=>new THREE.SphereGeometry(.0181,20,8,0,Math.PI*2,0,Math.PI*.56))")]))
    # the parent on the park's bench
    E.append(("const yb=b.position.y+.054," + LG + ",L=yb-(ty+g)+.012*sc;", [(LG, LGN)]))
    E.append(("const th=new THREE.Mesh(new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateX(Math.PI/2),lg);th.position.set(e*.014*sc,.012*sc,.022*sc);const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);",
              [("new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateX(Math.PI/2)", "pG('pt'+sc,()=>new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,10).rotateX(Math.PI/2))"),
               ("new THREE.CylinderGeometry(.011*sc,.012*sc,L,6)", "pG('ps'+sc+'|'+L,()=>new THREE.CylinderGeometry(.011*sc,.012*sc,L,10))")]))
    E.append(("const bo=new THREE.Mesh(" + BODY + ");bo.position.set(0,.062*sc,-.004*sc);const h=new THREE.Mesh(" + HEAD + ");", STD[1:3]))
    # the people standing about a landmark
    E.append(("p.position.set(px,py,pz);p.rotation.y=ry;const " + LG + ";\n            [-1,1].forEach(e=>{const l=new THREE.Mesh(" + LEG + ",lg);l.position.set(e*.014*sc,.025*sc,0);l.castShadow=true;p.add(l)});\n            const b=new THREE.Mesh(" + BODY + ");b.position.y=.085*sc;const h=new THREE.Mesh(" + HEAD + ");", STD))
    # the monk at the temple bell: his merged parts shaded smooth
    E.append(("put=(G,c,p=rg)=>part(BGU.mergeGeometries(G,false),mat(c),p),", [("mat(c)", "pM(c)")]))
    # his head: a rounder outline, as the others'
    E.append(("put([ball(.0256,v(0,.164,0))],'#f1c9a5');", [("ball(.0256,v(0,.164,0))", "new THREE.SphereGeometry(.0256,20,12).translate(0,.164,0)")]))
    # the street's walkers: unit parts, each mesh at the walker's scale
    E.append(("g.rotation.order='YXZ';const " + LG + ",cm=mat(col),", [(LG, LGN), ("cm=mat(col)", "cm=pM(col)")]))
    E.append(("limb=(geo,m,x,y,dy)=>{const p=new THREE.Group();p.position.set(x,y,0);part(geo,m,0,dy,0,p);g.add(p);return p};",
              [("part(geo,m,0,dy,0,p);", "part(geo,m,0,dy,0,p).scale.setScalar(sc);"),
               ("return p};", "return p}," + T + "U=(geo,m,y,z=0)=>part(geo,m,0,y,z).scale.setScalar(sc);")]))
    E.append(("const legs=[-1,1].map(e=>limb(" + LEG + ",lg,e*.014*sc,.05*sc,-.025*sc)),arms=[-1,1].map(e=>limb(new THREE.CapsuleGeometry(.009*sc,.034*sc,2,6),cm,e*.036*sc,.122*sc,-.024*sc));\n            part(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),cm,0,.085*sc);part(SPH(.032*sc,10,8),mat('#f1c9a5'),0,.17*sc);",
              [(LEG, "pLeg(1)"), ("new THREE.CapsuleGeometry(.009*sc,.034*sc,2,6)", "pArm(1)"),
               ("part(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),cm,0,.085*sc);", "U(pBody(1),cm,.085*sc);"),
               ("part(SPH(.032*sc,10,8),mat('#f1c9a5'),0,.17*sc);", "U(pHead(1),pM('#f1c9a5'),.17*sc);")]))
    E.append(("if(o.coat){part(new THREE.CapsuleGeometry(.036*sc,.06*sc,3,8),cm,0,.078*sc);part(new THREE.TorusGeometry(.021*sc,.008*sc,5,12).rotateX(Math.PI/2),mat(o.coat),0,.137*sc)}\n            if(o.hat){part(new THREE.CylinderGeometry(.046*sc,.046*sc,.005*sc,14),mat('#e9d6a0'),0,.188*sc);part(new THREE.CylinderGeometry(.026*sc,.03*sc,.026*sc,12),mat('#e9d6a0'),0,.2*sc);part(new THREE.CylinderGeometry(.0305*sc,.0305*sc,.006*sc,12),mat('#c8553d'),0,.193*sc)}",
              [("part(new THREE.CapsuleGeometry(.036*sc,.06*sc,3,8),cm,0,.078*sc);", "U(pCoat(1),cm,.078*sc);"),
               ("part(new THREE.TorusGeometry(.021*sc,.008*sc,5,12).rotateX(Math.PI/2),mat(o.coat),0,.137*sc)", "U(pG('sf',()=>new THREE.TorusGeometry(.021,.008,5,12).rotateX(Math.PI/2)),pM(o.coat),.137*sc)"),
               ("part(new THREE.CylinderGeometry(.046*sc,.046*sc,.005*sc,14),mat('#e9d6a0'),0,.188*sc);", "U(pG('hb',()=>new THREE.CylinderGeometry(.046,.046,.005,14)),pM('#e9d6a0'),.188*sc);"),
               ("part(new THREE.CylinderGeometry(.026*sc,.03*sc,.026*sc,12),mat('#e9d6a0'),0,.2*sc);", "U(pG('hc',()=>new THREE.CylinderGeometry(.026,.03,.026,12)),pM('#e9d6a0'),.2*sc);"),
               ("part(new THREE.CylinderGeometry(.0305*sc,.0305*sc,.006*sc,12),mat('#c8553d'),0,.193*sc)", "U(pG('hr',()=>new THREE.CylinderGeometry(.0305,.0305,.006,12)),pM('#c8553d'),.193*sc)")]))
    E.append(("if(o.kid){part(new THREE.BoxGeometry(.05*sc,.056*sc,.03*sc),mat(o.kid),0,.1*sc,-.044*sc);const cp=mat('#ffd43b');part(new THREE.SphereGeometry(.034*sc,12,6,0,Math.PI*2,0,Math.PI/2),cp,0,.175*sc);part(new THREE.CylinderGeometry(.026*sc,.026*sc,.004*sc,10,1,false,-Math.PI/2,Math.PI),cp,0,.177*sc,.012*sc)}",
              [("part(new THREE.BoxGeometry(.05*sc,.056*sc,.03*sc),mat(o.kid),0,.1*sc,-.044*sc);", "U(pG('kr',()=>new THREE.BoxGeometry(.05,.056,.03)),mat(o.kid),.1*sc,-.044*sc);"),
               ("const cp=mat('#ffd43b');", "const cp=pM('#ffd43b');"),
               ("part(new THREE.SphereGeometry(.034*sc,12,6,0,Math.PI*2,0,Math.PI/2),cp,0,.175*sc);", "U(pG('kc',()=>new THREE.SphereGeometry(.034,16,6,0,Math.PI*2,0,Math.PI/2)),cp,.175*sc);"),
               ("part(new THREE.CylinderGeometry(.026*sc,.026*sc,.004*sc,10,1,false,-Math.PI/2,Math.PI),cp,0,.177*sc,.012*sc)", "U(pG('kp',()=>new THREE.CylinderGeometry(.026,.026,.004,10,1,false,-Math.PI/2,Math.PI)),cp,.177*sc,.012*sc)")]))
    # the two who wave back from a tapped car or cabin
    E.append(("const mk=c=>{const m=new THREE.MeshStandardMaterial({color:c,flatShading:true,roughness:.85,transparent:true,opacity:0});MS.push(m);return m},skin=mk('#f1c9a5'),",
              [("flatShading:true", "flatShading:false")]))
    return E

def apply(t):
    if '[peoplelook]' in t:
        sys.exit('[peoplelook] is already in the source')
    for old, subs in edits():
        n = t.count(old)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, old[:110]))
        new = old
        for a, b in subs:
            if new.count(a) != 1:
                sys.exit('part x%d in its anchor: %r' % (new.count(a), a[:90]))
            new = new.replace(a, b)
        t = t.replace(old, new)
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    out = apply(t)
    if a.check:
        print('ok: %d anchors' % len(edits())); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(o, 'w', encoding='utf8').write(out)
    print('wrote', o)
