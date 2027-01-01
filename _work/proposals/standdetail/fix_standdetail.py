#!/usr/bin/env python3
"""[standdetail] The apple orchard's stand (直売所) was a plain brown box with a tilted slab on it: it could not be read as a
building, and an open wedge showed between the flat wall top and the sloping roof.
Now it is a small open-fronted roadside stand inside the same footprint (shed .34 x .2, roof .4 x .3 in plan):
four corner posts and a front beam, boarded back and side walls with battens, a dark lining on the back wall seen
through the open front over the counter, a floor, and a lean-to tin roof with ribs and a fascia board. The roof now
falls to the back (high over the open front, so one sees in); every wall, post and batten has a top that follows the
roof and ends 3 mm inside it, so no gap is left under the roof. The counter, crates, apples, winter shutter, sign and
banners are untouched; the shutter closes the front between the posts as before.
  --variant 1  the shed as above
  --variant 2  the same, with a shelf on the back wall and a short red and white noren under the front beam
               (taken in for the winter, when the shutter is down)
No random stream is touched.
Usage: fix_standdetail.py --src IN (--check | -o OUT) --variant 1|2"""
import argparse, os, sys
A1 = "box(.34,.15,.2,hx,GY,hz,'#a9784a',{},RYA);"
A2 = "put(new THREE.BoxGeometry(.4,.014,.3).rotateX(-.16).rotateY(RYA).translate(hx+ox*.15,GY+.165,hz+oz*.15),'#8a4b3a');"
B1 = ("/* [standdetail] an open-fronted shed: u runs across it, v to the back, y up from the ground. bx: a box at (u,y,v); col: a part standing at (u,v) from y0 whose top follows the roof and ends 3 mm inside it; RT: a part laid in the roof's slope */"
      "const TW='#a9784a',TD='#7a5a3a',bx=(w,h,d,u,y,v,c)=>{const [dx,dz]=DW(u,v);box(w,h,d,hx+dx,GY+y,hz+dz,c,{},RYA)},"
      "col=(w,d,u,v,c,y0=0)=>{const g=new THREE.BoxGeometry(w,1,d),p=g.attributes.position,[dx,dz]=DW(u,v);for(let i=0;i<p.count;i++)p.setY(i,p.getY(i)>0?.1428-.1614*(v+p.getZ(i)):y0);put(g.rotateY(RYA).translate(hx+dx,GY,hz+dz),c)},"
      "RT=(g,c)=>put(g.rotateX(.16).rotateY(RYA).translate(hx+ox*.15,GY+.15,hz+oz*.15),c);"
      "/* [standdetail] the floor, the boarded back and side walls, and a dark lining on the back wall */"
      "bx(.318,.003,.191,0,0,-.0055,'#8d8375');col(.34,.012,0,.094,TW);col(.316,.003,0,.0875,'#6b4f3a');"
      "[-1,1].forEach(e=>{col(.012,.2,e*.164,0,TW);"
      "/* [standdetail] corner posts, 2 mm proud of the walls, and battens on the side wall */"
      "[-.092,.092].forEach(v=>col(.022,.02,e*.161,v,TD));[-.03,.03].forEach(v=>col(.003,.006,e*.1705,v,TD))});"
      "/* [standdetail] battens on the back wall, and the beam over the open front */"
      "for(let k=-2;k<3;k++)col(.006,.003,k*.06,.1005,TD);col(.32,.016,0,-.092,TD,.135);")
B2 = ("/* [standdetail] the tin roof, high over the front and falling to the back, its ribs, and a fascia board along the front eave */"
      "RT(new THREE.BoxGeometry(.398,.014,.2955).translate(0,0,.00225),'#8a4b3a');"
      "for(let k=0;k<10;k++)RT(new THREE.BoxGeometry(.01,.004,.293).translate(-.18+k*.04,.008,.0025),'#a05c48');"
      "RT(new THREE.BoxGeometry(.4,.025,.0045).translate(0,-.0035,-.14625),TD);")
V2 = ("/* [standdetail] a shelf on the back wall; a short noren under the beam, taken in for the winter */"
      "bx(.3,.006,.03,0,.085,.072,'#c99a62');"
      "if(!W)for(let k=0;k<5;k++)bx(.058,.025,.002,-.12+k*.06,.112,-.1005,k%2?'#f4ead8':'#d9412b');")
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    p.add_argument('--variant', required=True, choices=['1', '2'])
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for x in (A1, A2):
        if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:50]))
    if a.check: print('ok'); return
    if not a.o: sys.exit('need -o')
    if os.path.realpath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    t = t.replace(A1, B1).replace(A2, B2 + (V2 if a.variant == '2' else ''))
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
