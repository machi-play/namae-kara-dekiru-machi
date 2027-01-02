#!/usr/bin/env python3
"""hospnoloop: the hospital without its drop-off loop (ロータリー) — user decision 12/11 「病院もロータリーをなくして」.

As at the city hall (later_list 26): no drive to the door. The entrance's walk runs from the canopy straight on to the street's
pavement through the gap at the right end of the front hedge (the hedge at its full length, x -.95..-.25, later_list 31); the car
park on the right, kerbed off the walk, gets its own way in from the street. The loop's code (in lane, lane along the door,
out lane, island, bollards, bus and taxi stop) is removed. The ambulance lane (救急入口) stays as it is; so do later_list 25
(one bench in the left garden), 54 (the wing clear of the low side wall) and 8 (no blue bar on the automatic door).
Also (12/11, 「駐車場の色を外と合わせて」「段差をなくして」): the hospital's asphalt is the street's own (capC road: the same colour, snow in
winter), one sheet 3 mm over the paving; its ways in run level across a forecourt and ease down over the dropped kerb to the street's
surface (LMG lv: no step, no ramp end sunk under the street); the walk stops at the pavement, which is dropped to the walk's height
across it (LMG wk end flag), so walk and pavement meet level.

 --variant 1  car park with one way in and out from the street (x 0-.28) beside the walk; a hedged planter closes the rest of its front
              (reference: a town general hospital's front without a loop, e.g. the usual 中規模の総合病院 layout:
               正面玄関へは歩道から歩行者通路、駐車場は出入口1か所)
 --variant 2  the same, plus a short drop-off bay (乗降場, x 0-.38) along the street beside the walk's mouth: a car pulls in off the street
              and sets down on a platform that joins the walk; the car park's way in moves right (x .44-.68)
              (reference: the 乗降場 / 一般車乗降スペース along the frontage of hospitals and stations that have no loop)

usage:  python3 fix_hospnoloop.py [--check] [--variant 1|2] --src SRC -o OUT
   --check     only verify every anchor occurs exactly once (nothing written; -o not needed)
   --variant   1 (default) or 2
   --src       the app's index.html to read (required)
   -o OUT      the file to write (required unless --check); never the main app itself
Every replacement must match exactly once or nothing is written.
"""
import os
import sys

MAIN = '/home/user/name-town/index.html'

OLD_DRIVE = "          /* -- drive: from the gate past the canopy to the car park -- */\n          {/* [drive] the ロータリー: in on the left, along the door under the canopy, out on the right; the island between carries the walk, a bus and taxi stop */\n            const LZ0=-.13,LZ1=.08,E0=-.66,E1=-.48,F0=-.2,F1=-.02,AT=.035,LM=(LZ0+LZ1)/2,kb='#dedad2',ad=(x0,x1,z0,z1)=>B(x1-x0,.018,z1-z0,asph,(x0+x1)/2,.008,(z0+z1)/2,{roughness:.9},false),cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026},\n              bol=(px,pz,py)=>{CYL(.011,.012,.05,'#5d636b',px,py,pz);CYL(.0125,.0125,.008,'#e8c34a',px,py+.034,pz)};\n            B(.72,AT-.004,LZ0-tf,'#ecebe6',-.36,.004,(tf+LZ0)/2);\n            ad(E0,F1,LZ0,LZ1);for(let q=-.4;q<-.23;q+=.04)B(.022,.0012,LZ1-LZ0-.03,'#f4f4f4',q,.026,LM,{},false);bol(-.7,LZ0-.02,AT);bol(-.01,LZ0-.02,AT);\n            ad(E0,E1+.01,LZ1,.984);ad(F0-.01,F1,LZ1,.984);B(.024,.052,.978-LZ0,kb,E0-.006,-.012,(LZ0+.978)/2);\n            B(F0-E1,.041,.978-LZ1,'#e4e0d7',(E1+F0)/2,-.006,(LZ1+.978)/2);\n            /* bus and taxi stop on the island, facing the out lane; a taxi setting down at the door */\n            CYL(.005,.005,.26,'#9aa0a8',-.225,.035,.2);{const s1=sign('バス','#2a6fd6','#ffffff',.06,.03);s1.position.set(-.219,.27,.2);s1.rotation.y=Math.PI/2;const s2=sign('タクシー','#ffffff','#2b2f36',.07,.022);s2.position.set(-.219,.232,.2);s2.rotation.y=Math.PI/2}\n            cr(-.12,LM,Math.PI/2,'#f2c230');B(.03,.016,.022,'#ffffff',-.12,.13,LM,{},false)};\n          /* -- car park with marked bays and an ambulance bay by the wing -- */\n          {/* [drive] car park between the loop and the ambulance lane: off the out lane, its front closed by a hedged planter */\n            const P0=-.02,P1=.7,kb='#dedad2',cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.026};B(P1-P0,.018,1.184,asph,(P0+P1)/2,.008,.392,{roughness:.9},false);\n            {const n=5,w=(P1-P0-.04)/n,x0=P0+.02;[[-.19,.03,Math.PI,['#f2f2f2','#d9433b','','#2b2f36','#c9ced4']],[.24,.46,0,['','#9aa3ad','#f2f2f2','#3f6fb5','']]].forEach(([z0,z1,ry,cols])=>{\n              for(let u=0;u<=n;u++)B(.008,.0015,z1-z0,'#f4f4f4',x0+u*w,.026,(z0+z1)/2,{},false);cols.forEach((c2,u)=>{if(c2)cr(x0+w*(u+.5),(z0+z1)/2,ry,c2)})})}\n            {B(.66,.06,.09,kb,.33,-.01,.935);const m=hedgeM(.64,.06,.07);m.position.set(.33,.05,.935);g.add(m)}\n            /* the ambulance lane on its own cut, kerbed off the car park, to the 救急入口 at the wing's right end */\n            B(.18,.016,1.244,asph,.83,.01,.362,{roughness:.9},false);B(.044,.058,1.228,kb,.72,-.008,.364);\n            B(.15,.2,.012,'#d23b3b',.83,.02,of+.038);B(.12,.17,.006,gl,.83,.02,of+.047,go,false);{const es=sign('救急入口','#d23b3b','#ffffff',.16,.04);es.position.set(.83,.27,of+.052)}};\n"


