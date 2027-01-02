#!/usr/bin/env python3
"""[portaltop] the ground behind a road tunnel's headwall, where the hill's top is level with the portal's top.

Before: behind the coping every portal got the same turf wedge, from the coping's back (.07 in front of the hill's face, at Hw+.02) back to the face at
Ytop. Over a hill two steps (.6) above the road the headwall's top Hw is .564, the coping's top .592 and Ytop .574: the wedge lay 1.6 to 2.6 cm under the
hill's top and fell 1 cm toward the hill, so the lawn stepped down 2.4 cm at its edge onto a 7 cm strip of another tone (the wedge has the plain
material, the lawn the ground's) before the coping. The wedge was also .94 wide on a headwall .96 wide: 1 cm of the pale wall's top showed at each end.
Now: where the hill's top is level with the coping's top or up to 3 cm over it (a plain lawn cell: not a paved square, not the mountain's field, no pond, no landmark let
into it, no stair notch), the wedge is left out and the lawn itself runs on at the hill's own height, colour and material from 4 mm inside the hill's
face to the coping's back, .984 wide (the coping is .99), ending 8 mm over the coping. That piece has no back face: a face hidden in the hill with its
top edge in the lawn's plane showed through as a dashed hairline along the hill's edge. Over a higher hill the wedge stays, .968 wide, so it covers the
wall's top at both ends. A railway portal keeps the wedge (wider in the same way). No random draw is touched.

usage: fix_portaltop.py --src IN --check | -o OUT"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("const tunBuild=(emit,dh,rail,grassC,bore)=>{",
  "const tunBuild=(emit,dh,rail,grassC,bore,flat)=>{"),
 ("emit(grassC,extU([[-.016,Hw-.037],[D-.07,Hw-.037],[D-.07,Hw+.02],[-.016,Ytop]],-.47,.47));",
  "/* [portaltop] 4 mm wider than the headwall at each end, so none of its pale top shows beside the turf; flat: the hill's own lawn runs to the coping instead (tunRoad) */"
  "if(!flat)emit(grassC,extU([[-.016,Hw-.037],[D-.07,Hw-.037],[D-.07,Hw+.02],[-.016,Ytop]],-.484,.484));"),
 (",info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore);RVT=1;tMesh(parts,world,k,F);",
  ",/* [portaltop] the coping's top over the road; flat: a plain lawn hill cell whose top is level with it or up to 3 cm over it */Hc=tunH(dh,.12+TRR).Hw+.028,"
  "flat=dh>=Hc&&dh<Hc+.03&&n.t==='grass'&&!MSET.has(n)&&!n.wet&&!notchOf(n)&&!(n.o?.k==='lm'&&LFL[n.o.ref.lm]),"
  "info=tunBuild((kd,g)=>parts.push([kd,g]),dh,false,capC(n),bore,flat);RVT=1;tMesh(parts,world,k,F);"
  "/* [portaltop] the hill's lawn carried on at its own height and material from 4 mm inside its face to the coping's back (no wedge, no step); without its back face (in the hill, its top edge in the lawn's plane: a hairline there) */"
  "if(flat){const A=extU([[-.004,Hc-.065],[TUD-.07,Hc-.065],[TUD-.07,dh],[-.004,dh]],-.492,.492).attributes.position.array,V=[];for(let i=0;i<A.length;i+=9)if(Math.max(A[i+2],A[i+5],A[i+8])>-.003)V.push(...A.slice(i,i+9));"
  "put(F(new THREE.BufferGeometry().setAttribute('position',new THREE.Float32BufferAttribute(V,3))),capTone(n,capC(n)),GO(n))}"),
]
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
