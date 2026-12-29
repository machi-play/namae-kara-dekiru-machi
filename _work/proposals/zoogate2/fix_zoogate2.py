#!/usr/bin/env python3
"""zoogate2 (later_list 81, the follow-up to 16): how the zoo gate's green arch meets the red balls on the pillars.
Applies AFTER zoo2 (/home/user/proposals/zoo2/fix_zoo.py --variant 2): it replaces only zoo2's arch-and-collar text (and, for gates 3 and 4, the ball on each pillar).
zoo2's 10 (paw badge on the crown), 11 (leaves at 85 deg), 17, 19, 45 and bed 2 are left exactly as zoo2 writes them. In every gate the arch's crown stays at .78
(tube .022, as zoo2), so the badge (centre .865, radius .065) sits on the crown as before.

  --gate 0  zoo2 as it is: the arch an arc through both balls' centres, a gold collar where it enters each ball (the join in image 241)
  --gate 1  擬宝珠の親柱: the red balls stay on the pillar caps as finials, untouched; the arch rises out of each pillar's inner face (from inside the pillar,
            below its cap) and turns in under the name board, clear of the cap (4 mm inside its inner edge) and of the ball (4 cm)
  --gate 2  玉の上の座金: a gold base ring sits on the top of each ball; the arch's legs come straight down into the rings (a flat semi-ellipse, ends hidden in the rings)
  --gate 3  柱頭で受ける: no balls; a second, smaller cap block (a capital) on each pillar, the arch's legs standing on the capitals (ends hidden in them)
  --gate 4  門柱灯: as 1, but the red balls become white globe lamps on gold bases (lit at dusk and night like the town's windows)

usage:  python3 fix_zoogate2.py [--check] --gate N --src IN -o OUT
        python3 fix_zoogate2.py --param --src IN -o OUT    (test page only: every gate in one file, chosen at build time by window.__ZOG)
  --check   only verify that every anchor occurs exactly once in IN (nothing written)
IN must already carry zoo2 (fix_zoo.py, any bed variant, or its --param page build). Every anchor must match exactly once or nothing is written.
"""
import argparse, sys

ARCH = ("/* the arch springs from the red balls: an arc through both balls' centres (crown at .78, as before), so each end runs straight into its ball toward the centre and ends hidden inside it; "
        "a gold collar round the arch where it enters each ball */const AY=.3938,AR=.78-AY,A0=Math.atan2(.61-AY,.32),AC=.057/AR/* the collar's middle, .057 along the arch from a ball's centre "
        "(the ball's radius .055) */;add(new THREE.TorusGeometry(AR,.022,8,40,Math.PI-2*A0).rotateZ(A0),'#3f8f45',0,AY,E)/* thinner than the name board is deep, so it stays behind the board's "
        "faces */;[A0+AC,Math.PI-A0-AC].forEach(t=>{const m=add(new THREE.CylinderGeometry(.03,.03,.03,16),'#d8ae4a',AR*Math.cos(t),AY+AR*Math.sin(t),E,{flatShading:false,roughness:.45,"
        "metalness:.3});m.rotation.z=t});")
BALL = "add(SPH(.055,14,10),'#e0533c',e*.32,.61,E,{flatShading:false,roughness:.5})"
HEAD = "/* ---- the gate: cream pillars with red balls, a green arch between the balls with the name and a paw badge on its crown, grille gates swung wide open ---- */"

# the arch as a green tube (.022, thinner than the name board is deep, so it stays behind the board's faces) along a path in the gate's plane; its open ends always lie inside a solid
TUBE = "const AT=P=>add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(([x,y])=>new THREE.Vector3(x,y,0))),96,.022,12,false),'#3f8f45',0,0,E,{flatShading:false});"
# gate 1 / 4: one half of the arch a cubic Bezier from inside the pillar (.31,.42) out of its inner face (at about .43) to the crown (0,.78), mirrored
POST = ("/* the arch rises out of each pillar's inner face below the cap (its end inside the pillar) and turns in under the name board: beside the cap it stays 4 mm inside the cap's "
        "edge, 4 cm clear of the finial */" + TUBE +
        "{const bz=(t,a,b,c,d)=>(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d,H=[];for(let i=0;i<=24;i++){const t=i/24;H.push([bz(t,.31,.16,.26,0),bz(t,.42,.45,.8,.78)])}"
        "AT([...H,...H.slice(0,-1).reverse().map(([x,y])=>[-x,y])])}")