def new_drive(v):
    if v == 1:
        note = "the car park's way in and out (x 0-.28) beside the walk, a hedged planter closing the rest of its front"
        asp = "[[[0,-.26],[.70,-.26],[.70,.89],[.28,.89],[.28,PE],[0,PE]],[[.74,-.26],[.9199,-.26],[.9199,PE],[.74,PE]]]"
        front = ("            /* the car park's front: its way in and out from the street (x 0-.28), kerbed on its right to the pavement, then a hedged planter */\n"
                 "            B(.04,.02,PE-.89,kb,.30,.02,(.89+PE)/2);{B(.38,.04,.11,kb,.51,.02,.945);const m=hedgeM(.36,.06,.07);m.position.set(.51,.05,.945);g.add(m)}\n")
    else:
        note = ("a short drop-off bay (乗降場, x 0-.38) along the street beside the walk's mouth, its platform behind it along the walk's kerb; "
                "a kerbed island, then the car park's way in and out (x .44-.70)")
        asp = "[[[0,-.26],[.70,-.26],[.70,PE],[.44,PE],[.44,.72],[.38,.72],[.38,PE],[0,PE]],[[.74,-.26],[.9199,-.26],[.9199,PE],[.74,PE]]]"
        front = ("            /* the drop-off bay: a car pulls in off the street and sets down on the platform behind it (on the asphalt, beside the walk's kerb); its ends marked; "
                 "the kerbed island between it and the car park's way in, on to the pavement */\n"
                 "            B(.374,.013,.08,'#dedad2',.193,.023,.76);B(.06,.02,PE-.72,kb,.41,.02,(.72+PE)/2);[.026,.374].forEach(px=>B(.008,.0025,PE-.81,'#f4f4f4',px,.023,(.81+PE)/2,{},false));\n"
                 "            CYL(.005,.005,.24,'#9aa0a8',.35,.036,.745);{const s=sign('乗降場','#2a9d84','#ffffff',.08,.026);s.position.set(.35,.25,.752)}\n"
                 "            cr(.19,.892,Math.PI/2,'#f2c230');B(.03,.016,.022,'#ffffff',.18,.123,.892,{},false)/* a taxi setting down, its roof sign on the roof */\n")
    return ("          /* -- the way in, with no drive to the door (as at the city hall): the entrance's walk runs from the canopy straight on to the street's pavement through the gap\n"
            "             at the front hedge's right end (x -.24..-.04); the car park on the right, kerbed off the walk, has its own way in from the street;\n"
            "             " + note + ".\n"
            "             Across a forecourt (FD deep, lgWay) the walk, the kerbs and the asphalt run on from the plot to the street's pavement in the same pieces, so nothing meets at the plot's edge:\n"
            "             the asphalt is one sheet (one mesh, so no seam at all) 3 mm thick in the street's colour, level with the way in across the street's dropped kerb (LMG lv); every kerb\n"
            "             (4 cm, the street's kerb colour, on the ground) runs on in line to the pavement, where the street's kerb stands up again at the way in's edge -- */\n"
            "          {const PZ=1,FD=lgWay(curRef),PE=PZ+(FD||0),kb='#dcdcd8'/* the street's kerb */,cr=(...a)=>{car(...a);g.children[g.children.length-1].position.y=.023};\n"
            "            /* the entrance apron under the canopy (clear of the stair core and the garden's bed); the walk and the kerb beside it on to the pavement */\n"
            "            B(.638,.032,.42,'#ecebe6',-.359,.004,tf+.21);B(.2,.012,PE-tf-.42,'#d2ccc1',-.14,.02,(tf+.42+PE)/2,{},false);B(.04,.02,PE-tf,kb,-.02,.02,(tf+PE)/2);\n"
            "            /* the asphalt: the car park, its ways in and the ambulance lane (the kerbs stand beside it on the ground; the lane stops .1 mm short of its outer kerb, which no rounding can close up into a shared floor) */\n"
            "            " + asp + ".forEach(P=>{const ge=new THREE.ExtrudeGeometry(new THREE.Shape(P.map(([px,pz])=>new THREE.Vector2(px,-pz))),{depth:.003,bevelEnabled:false});ge.rotateX(-Math.PI/2);add(ge,asph,0,.02,0,{roughness:.9},false)});\n"
            "            /* each way in eases down over the street's dropped kerb to the carriageway's surface at its edge (.13 on): a wedge from the asphalt's top, its back edge the asphalt's own\n"
            "               front edge (the same corners, so no seam shows), its point on the carriageway (drawn a hair forward in depth, so where it meets the carriageway it never fights it) */\n"
            "            if(FD!==null)LMG.hospital.rs.forEach(([a,b])=>{const z0=PE,z1=PE+.13,ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute([a,.003,z0,b,.003,z0,b,0,z1,a,0,z1,a,0,z0,b,0,z0],3));\n"
            "              ge.setIndex([0,3,2,0,2,1,4,0,1,4,1,5,4,5,2,4,2,3,4,3,0,5,1,2]);ge.computeVertexNormals();add(ge,asph,0,.02,0,{roughness:.9,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1},false)});\n"
            "            /* marked bays in two rows (the lines 2.5 mm proud of the asphalt), the aisle between them, open asphalt in front to turn in */\n"
            "            {const n=5,w=.66/n,x0=.02;[[-.19,.03,Math.PI,['#f2f2f2','#d9433b','','#2b2f36','#c9ced4']],[.24,.46,0,['','#9aa3ad','#f2f2f2','#3f6fb5','']]].forEach(([z0,z1,ry,cols])=>{\n"
            "              for(let u=0;u<=n;u++)B(.008,.0025,z1-z0,'#f4f4f4',x0+u*w,.023,(z0+z1)/2,{},false);cols.forEach((c2,u)=>{if(c2)cr(x0+w*(u+.5),(z0+z1)/2,ry,c2)})})}\n"
            + front +
            "            /* the ambulance lane, kerbed off the car park (and on its right across a forecourt), to the 救急入口 at the wing's right end */\n"
            "            B(.04,.02,PE+.26,kb,.72,.02,(PE-.26)/2);if(FD)B(.04,.02,FD,kb,.94,.02,PZ+FD/2);\n"
            "            B(.15,.197,.012,'#d23b3b',.83,.023,of+.038);B(.12,.167,.006,gl,.83,.023,of+.047,go,false)/* standing on the asphalt */;{const es=sign('救急入口','#d23b3b','#ffffff',.16,.04);es.position.set(.83,.27,of+.052)}};\n")


