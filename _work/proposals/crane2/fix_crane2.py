#!/usr/bin/env python3
"""[crane2] the tower crane's own shape (mast, slewing part, jib, cab, counter-jib and counterweight, top), for the newtown landmark (新しいビルの工事).
Applies AFTER the decided crane script: python3 ../crane/fix_crane.py --variant 4 (the half-PC slabs piled 3 high on the top floor, then gone); the pick-and-place cycle is kept as it is.

  python3 fix_crane2.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_crane2.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the crane as it is (現在)
  --variant 1  hammerhead (ハンマーヘッド): lattice tower head with pendant bars, triangular lattice jib, trolley, counterweight slabs, winch, side cab
  --variant 2  flat-top (トップレス): no tower head or pendants, deep lattice jib and counter-jib at one level, ballast under the counter-jib, trolley, side cab
  --variant 3  luffing jib (ラッフィング): slewing deck with machinery house, standing counterweight, A-frame, pinned lattice jib luffed by a rope; the jib's angle sets the hook's radius
  --variant 4  JCC type (国内の高層ビル工事のクライミングクレーン): white luffing crane, climbing frame on the mast, boxy house with a red band, tall gantry, red-and-white jib head
  --variant 5  the shape as it is, only the mast's top brace and tie lowered 6 mm so their round ends no longer poke out above the mast
  --variant 6  JCC type in detail: the slewing unit on a short mast just above the top working floor (the mast tied to two floors through two climbing frames, climbing jacks),
               deck with walkways and handrails, house with a ladder, stacked counterweight slabs, low A-frame with luffing sheaves, cab glazed to the front, tapered lattice jib with a head sheave,
               the hoist rope in two falls to a striped hook block with swivel and hook, a lifting beam (天秤) with eight slings to the slab's lattice girders; the hook travels higher (the slung piece well over the core and the top floor's workers)

Variants 1-4 and 6 build a new mast too: square chords the whole height, braces ending inside the chords (nothing pokes out past the chords or above the top), a fixed head on top.
Every replacement is exact-once. Nothing here draws from the town's random stream (no RND, no Math.random), so every town lays out as before.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
SRC = lambda n: open(os.path.join(D, 'src', n), encoding='utf-8').read()

# exact text of the crane's body in the app with the decided crane script (fix_crane.py --variant 4) applied: generated from it, kept as anchors
A_BODY = ('        /* tower crane on the far side: lattice mast, cab, jib and counter-jib with ties, trolley and hook */\n'
          "        const cx=bx+.06,cz=bz-.32,mh=1.45,Y=(.2);B(.12,.17,.12,'#9a958c',cx,.03,cz);for(let s2=0;s2<10;s2++){const y0=Y+s2*.145;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b],e,A)=>{const [c2,d2]=A[(e+1)%4];rod(cx+a*.035,y0,cz+b*.035,cx+a*.035,y0+.145,cz+b*.035,.009,'#f5b82e');rod(cx+a*.035,y0,cz+b*.035,cx+c2*.035,y0+.145,cz+d2*.035,.0045,'#f5b82e');rod(cx+a*.035,y0+.145,cz+b*.035,cx+c2*.035,y0+.145,cz+d2*.035,.0045,'#f5b82e')})}\n"
          '        const jib=new THREE.Group();jib.position.set(cx,Y+mh,cz);g.add(jib);const J=(w,h,d,c,px,py,pz)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(c));m.position.set(px,py,pz);m.castShadow=true;jib.add(m);return m};\n'
          "        J(.08,.07,.08,'#f2b230',0,.035,0);J(.07,.06,.07,'#e9edf3',.02,.1,.045);J(.9,.035,.035,'#f2b230',.47,.09,0);J(.32,.035,.035,'#f2b230',-.2,.09,0);J(.12,.09,.08,'#8a9098',-.32,.06,0);\n"
          "        {/* the tower head stands on the jib (top .1075) and the ties run from its tip down to the jib ends, each tie a straight rod between those two points */const T0=.105,TP=.37,ap=new THREE.Mesh(new THREE.ConeGeometry(.032,TP-T0,4),mat('#f2b230'));ap.position.set(0,(T0+TP)/2,0);ap.rotation.y=Math.PI/4;ap.castShadow=true;jib.add(ap);[[.88,.1075],[-.34,.1075]].forEach(([ex,ey])=>{const top=TP-.012,L=Math.hypot(ex,top-ey),m=new THREE.Mesh(new THREE.CylinderGeometry(.0025,.0025,L,4),mat('#555'));m.position.set(ex/2,(top+ey)/2,0);m.rotation.z=-Math.atan2(ex,top-ey);jib.add(m)})}\n")
HEAD = "        const cx=bx+.06,cz=bz-.32,mh=1.45,Y=(.2);B(.12,.17,.12,'#9a958c',cx,.03,cz);"
LOOP = "for(let s2=0;s2<10;s2++){const y0=Y+s2*.145;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b],e,A)=>{const [c2,d2]=A[(e+1)%4];rod(cx+a*.035,y0,cz+b*.035,cx+a*.035,y0+.145,cz+b*.035,.009,'#f5b82e');rod(cx+a*.035,y0,cz+b*.035,cx+c2*.035,y0+.145,cz+d2*.035,.0045,'#f5b82e');rod(cx+a*.035,y0+.145,cz+b*.035,cx+c2*.035,y0+.145,cz+d2*.035,.0045,'#f5b82e')})}\n"
JHEAD = '        const jib=new THREE.Group();jib.position.set(cx,Y+mh,cz);g.add(jib);'
JDEF = 'const J=(w,h,d,c,px,py,pz)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(c));m.position.set(px,py,pz);m.castShadow=true;jib.add(m);return m};\n'
A_TRO = "const tro=J(.05,.025,.05,'#3b404b',.62,.065,0),cab=new THREE.Mesh"
A_POSE = "jib.rotation.y=-f;tro.position.x=r;hang.position.set(r,h,0);hang.rotation.y=yw+f;cab.position.set(r,(.055+h+.02)/2,0);cab.scale.y=Math.max(.001,.055-h-.02);"
A_LIGHT = "bl.removeFromParent();bl.position.set(0,.38,0);jib.add(bl);"

VARIANTS = [0, 1, 2, 3, 4, 5, 6]
DESC = {1: 'hammerhead: lattice mast, tower head with pendant bars, lattice jib with trolley and hook, counter-jib with counterweight slabs and winch, cab',
        2: 'flat-top: lattice mast, lattice jib with trolley and hook and counter-jib with counterweight slabs at one level (no tower head), cab',
        3: 'luffing jib: lattice mast, slewing deck with machinery house, counterweight and A-frame, lattice jib luffed by a rope, hook from its head, cab',
        4: 'JCC-type luffing crane: lattice mast with a climbing frame, machinery house with counterweight, gantry, lattice jib luffed by a rope, hook from its head, cab',
        6: 'JCC-type luffing crane on a short mast just above the top floor, tied to two floors through climbing frames: deck with handrails, machinery house, counterweight slabs, A-frame, cab, '
           'lattice jib luffed by ropes, hook block with two falls, lifting beam with slings'}
# variant 6: the slewing unit sits about one and a half floors above the top working floor, so the mast is shorter; the hook block, its falls and the lifting gear come from CRB,
# the hook travels above the jib's foot (the slung piece then clears the core and the scaffold)
HEAD6 = HEAD.replace("mh=1.45", "mh=1.1")
A_CABL = ("  /* the moving parts: trolley on the jib, the hoist rope, the hook block and, in a frame turned with the load, the slings and the slung piece */\n  " + A_TRO
          + "(new THREE.CylinderGeometry(.002,.002,1,4),mat('#333'));jib.add(cab);\n")
A_HANG = ("  const hang=new THREE.Group();jib.add(hang);mesh(new THREE.BoxGeometry(.04,.04,.04),mat('#f2b230'),hang);\n"
          "  const SV=.075,dl=.02+SV+PIECE.sb,slg=mrg(PIECE.sl.map(([u,w])=>{const A=new THREE.Vector3(0,-.02,0),Bv=new THREE.Vector3(u,-dl+PIECE.sb,w),L=A.distanceTo(Bv),c=new THREE.CylinderGeometry(.0013,.0013,L,4);\n"
          "    c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize()));return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)})),\n"
          "    sling=mesh(slg,mat('#4a4a4a'),hang),lm=pm(PIECE.c),load=mesh(PIECE.g,lm,hang);load.position.y=-dl;load.userData.nosnow=sling.userData.nosnow=1;")
HANG6 = ("  /* the moving parts: in a frame turned with the load, the hook and the lifting beam with its slings (from CRB), and the slung piece; the hook block and the hoist rope's falls are CRB's */\n"
         "  const hang=new THREE.Group();jib.add(hang);\n  const SV=.075,dl=.02+SV+PIECE.sb,sling=CRB.rig(hang,dl,PIECE.h),lm=pm(PIECE.c),load=mesh(PIECE.g,lm,hang);load.position.y=-dl;load.userData.nosnow=sling.userData.nosnow=1;")
A_HT = "HT=-.08"
POSE6 = "jib.rotation.y=-f;CRB.pose(r,h);hang.position.set(r,h,0);hang.rotation.y=yw+f;"
LIGHT6 = "bl.removeFromParent();CRB.lights(bl);"
LOOP5 = (LOOP.replace("const y0=Y+s2*.145;", "const y0=Y+s2*.145,y1=y0+.145-(s2>8?.006:0)/* the top brace and tie end 6 mm under the mast's top, so their round ends do not poke out above it */;")
             .replace("cx+c2*.035,y0+.145,cz+d2*.035,.0045", "cx+c2*.035,y1,cz+d2*.035,.0045").replace("rod(cx+a*.035,y0+.145,cz+b*.035,", "rod(cx+a*.035,y1,cz+b*.035,"))
assert LOOP5.count('y1') == 4


def body(v):
    """the JS that builds the crane body for variant v (1-4, 6) and returns CRB = {pose(r): sets the trolley or the jib's angle for the hook at radius r, gives the hoist rope's top; lt: the aviation light}"""
    return SRC('v%d.js' % v)


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__CRB (0 = as it is)."""
    if page:
        old = lambda loop: ("          " + loop + "          " + JDEF + A_BODY.split('\n')[3].strip() + "\n          " + A_BODY.split('\n')[4].strip()
                            + "\n          const tro=J(.05,.025,.05,'#3b404b',.62,.065,0);return {pose:r=>{tro.position.x=r;return .055},lt:[0,.38,0]};\n")
        fs = [old(LOOP)] + [body(v) for v in (1, 2, 3, 4)] + [old(LOOP5), body(6)]
        rep = ("        /* tower crane on the far side (the comparison page builds the one chosen by window.__CRB) */\n" + HEAD.replace("mh=1.45", "mh=window.__CRB===6?1.1:1.45") + "\n"
               + SRC('common.js') + JHEAD + "\n" + "        const CRB=[" + ",".join("()=>{\n" + f + "        }" for f in fs) + "][window.__CRB||0]();\n")
        cabl = A_CABL.replace(A_TRO + "(new THREE.CylinderGeometry(.002,.002,1,4),mat('#333'));jib.add(cab);",
                              "const cab=CRB.rig?null:new THREE.Mesh(new THREE.CylinderGeometry(.002,.002,1,4),mat('#333'));if(cab)jib.add(cab);")
        hang = ("  let sling,hang=new THREE.Group();jib.add(hang);const SV=.075,dl=.02+SV+PIECE.sb;if(CRB.rig)sling=CRB.rig(hang,dl,PIECE.h);else{mesh(new THREE.BoxGeometry(.04,.04,.04),mat('#f2b230'),hang);"
                + "sling=mesh(mrg(PIECE.sl.map(([u,w])=>{const A=new THREE.Vector3(0,-.02,0),Bv=new THREE.Vector3(u,-dl+PIECE.sb,w),L=A.distanceTo(Bv),c=new THREE.CylinderGeometry(.0013,.0013,L,4);"
                + "c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize()));return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)})),mat('#4a4a4a'),hang)}\n"
                + "  const lm=pm(PIECE.c),load=mesh(PIECE.g,lm,hang);load.position.y=-dl;load.userData.nosnow=sling.userData.nosnow=1;window.__CRF={jib,hang,CRB};")
        pose = "jib.rotation.y=-f;const rt=CRB.pose(r,h);hang.position.set(r,h,0);hang.rotation.y=yw+f;if(cab){cab.position.set(r,(rt+h+.02)/2,0);cab.scale.y=Math.max(.001,rt-h-.02)}"
        light = "bl.removeFromParent();if(CRB.lights)CRB.lights(bl);else{bl.position.set(...CRB.lt);jib.add(bl)}"
        return [(A_BODY, rep), (A_CABL, cabl), (A_HANG, hang), (A_HT, "HT=CRB.rig?.16:-.08"), (A_POSE, pose), (A_LIGHT, light)]
    if variant == 0:
        return []
    if variant == 5:
        return [(LOOP, LOOP5)]
    if variant == 6:
        rep = ("        /* tower crane on the far side, " + DESC[6] + " */\n" + HEAD6 + "\n" + SRC('common.js') + JHEAD + "\n"
               + "        const CRB=(()=>{\n" + body(6) + "        })();\n")
        return [(A_BODY, rep), (A_CABL, ""), (A_HANG, HANG6), (A_HT, "HT=.16"), (A_POSE, POSE6), (A_LIGHT, LIGHT6)]
    rep = ("        /* tower crane on the far side, " + DESC[variant] + " */\n" + HEAD + "\n" + SRC('common.js') + JHEAD + "\n"
           + "        const CRB=(()=>{\n" + body(variant) + "        })();\n")
    return [(A_BODY, rep), (A_TRO, "const cab=new THREE.Mesh"), (A_POSE, POSE), (A_LIGHT, LIGHT)]


POSE = "jib.rotation.y=-f;const rt=CRB.pose(r);hang.position.set(r,h,0);hang.rotation.y=yw+f;cab.position.set(r,(rt+h+.02)/2,0);cab.scale.y=Math.max(.001,rt-h-.02);"
LIGHT = "bl.removeFromParent();bl.position.set(...CRB.lt);jib.add(bl);"


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in (('body', A_BODY), ('loop', LOOP), ('trolley', A_TRO), ('cable', A_CABL), ('hang', A_HANG), ('travel', A_HT), ('pose', A_POSE), ('light', A_LIGHT)):
            n = src.count(anc)
            print('%-8s %d' % (name, n))
            bad |= n != 1
        if bad:
            print('not ok: apply ../crane/fix_crane.py --variant 4 first (or the app has changed)')
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    out = apply(src, edits(a.variant))
    dst = a.out or a.src
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', dst, len(out))


if __name__ == '__main__':
    main()
