#!/usr/bin/env python3
"""[carspawn] later_list 15: how a car leaves / comes back at a road end on the island edge, without its cut-open inside showing.

  python3 fix_carspawn.py --variant V -o OUT [--src index.html]   write the patched app to OUT (-o is required: nothing is ever written in place)
  python3 fix_carspawn.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在): the island-edge clip planes slice the car as it drives off, its hollow inside shows
  --variant 1  フェード: the car fades out over its last half cell before the edge (and in again after coming back), gone before the edge can cut it
  --variant 2  縮んで消える: the car shrinks to nothing on its base over the same stretch (and grows back when it comes in)
  --variant 2a 縮んで消える・短く: the same smooth shrink over a shorter stretch nearer the edge: it starts when its nose is 25 cm (a quarter cell) from the edge
               and the car is a dot 3 cm before the edge when it goes (2 starts at 61 cm and is practically gone, 1% size, 28 cm before the edge)
  --variant 2b 縮んで消える・鼻先で: it drives at full size until its nose is 4 mm from the edge, then shrinks into its nose, which stays there,
               over the next half car (18 cm); the shrink happens at the edge itself and the car never reaches past it
  --variant 2c 縮んで消える・最後に急に: an ease-in shrink (k = 1 - t^3) from when its nose is 32 cm from the edge: still 98% at 20 cm, 90% at 12 cm,
               70% as its full-size nose would reach the edge, then quickly down to nothing 2 cm before it
  (2, 2a-2c: all car models on the roads are the same 36 cm long, centred; the measure keeps a 1 cm margin (.19).
   At night the lamp glows are hidden the moment their sprite would reach past the edge, so no glow is cut either. A car coming in grows the same way, mirrored.)
  --variant 3  断面にふた: the car is still cut by the edge, but every cut face is drawn as a flat, darker lid in the part's own colour (a die-cast cut model)
  --variant 4  端の覆道: each road end on the island edge gets a short concrete road shed with a dark closed end; the car darkens as it goes in, and the edge
               cuts it only inside the end wall, so the cut is never in view

Only spawn / despawn at the island edge is touched: the per-frame look of each car (fade, scale, darkening) and, in 4, the sheds.
Car movement, junctions, signals, tunnels and the car-vs-train crossing logic are unchanged. Nothing draws from the town's random stream.
Rebased onto main 9df81260 (carshadow): the blob shadow is a child of the car, so it shrinks, fades out (1) and hides with it. Writing main in place is refused.
"""
import argparse, os, sys

# where the cars are set up: each car's own materials (and the tunnel darkening when the town has a tunnel)
A_CS = "const cs={car,mats,seg:segOf(c,din,choose(c,din)),s:0};if(TUNP.length){cs.U=tUni();mats.forEach(m=>tDark(m,cs.U))}"
# after the first pose: the helpers go here
A_POSE = "      CARS.forEach(c=>{c.p=pose(c)});\n"
# before the cars are made: the lid material (3)
A_NCAR = "      const nCar=Math.round("
# per frame: the (currently constant) fade, and the visibility
A_AL = "          const al=1;/* fades out over the last stretch before the island edge, gone before the edge can cut it */"
# (since carshadow: the line ends by laying the car's blob shadow, c.sh, a child of the car, so it moves, shrinks and hides with it)
A_VIS = "          c.car.visible=al>0&&(p.vis||c.seg.kind!=='out'&&c.seg.kind!=='in');tunCar(c);if(c.sh)c.sh()})})}"
VIS_T = "tunCar(c);if(c.sh)c.sh()})})}"
VARIANTS = ['0', '1', '2', '2a', '2b', '2c', '3', '4']
# the shrink of each 縮んで消える variant: the car's size k (1 full, 0 gone) from eo, how far its full-size outer end reaches past the island edge (edgeOver)
SHRINK = {'2': '1-THREE.MathUtils.smoothstep(eo,-.6,-.06)',
          '2a': '1-THREE.MathUtils.smoothstep(eo,-.24,.16)',
          '2b': 'THREE.MathUtils.clamp((.186-eo)/.18,0,1)',
          '2c': '1-Math.pow(THREE.MathUtils.clamp((eo+.31)/.48,0,1),3)'}