OLD_LG = ("      if(sp.rs){sp.rs.forEach(([u0,u1,top])=>drive(u0,u1,top));(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2'])=>B2(w0,w1,v0,vEnd,h,c));return}\n")
NEW_LG = ("      /* lv (the hospital): the landmark lays its own way in -- asphalt, kerbs, walk and the wedge over the street's dropped kerb -- on to the carriageway (lgWay); here only\n"
          "         its footpaths' own ends are left (none: its walk is its own too) */\n"
          "      if(sp.rs){if(!sp.lv)sp.rs.forEach(([u0,u1,top])=>drive(u0,u1,top));(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2',e])=>{if(!e)B2(w0,w1,v0,vEnd,h,c)});return}\n")


def edits(v):
    E = []
    rep = lambda a, b: E.append((a, b))
    # the way in on to the street (LMG): no loop; the walk (flush with the pavement), the car park's way in (and in 2 the bay), the ambulance lane, all level with the street (lv)
    rep("      /* the hospital's drive (案1, the loop): rs its driveways (each with its own dropped kerb, [u0,u1,top at the plot's edge]), wk the footpath between them */\n"
        "      HDL1={rs:[[-.66,-.48,0.006],[-.2,-.02,0.006],[.74,.92,0.006]],wk:[[-.454,-.226]],k:.011},\n", "")
    rs = "[[0,.28],[.74,.92]]" if v == 1 else "[[0,.38],[.44,.70],[.74,.92]]"
    rep("hospital:HDL1,",
        "hospital:{rs:" + rs + ",wk:[[-.24,-.04,.012,1,'#d2ccc1',1]],k:.011,lv:1}/* no drive to the door (as at the hall): the entrance's walk (the hall's granite setts) from the plot's edge on to the pavement, "
        + ("the car park's way in" if v == 1 else "a drop-off bay, the car park's way in") + ", the ambulance lane; all level with the street */,")
    # the pavement is dropped across a footpath with an end flag, to the path's height
    rep("(sp.rs||(sp.r?[sp2]:[])).forEach(sp3=>{for(let k=0;k<S;k++){",
        "[...(sp.rs||(sp.r?[sp2]:[])),...(sp.wk||[]).filter(w=>w[5]).map(w=>[w[0],w[1],w[2],1])].forEach(sp3=>{for(let k=0;k<S;k++){")
    rep("KC.get(q).push({s,a0:Math.min(...e)-.006,a1:Math.max(...e)+.006,h:0}",
        "if(sp3[3])KC.get(q).push({s,a0:Math.min(...e),a1:Math.max(...e),h:sp3[2]})/* a footpath's own width, at its height */;else if(sp.lv){const m=u=>al?cx+u*cf-x0:cz-u*sf-z0;"
        "[[sp3[0],sp3[1],0],[sp3[0]-.04,sp3[0],.02],[sp3[1],sp3[1]+.04,.02]].forEach(([p,r,h])=>KC.get(q).push({s,a0:Math.min(m(p),m(r)),a1:Math.max(m(p),m(r)),h,lv:1}))}"
        "/* a level way in: the kerb cut right down across exactly its width, and lowered to its edge kerbs' height (2 cm) across their width on either side (切り下げ), in line with them */"
        "else KC.get(q).push({s,a0:Math.min(...e)-.006,a1:Math.max(...e)+.006,h:0}")
    rep(OLD_LG, NEW_LG)
    # a level way in's pieces of the pavement are kept however narrow they come out where a cell's edge cuts them (others are dropped under 2 cm, as before)
    rep(".map(k=>[Math.max(-.5,k.a0),Math.min(.5,k.a1),k.h??.012]).filter(k=>k[1]-k[0]>.02)",
        ".map(k=>[Math.max(-.5,k.a0),Math.min(.5,k.a1),k.h??.012,k.lv]).filter(k=>k[1]-k[0]>(k[3]?.0005:.02))")
    # the forecourt's depth in front of a landmark, for the hospital to lay its way in across it
    rep("    const lgSea=R=>{const a=APR.find(a=>a.R===R);return a&&a.sea!==undefined?{r:a.sea,d:0}:null};\n",
        "    const lgSea=R=>{const a=APR.find(a=>a.R===R);return a&&a.sea!==undefined?{r:a.sea,d:0}:null};\n"
        "    /* landmark R's way in to the street, for a landmark that lays it itself (LMG lv): how deep the forecourt it crosses is (in cells; 0 for none), or null for no way in */\n"
        "    const lgWay=R=>{const a=APR.find(a=>a.R===R);return a&&!a.sp.own&&a.sea===undefined&&a.fo.d&&a.flat?a.vr-a.S/2:null};\n")
    # the hospital's asphalt in the street's own colour
    rep("stone='#e9e4da',asph='#8e9197',", "stone='#e9e4da',asph=capC({t:'road'})/* the street's own asphalt: its colour, snow in winter */,")
    rep("a car park with an ambulance bay, a sign pillar at the gate */",
        "the entrance's walk straight from the street's pavement, a car park with its own way in, an ambulance lane, a sign pillar by the walk */")
    # the canopy over the entrance apron and the walk's head; its columns clear of the walk
    rep("{/* [drive] the canopy deeper and wider, over the drive lane; its columns on the island */",
        "{/* the canopy deep and wide, over the entrance apron and the head of the walk; its columns at its outer corners, clear of the walk */")
    rep("[-.455,-.225].forEach(px=>B(.045,.27,.045,slab,px,.02,cz1-.04));", "[-.65,-.07].forEach(px=>B(.045,.254,.045,slab,px,.036,cz1-.04))/* standing on the apron */;")
    # the loop, its island and the old car park block -> the walk, its kerb, the car park, its way in (2: the bay), the ambulance lane
    rep(OLD_DRIVE, new_drive(v))
    # the garden: the full front hedge (later_list 31), the tree behind it
    rep("{/* [drive] the garden left of the in lane, trimmed to clear it; the middle bed moves into the garden, the tree, a lamp and a bench onto the island */",
        "{/* the garden on the left; the plaza in front of the tower behind the full front hedge: a tree, lamps and a bench beside the walk */")
    rep("box(-.95,-.7,.97);ptree(-.27,.86,", "box(-.95,-.25,.97)/* the front hedge at its full length (later_list 31) */;ptree(-.52,.86,")
    rep("{const sx=-.42/* [drive] on the island's front */;", "{const sx=-.33/* behind the hedge's right end, by the walk */;")
    # the lamp in the car park stands on the ambulance lane's kerb (its foot raised to the kerb's top)
    rep("const lampP=(px,pz)=>{CYL(.008,.01,.36,'#4a4f57',px,.02,pz);", "const lampP=(px,pz,b=.02)=>{CYL(.008,.01,.38-b,'#4a4f57',px,b,pz);")
    rep("lampP(.72,.5)", "lampP(.72,.5,.04)")
    rep("amb.position.set(.83,.026,-.08)/* [drive] in its own bay", "amb.position.set(.83,.023,-.054)/* in its own bay, on the asphalt (its rear bumper 4 mm clear of the door's glass)")
    return E