# gates 2 / 3: a flat semi-ellipse over the pillars' centres from y0 to the crown, legs vertical, each end sunk .004-.005 into what it stands on
ELL = "{const P=[[.32,Y0-D0]];for(let i=0;i<=40;i++){const a=i/40*Math.PI;P.push([.32*Math.cos(a),Y0+(.78-Y0)*Math.sin(a)])}P.push([-.32,Y0-D0]);AT(P)}"
RING = ("/* the arch stands on the red balls: a gold base ring (座金) seated on the top of each ball, the arch's legs straight down into the rings (a flat semi-ellipse under the crown) */" + TUBE +
        "[-1,1].forEach(e=>add(new THREE.CylinderGeometry(.03,.034,.016,20),'#d8ae4a',e*.32,.66,E,{flatShading:false,roughness:.45,metalness:.3}));const Y0=.668,D0=.004;" + ELL)
CAPI = ("/* the arch stands on the pillars' capitals (no balls): its legs straight down into them, a flat semi-ellipse under the crown */" + TUBE + "const Y0=.585,D0=.005;" + ELL)
CAPITAL = "B(.1,.025,.1,'#e6cd98',e*.32,.56,E)/* a capital: a smaller block on the cap, the arch's foot */"
LAMP = ("add(new THREE.CylinderGeometry(.026,.034,.022,16),'#d8ae4a',e*.32,.571,E,{flatShading:false,roughness:.45,metalness:.3});"
        "add(SPH(.05,16,12),lit?winLit:'#f6f2e6',e*.32,.625,E,lit?{...emis,flatShading:false}:{flatShading:false,roughness:.35});add(SPH(.012,8,6),'#d8ae4a',e*.32,.678,E,{flatShading:false})"
        "/* a gate lamp: a white globe on a gold base, a gold knob on top */")

GATES = {
    1: (POST, None, "/* ---- the gate: cream pillars with red ball finials, a green arch rising from the pillars under the name board, a paw badge on its crown, grille gates swung wide open ---- */"),
    2: (RING, None, "/* ---- the gate: cream pillars with red balls, a green arch standing on the balls in gold rings, the name board and a paw badge on its crown, grille gates swung wide open ---- */"),
    3: (CAPI, CAPITAL, "/* ---- the gate: cream pillars with capitals, a green arch standing on them with the name board and a paw badge on its crown, grille gates swung wide open ---- */"),
    4: (POST, LAMP, "/* ---- the gate: cream pillars with globe lamps, a green arch rising from the pillars under the name board, a paw badge on its crown, grille gates swung wide open ---- */"),
}


def edits(gate, param=False):
    if param:
        sw = "if(!ZG){" + ARCH + "}" + "".join("else if(ZG===%d){%s}" % (k, GATES[k][0]) for k in sorted(GATES))
        bl = "(ZG===3?" + CAPITAL.split('/*')[0] + ":ZG===4?(" + LAMP.split('/*')[0].replace(';', ',') + "):" + BALL + ")"
        return [(ARCH, sw), ("[-1,1].forEach(e=>{B(.12,.5,.12,'#f1dcae',e*.32,.03,E);B(.14,.03,.14,'#e6cd98',e*.32,.53,E);" + BALL + "});",
                             "const ZG=window.__ZOG|0;[-1,1].forEach(e=>{B(.12,.5,.12,'#f1dcae',e*.32,.03,E);B(.14,.03,.14,'#e6cd98',e*.32,.53,E);" + bl + "});")]
    if not gate:  # zoo2 as it is: only check that its arch is there
        return [(ARCH, ARCH)]
    arch, ball, head = GATES[gate]
    R = [(HEAD, head), (ARCH, arch)]
    if ball:
        R.append((BALL, ball))
    return R


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gate', type=int, default=0, choices=[0, *GATES])
    ap.add_argument('--param', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    R = edits(a.gate, a.param)
    for o, n in R:
        c = s.count(o)
        print('%d  %s' % (c, o[:70]))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src); return 0
    if not a.o:
        print('-o OUT is required'); return 2
    for o, n in R:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, '(gate %s)' % ('param' if a.param else a.gate)); return 0


if __name__ == '__main__':
    sys.exit(main())