SUB = ('2a', '2b', '2c')
# 2a-2c: a lamp glow (a sprite, centred at its local z, half its size wide) is hidden while it would reach past the edge; otherwise shown (a tunnel's own rule, tunCar, has already set it)
GLOW = ("/* no lamp glow reaches past the edge either */{const d=edgeD(c);c.car.children.forEach(o=>{if(!o.isSprite)return;"
        "if(d>=0){const D=DIR[d];if(c.p.x*D[0]+c.p.z*D[1]-N/2+c.sc*k*(o.position.z*(c.p.hx*D[0]+c.p.hz*D[1])+o.scale.x/2)>0){o.visible=false;return}}if(!c.U)o.visible=true})}")

# --- shared helpers: which island-edge road end a car is leaving through or coming in from (1, 2, 4), and how far its outer end reaches past the edge (1, 2)
EDGE_D = ("      /* a car on its way out through a road end on the island edge, or just in from one: the edge's direction (not for tunnels, whose far side is a hill) */\n"
        "      const edgeD=cs=>{const sg=cs.seg;let d;if(sg.kind){const a=sg.f(0),b=sg.f(1),dx=b[0]-a[0],dz=b[1]-a[1],m=Math.abs(dx)>Math.abs(dz)?(dx>0?0:1):(dz>0?2:3);d=sg.kind==='out'?m:opp(m)}\n"
        "        else d=!nb(sg.c,sg.dout)?sg.dout:!nb(sg.c,opp(sg.din))?opp(sg.din):-1;return d>=0&&!nb(sg.c,d)?d:-1};\n")
EDGE_O = ("      /* how far the car's outer end (half a car, .19, from its middle) reaches past that edge; -9 when it is nowhere near one */\n"
        "      const edgeOver=cs=>{const d=edgeD(cs);return d<0?-9:cs.p.x*DIR[d][0]+cs.p.z*DIR[d][1]+.19-N/2};\n")
# 3: the lid on every cut face: a closed part seen from inside through the cut shows its back faces; draw those flat in the part's colour, darkened
CAP = ("      /* the cut faces get a lid: a part seen from inside (through the island edge's cut) shows its back faces, drawn flat in the part's own colour, darker, like the painted cut of a cut model */\n"
       "      const lidM=m=>{const ob=m.onBeforeCompile,ck=m.customProgramCacheKey(),cc={value:m.color.clone().multiplyScalar(.42)};m.side=THREE.DoubleSide;\n"
       "        m.onBeforeCompile=(sh,r)=>{ob.call(m,sh,r);sh.uniforms.uCap=cc;sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nuniform vec3 uCap;')\n"
       "          .replace(/(\\{float dd=dot\\(vTW-uTO|#include <opaque_fragment>)/,'if(!gl_FrontFacing)outgoingLight=uCap;\\n$1')};m.customProgramCacheKey=()=>ck+'cap';m.needsUpdate=true};\n")