def apply(src, v):
    t = src
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:120]))
        t = t.replace(a, b)
    for s in ('HDL1', 'ロータリー with', 'LZ0', 'bol('):
        if s in t[t.find('else{/* hospital'):t.find("else if(k==='school')")] or (s == 'HDL1' and s in t):
            raise SystemExit('left over: ' + s)
    return t


def main(argv):
    check, v, src, out, k = False, 1, None, None, 0
    while k < len(argv):
        x = argv[k]
        if x == '--check':
            check = True
        elif x == '--variant':
            k += 1
            v = int(argv[k])
            if v not in (1, 2):
                raise SystemExit('--variant must be 1 or 2')
        elif x == '--src':
            k += 1
            src = argv[k]
        elif x == '-o':
            k += 1
            out = argv[k]
        else:
            raise SystemExit(__doc__)
        k += 1
    if not src or (not check and not out):
        raise SystemExit(__doc__)
    t = apply(open(src, encoding='utf-8').read(), v)
    if check:
        print('ok: every anchor found exactly once (variant %d)' % v)
        return
    if os.path.realpath(out) == os.path.realpath(MAIN) or os.path.realpath(os.path.dirname(out)) == os.path.realpath(os.path.dirname(MAIN)):
        raise SystemExit('refusing to write into the main app (%s); write a copy and let the merge agent apply it' % os.path.dirname(MAIN))
    open(out, 'w', encoding='utf-8').write(t)
    print('written', out, len(t), '(variant %d)' % v)


if __name__ == '__main__':
    main(sys.argv[1:])
