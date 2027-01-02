#!/usr/bin/env python3
"""[bellmat] the temple bell's material, made to sit with the rest of the town (soft, matte, low-poly) instead of a glossy metallic green.
Size, position, hanging, the tap swing and the striker stay as they are; only the bell's material (and, in 3 and 4, its own geometry) change.
  --variant 1  matte: the same green-bronze, rough and non-metallic like everything else (no shiny spot)
  --variant 2  old bronze: a dark brown bronze with a soft green patina (緑青) rising from the lip, in streaks and round the crown (a small canvas skin)
  --variant 3  a 梵鐘's own relief: bands (上帯・中帯・下帯, four 縦帯), a grid of 乳 in the upper panels, two 撞座 where the striker hits; matte green
  --variant 4  faceted: a twelve-sided, flat-shaded bell and crown roof in a dark bronze, like the other low-poly things
usage: fix_bellmat.py --variant N --src IN -o OUT | --check [--src IN]   (default src: /home/user/name-town/index.html)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

MAT = "const bm=mat('#5f7f6a',{metalness:.5,roughness:.45,flatShading:false});"
BODY = ("const bl=new THREE.Mesh(new THREE.CylinderGeometry(.045,.055,.12,20),bm);bl.position.y=-.1;bl.castShadow=true;bg.add(bl);"
        "const bt=new THREE.Mesh(SPH(.045,16,8,0,Math.PI*2,0,Math.PI/2),bm);bt.position.y=-.04;bg.add(bt);bg.userData.bell=1;")

V = {
    1: [(MAT, "/* [bellmat] matte like the rest of the town: no metal, no shiny spot */const bm=mat('#4a6a57',{flatShading:false});")],
    2: [(MAT, "/* [bellmat] old bronze: a small painted skin, matte. Dark brown bronze, lightly mottled; a soft green patina (緑青) rising unevenly from the lip, in streaks run down "
              "from the shoulder, and round the crown where the rain sits. The body takes the canvas below .8, the crown roof the strip above it (see buv) */"
              "const bm=(()=>{const c=document.createElement('canvas');c.width=128;c.height=256;const x=c.getContext('2d'),P=a=>`rgba(104,142,126,${a})`,"
              "V=(y0,y1,a0,a1)=>{const g=x.createLinearGradient(0,y0,0,y1);g.addColorStop(0,P(a0));g.addColorStop(1,P(a1));x.fillStyle=g};let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;"
              "x.fillStyle='#4f3e31';x.fillRect(0,0,128,256);for(let i=0;i<40;i++){const u=r()*128,v=r()*256,q=6+r()*10,g=x.createRadialGradient(u,v,0,u,v,q);g.addColorStop(0,'rgba(104,84,64,.35)');g.addColorStop(1,'rgba(104,84,64,0)');x.fillStyle=g;x.fillRect(u-q,v-q,2*q,2*q)}"
              "V(0,51,.55,.05);x.fillRect(0,0,128,51);V(196,256,0,.85);x.beginPath();x.moveTo(0,256);for(let u=0;u<=128;u+=8)x.lineTo(u,214-10*Math.sin(u/128*Math.PI*6)-6*Math.sin(u/128*Math.PI*10+1));x.lineTo(128,256);x.fill();"
              "for(let i=0;i<14;i++){const u=i*9+r()*6,l=40+r()*110,g=x.createLinearGradient(0,52,0,52+l);g.addColorStop(0,P(0));g.addColorStop(.15,P(.45));g.addColorStop(1,P(0));x.fillStyle=g;x.fillRect(u,52,1.5+r()*2,l)}"
              "const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=THREE.RepeatWrapping;return new THREE.MeshStandardMaterial({map:t,roughness:.85,metalness:0})})(),"
              "buv=(G,y0,y1)=>{const U=G.attributes.uv;for(let i=0;i<U.count;i++)U.setY(i,y0+(y1-y0)*U.getY(i));return G};"),
        ("add(new THREE.CylinderGeometry(.01,.01,.022,8),bm,bx,T6+.344,bz);", "add(buv(new THREE.CylinderGeometry(.01,.01,.022,8),.98,1),bm,bx,T6+.344,bz);"),
        (BODY, "const bl=new THREE.Mesh(buv(new THREE.CylinderGeometry(.045,.055,.12,20),0,.8),bm);bl.position.y=-.1;bl.castShadow=true;bg.add(bl);"
               "const bt=new THREE.Mesh(buv(SPH(.045,16,8,0,Math.PI*2,0,Math.PI/2),.8,1),bm);bt.position.y=-.04;bg.add(bt);bg.userData.bell=1;")],
    3: [(MAT, "/* [bellmat] matte like the rest of the town */const bm=mat('#4a6a57',{flatShading:false});"),
        (BODY, BODY + "/* [bellmat] a 梵鐘's relief, low and in the bell's own colour: 上帯 under the shoulder, a thin line under the 乳の間, 中帯, 下帯 above the lip, the 縦帯 down the four sides, "
               "a grid of 乳 in the four upper panels and two 撞座 (low round seats) under the 中帯, facing the striker and away from it; on those two sides the 縦帯 go on only below the striker's reach. "
               "R(y): the body's radius at y; the bands stand straight (not along the taper), at most 2 mm proud */"
               "{const R=y=>.045+(-.04-y)/.12*.01,TL=Math.atan(.01/.12),G=[],ring=(y,h,d)=>G.push(new THREE.CylinderGeometry(R(y-h/2)+d,R(y-h/2)+d,h,20).translate(0,y,0)),"
               "on=(g,y,d,a)=>G.push(g.rotateX(-TL).translate(0,y,R(y)+d).rotateY(a)),band=(y0,y1,a)=>on(new THREE.BoxGeometry(.005,y0-y1,.003),(y0+y1)/2,0,a);"
               "ring(-.045,.006,.0015);ring(-.075,.003,.001);ring(-.0895,.004,.0015);ring(-.153,.008,.002);"
               "for(let k=0;k<4;k++){const a=k*Math.PI/2;band(-.048,-.0875,a);band(k%2?-.118:-.0915,-.149,a);for(let r=0;r<3;r++)for(let c=-1;c<=1;c++)on(SPH(.0028,6,4),-.052-r*.0075,.0002,a+Math.PI/4+c*.3)}"
               "[1,3].forEach(k=>on(new THREE.CylinderGeometry(.004,.008,.003,12).rotateX(Math.PI/2),-.102,0,k*Math.PI/2));"
               "const rl=new THREE.Mesh(BGU.mergeGeometries(G,false),bm);rl.castShadow=true;bg.add(rl)}")],
    4: [(MAT, "/* [bellmat] faceted like the other low-poly things: flat-shaded, matte dark bronze */const bm=mat('#4d4234');"),
        (BODY, "const bl=new THREE.Mesh(new THREE.CylinderGeometry(.045,.055,.12,12),bm);bl.position.y=-.1;bl.castShadow=true;bg.add(bl);"
               "/* the crown roof: a quarter circle turned on twelve sides (a lathe, so it stays faceted) */"
               "const bt=new THREE.Mesh(new THREE.LatheGeometry([0,1,2,3,4].map(i=>new THREE.Vector2(.045*Math.cos(i*Math.PI/8),.045*Math.sin(i*Math.PI/8))),12),bm);bt.position.y=-.04;bg.add(bt);bg.userData.bell=1;")],
}


def apply(t, n):
    for o, w in V[n]:
        if t.count(o) != 1:
            sys.exit('variant %d: anchor x%d: %s' % (n, t.count(o), o[:70]))
        t = t.replace(o, w)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--variant', type=int, choices=sorted(V))
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for n in V:
        apply(t, n)
    print('check ok: variants', *V)
    sys.exit()
if not a.variant:
    sys.exit('give --variant N')
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', o)
