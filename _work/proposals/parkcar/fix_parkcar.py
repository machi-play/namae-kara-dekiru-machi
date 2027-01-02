#!/usr/bin/env python3
"""[parkcar] 「市役所の車を車道の車ぐらいリアルに」: the cars parked at the city hall (and the hospital, which uses the same builder) were three boxes on four plain
wheels. They are now the street's car in small (its parts at .235: body, bumper band, glass, roof, bonnet and boot lids, tyres with hubs, head lamps, tail lamps),
as long and almost as wide as before, so they fit their bays.
The roof of these and of the street's cars (sedan, hatchback, estate, taxi) now reaches just past the glass, which showed a pale line round the roof from above.
usage: fix_parkcar.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = ("c.userData.rvCar=1;g.add(c);const M=(geo,cl,o)=>{const m=new THREE.Mesh(geo,mat(cl,o));m.castShadow=true;c.add(m);return m};\n"
       "          M(new THREE.BoxGeometry(.11,.04,.2),col).position.set(0,.04,0);M(new THREE.BoxGeometry(.095,.035,.1),'#2d3a48',{roughness:.2}).position.set(0,.077,-.01);M(new THREE.BoxGeometry(.1,.008,.104),col).position.set(0,.097,-.01)/* .104: no face flush with the cabin glass */;\n"
       "          [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>M(new THREE.CylinderGeometry(.02,.02,.018,10).rotateZ(Math.PI/2),'#222').position.set(a*.052,.02,b*.065))};")
NEW = ("c.userData.rvCar=1;g.add(c);/* [parkcar] the street's car in small (its parts at .235), its nose toward +z */const S=.235,M=(geo,cl,o)=>{const m=new THREE.Mesh(geo.scale(S,S,S),mat(cl,o));m.castShadow=true;c.add(m)},bx=(w,h,d,x,y,z)=>new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z);\n"
       "          M(bx(.42,.15,.92,0,.07,0),col);M(bx(.436,.042,.94,0,.078,0),'#5b6068');M(bx(.38,.1,.5,0,.22,-.04),'#2f3d4d',{roughness:.25});M(bx(.39,.04,.51,0,.32,-.04),col)/* the roof reaches just past the glass all round, so the glass's shiny top never shows as a pale line from above */;M(bx(.4,.03,.2,0,.2,.29),col);M(bx(.4,.03,.16,0,.2,-.36),col);\n"
       "          [[-1,1],[1,1],[-1,-1],[1,-1]].forEach(([a,b])=>{M(new THREE.CylinderGeometry(.085,.085,.05,10).rotateZ(Math.PI/2).translate(a*.2,.085,b*.29),'#24262b');M(new THREE.CylinderGeometry(.045,.045,.066,8).rotateZ(Math.PI/2).translate(a*.2,.085,b*.29),'#c9ccd1')});\n"
       "          [-.13,.13].forEach(x=>{M(bx(.08,.04,.012,x,.15,.462),'#fff3c4',{emissive:'#fff3c4',emissiveIntensity:.3});M(bx(.08,.035,.012,x,.15,-.462),'#d8322c')})};")
ROAD = ("[bx(.38,.1,.5,0,.22,-.04),'#2f3d4d',{roughness:.25}],[bx(.36,.04,.46,0,.32,-.04),roofCol||col],",
        "[bx(.38,.1,.5,0,.22,-.04),'#2f3d4d',{roughness:.25}],[bx(.39,.04,.51,0,.32,-.04)/* [parkcar] the roof reaches just past the glass all round, so the glass's shiny top never shows as a pale line from above */,roofCol||col],")
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for o, n in [(OLD, NEW), ROAD]:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