# 4: the road sheds at the island-edge road ends
SHED_K = "      const SHL=.42,SHH=.25;\n"
# 4: the cars' own island planes, 2.5 cm inside the edge: a car is cut inside the shed's end wall (.045 thick), not on its outer face, where the cut edges would flicker
SHC = "      /* a car is cut 2.5 cm inside the island edge, within a road shed's end wall, not on its outer face */const SHC=CLIP.map(p=>{const q=p.clone();q.constant-=.025;return q});\n"
SHED = ("      /* a short road shed (覆道) over the outer half of each road end on the island edge: side walls, a roof with a fascia over the mouth, and a closed end at the edge,\n"
        "         dark inside; a car going out darkens as it goes in and is cut by the island edge only inside the end wall */\n"
        "      {const wM=mat('#b7b1a5'),rM=mat('#a29c91'),fM=mat('#c8c2b5'),dM=mat('#1c1b1f'),\n"
        "        B=(g,m,w,h,d,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;g.add(o)};\n"
        "        ports.forEach(([c,d])=>{if(nb(c,d))return;const h=DIR[d],g=new THREE.Group();g.position.set(WX(c.i)+.5+h[0]*.5,topY(c),WX(c.j)+.5+h[1]*.5);g.rotation.y=Math.atan2(h[0],h[1]);world.add(g);\n"
        "          /* local z runs out toward the edge (z=0); the walls stand on the carriageway inside the kerbs, so nothing shares the pavements' or the cliff's faces */\n"
        "          [-1,1].forEach(s=>B(g,wM,.06,SHH,SHL,s*.34,SHH/2,-SHL/2));B(g,rM,.86,.05,SHL,0,SHH+.025,-SHL/2);B(g,fM,.88,.08,.04,0,SHH+.02,-SHL-.01);\n"
        "          /* the closed end fills the bore flush with the island edge (the car is cut inside it, see SHC), its inside dark */\n"
        "          B(g,wM,.62,SHH,.045,0,SHH/2,-.0225);B(g,dM,.62,SHH,.03,0,SHH/2,-.06)})}\n")

MAIN = '/home/user/name-town/index.html'


def per_frame(v, page):
    """the per-frame look of one car (replaces the constant fade); returns (al line, vis line)"""
    sub_c = {'2a': 'over the last quarter cell before a road end on the island edge',
             '2b': 'into its nose, which stops 4 mm inside a road end on the island edge, over the last half car',
             '2c': 'late and then quickly (ease-in) over the last third of a cell before a road end on the island edge'}
    al = {'1': "          const al=1-THREE.MathUtils.smoothstep(edgeOver(c),-.5,-.04);/* fades out over the last half cell before a road end on the island edge (and in again after coming in), gone before the edge can cut it */",
          '2': "          const k=1-THREE.MathUtils.smoothstep(edgeOver(c),-.6,-.06),al=k>0?1:0;/* shrinks onto its wheels over the last half cell before a road end on the island edge (and grows back after coming in), gone before the edge can cut it */c.car.scale.setScalar(c.sc*Math.max(k,1e-3));"}
    for s in SUB:
        al[s] = ("          const eo=edgeOver(c),k=" + SHRINK[s] + ",al=k>0?1:0;/* shrinks onto its wheels " + sub_c[s] +
                 " (and grows back the same way after coming in); no part of it ever reaches past the edge */c.car.scale.setScalar(c.sc*Math.max(k,1e-3));")
    vis_tail = {'1': "if(al<1)c.car.children.forEach(o=>{if(o.isSprite)o.visible=o.visible&&al>.5});/* a fading car drops its shadow half way, so no full-dark shadow is left under a faint car "
                "(its blob shadow, where it has one, else its own cast shadow) */{const sh=al>.5;if(c.shd!==sh){c.shd=sh;c.car.traverse(o=>{if(!o.isMesh)return;if(o.material.isShadowMaterial)o.visible=sh;else if(!c.sh)o.castShadow=sh})}}",
                '4': "/* in a road shed: darker the deeper it is, as in a tunnel */if(!c.U.uTn.value){const d=edgeD(c);if(d>=0){const sg=c.seg,h=DIR[d];c.U.uTO.value.set(WX(sg.c.i)+.5+h[0]*.5,0,WX(sg.c.j)+.5+h[1]*.5);c.U.uTD.value.set(h[0],0,h[1]);c.U.uTa.value=SHL-.04;c.U.uTb.value=.1;c.U.uTn.value=1}}"}
    for s in SUB:
        vis_tail[s] = GLOW
    if page:
        a = ("          const eo=edgeOver(c),k=CSK?CSK(eo):1,al=CSV==='1'?1-THREE.MathUtils.smoothstep(eo,-.5,-.04):k>0?1:0;if(CSK)c.car.scale.setScalar(c.sc*Math.max(k,1e-3));")
        vis = A_VIS.replace(VIS_T, "tunCar(c);if(CSV==='1')" + vis_tail['1'] + ";if(CSV==='4')" + vis_tail['4'] + ";if(CSK&&CSV!=='2')" + GLOW + ";if(c.sh)c.sh()})})}")
        return a, vis
    a = al.get(v, A_AL)
    vis = A_VIS.replace(VIS_T, "tunCar(c);" + vis_tail[v] + ";if(c.sh)c.sh()})})}") if v in vis_tail else A_VIS
    return a, vis


