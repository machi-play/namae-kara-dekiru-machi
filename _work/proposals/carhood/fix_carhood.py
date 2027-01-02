#!/usr/bin/env python3
"""[carhood] 「ここの凹凸が気になるかも」 (the car's bonnet): the bonnet and the boot lid were slabs 1 cm narrower than the body, standing 1 cm proud of it and stopping
7 cm short of the nose and the tail, so a step ran round each of them. On the street's cars, the patrol car and the cars parked at the city hall and the hospital:
  --variant 1  no lids: the body's own flat top is the bonnet and the boot
  --variant 2  the bonnet and the boot are wedges as wide as the body, on its top: 1.6 cm high at the glass, falling to 2 mm at the nose / the tail (no step, a gentle slope)
usage: fix_carhood.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2])
a = ap.parse_args(); v = a.variant
t = open(a.src, encoding='utf-8').read()
WG = "wg=(za,zb)=>{const g=bx(.42,.016,Math.abs(zb-za),0,.22,(za+zb)/2),p=g.attributes.position;for(let i=0;i<p.count;i++)if(p.getY(i)>.23&&Math.abs(p.getZ(i)-zb)<1e-6)p.setY(i,.222);return g}/* [carhood] the bonnet / the boot: a wedge on the body's top, from the glass (za) down to the nose or the tail (zb) */"
E = [(",\n        [bx(.4,.03,.2,0,.2,.29),col],[bx(.4,.03,.16,0,.2,-.36),col]];", "];" if v == 1 else ",\n        [wg(.21,.46),col],[wg(-.29,-.46),col]];", 1),
     (",[bx(.4,.03,.2,0,.2,.29),W],[bx(.4,.03,.16,0,.2,-.36),W],", "," if v == 1 else ",[wg(.21,.46),W],[wg(-.29,-.46),W],", 1),
     ("M(bx(.4,.03,.2,0,.2,.29),col);M(bx(.4,.03,.16,0,.2,-.36),col);", "" if v == 1 else "{const " + WG + ";M(wg(.21,.46),col);M(wg(-.29,-.46),col)}", 0)]
if v == 2:
    E.append(("cy=(rt,rb,h,n,x,y,z)=>new THREE.CylinderGeometry(rt,rb,h,n).translate(x,y+h/2,z);\n    /* cars: chunky body,", "cy=(rt,rb,h,n,x,y,z)=>new THREE.CylinderGeometry(rt,rb,h,n).translate(x,y+h/2,z),\n      " + WG + ";\n    /* cars: chunky body,", 1))
for old, new, n in E:
    c = t.count(old)
    if (n and c != n) or (not n and c not in (1, 2)):
        sys.exit('anchor x%d: %s' % (c, old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', v); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