def edits(v, page=False):
    """[(old, new)] for variant v (page=True: every variant, chosen at run time by window.__CSV)"""
    if not page and v == '0':
        return []
    E = []
    if page:
        cs = ("const cs={car,mats,sc,seg:segOf(c,din,choose(c,din)),s:0};if(TUNP.length||CSV==='4'){cs.U=tUni();mats.forEach(m=>tDark(m,cs.U))}if(CSV==='3')mats.forEach(lidM);if(CSV==='4')mats.forEach(m=>{m.clippingPlanes=SHC});")
        E.append((A_CS, cs))
        E.append(("    yield;{const CARS=[],", "    yield;{const CSV=String(window.__CSV??'1'),CARS=[],"))
        E.append((A_NCAR, CAP + SHC + A_NCAR))
        csk = "      const CSK={" + ",".join("'%s':eo=>%s" % (s, SHRINK[s]) for s in SHRINK) + "}[CSV];\n"
        E.append((A_POSE, A_POSE + EDGE_D + EDGE_O + csk + SHED_K + "      if(CSV==='4')" + SHED.split("\n", 2)[2].lstrip()))
    else:
        cs = A_CS
        if v in SHRINK:
            cs = cs.replace("const cs={car,mats,", "const cs={car,mats,sc,")
        if v == '3':
            cs += "mats.forEach(lidM);"
        if v == '4':
            cs = cs.replace("if(TUNP.length){cs.U=tUni();mats.forEach(m=>tDark(m,cs.U))}", "cs.U=tUni();mats.forEach(m=>{tDark(m,cs.U);m.clippingPlanes=SHC});")
        E.append((A_CS, cs))
        if v == '3':  # 3 needs no edge measure: the cut stays, only lidded
            E.append((A_NCAR, CAP + A_NCAR))
        elif v == '4':  # 4 darkens by the edge's direction only
            E.append((A_NCAR, SHC + A_NCAR))
            E.append((A_POSE, A_POSE + EDGE_D + SHED_K + SHED))
        else:
            E.append((A_POSE, A_POSE + EDGE_D + EDGE_O))
    a, vis = per_frame(v, page)
    if a != A_AL:
        E.append((A_AL, a))
    if vis != A_VIS:
        E.append((A_VIS, vis))
    return E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    if not a.check and (a.variant is None or not a.out):
        ap.error('--variant V -o OUT, or --check')
    if a.out and os.path.realpath(a.out) == os.path.realpath(MAIN) == os.path.realpath(a.src):
        sys.exit('refusing to write the main app in place: write a copy with -o, or give --src a saved copy of main')
    t = open(a.src, encoding='utf-8').read()
    vs = VARIANTS if a.check else [a.variant]
    bad = 0
    for v in vs:
        for old, new in edits(v):
            n = t.count(old)
            if n != 1:
                bad += 1
                print(f'variant {v}: anchor found {n}x: {old[:80]!r}', file=sys.stderr)
    if a.check:
        print('check', 'FAILED' if bad else 'ok', '(%d variants)' % len(vs))
        sys.exit(1 if bad else 0)
    if bad:
        sys.exit(1)
    for old, new in edits(a.variant):
        t = t.replace(old, new)
    open(a.out, 'w', encoding='utf-8').write(t)
    print('wrote', a.out, 'variant', a.variant)


if __name__ == '__main__':
    main()
