#!/usr/bin/env python3
"""[flickerfix] the eight places the flicker check found where two different-looking faces lay in one plane (z-fighting), each fixed by geometry (--part 1..8):

  1  tower, the plaza's entrance steps: the lower step (z .975-1.025) ran 25 mm into the upper one (z .95-1.0), so their end faces (x +-.25, y 0-.02) lay in one plane.
     The lower step now starts at the upper step's face (depth .05 -> .025, centre z 1.0 -> 1.0125): the same visible tread, nothing shared.
  2  school, the clock tower's glass strip: the three transoms were as wide as the glass (.08), their ends in the plane of the glass's sides (x +-.04).
     They are 3 mm shorter at each end (.08 -> .074), still 6 mm proud of the glass.
  3  hospital, the two flower beds by the west wall 「ここが少し重なっている・右に寄せる」: their rim (top .08, 2 mm wider than the bed all round) lay 2 mm over the low
     wall's top (.08), and the tulips' leaves reached into the wall. The beds stand 12 mm further right (x -.95 -> -.938, the same size): the rim is 1 cm clear of the wall.
  4  castle, the right banner's crest: a flat disc .1 mm in front of the cloth. It is now a 2 mm disc set as the left banner's chevron is
     (back 0.1 mm inside the cloth, face 1.9 mm proud of it), the same 14-sided outline. The banners hang on the portal: one face only.
  5  city hall, the car park's front planter: its left end lay in the plane of the asphalt's edge (x .32, y .021-.024). The kerb's left end is 3 mm inside
     the asphalt's edge (its hedge as it was). Skipped when [hallfix]'s planter part is already in the file (it rebuilds that corner).
  6  heart garden, the carpet bed's box rim: its hole was wound the same way as its outline, so three bevelled it the wrong way - the hole grew by the bevel
     (.04 -> .036), its wall turned inside out (facing the rim's own inside) and lay exactly on the first flat heart's side (.036), the same way round.
     The hole is now wound against the outline: its wall faces the bed and is chamfered as the outer one is. Rim: hole .04 -> .034, the wall at .038,
     2 mm inside the first heart's edge (the heart's side is inside the rim). Winter snow cap: hole .033 -> .028, its wall at .033 (lid .011-.028, was .011-.033).
  7  zoo as a small farm, the barn's roof monitor: the dark backing behind the louvres was as long as the slats, their ends in one plane.
     The backing is 2 mm longer at each end (Lz-.03 -> Lz-.026): the slats end inside the dark opening.
  8  zoo, the ticket booth's awning: the slab and its valance were as wide as the booth, their ends in the plane of its side walls where the slab enters the wall.
     Both are 6 mm shorter at each end (W -> W-.012).

No seeded random draw is added, removed or moved.
usage: fix_flickerfix.py (--check | -o OUT) --src IN [--part 1,2,...,8]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default='1,2,3,4,5,6,7,8')
a = ap.parse_args(); parts = [p for p in a.part.split(',') if p]
if not parts or any(p not in list('12345678') for p in parts):
    sys.exit('--part: a comma list of 1..8')
HALLFIX = "/* [hallfix] the car park's front,"
E = {'1': [
    ("B(.5,.02,.05,'#e6e1d8',0,0,1.0);",
     "B(.5,.02,.025,'#e6e1d8',0,0,1.0125)/* [flickerfix] the lower step starts at the upper step's face (it ran 25 mm into it, their ends in one plane) */;")],
  '2': [
    ("[1,2,3].forEach(q=>add(new THREE.BoxGeometry(.08,.012,.018),mul,",
     "[1,2,3].forEach(q=>add(new THREE.BoxGeometry(.074/* [flickerfix] 3 mm short of the glass's sides at each end */,.012,.018),mul,")],
  '3': [
    ("plant(-.95,-.7,.3,.52,1);plant(-.95,-.72,-.08,.2,1);",
     "plant(-.938,-.688,.3,.52,1);plant(-.938,-.708,-.08,.2,1)/* [flickerfix] the beds 12 mm right: their rim (2 mm wider than the bed) is 1 cm clear of the low wall (it lay over the wall's top, as high) */;")],
  '4': [
    ("add(new THREE.CircleGeometry(bw*.24,14),Pv.crest,bx,by-bh*.4,bz+.0044,{},false)}",
     "add(new THREE.CylinderGeometry(bw*.24,bw*.24,.002,14,1,false,Math.PI/2).rotateX(Math.PI/2),Pv.crest,bx,by-bh*.4,bz+.0052,{},false)/* [flickerfix] a 2 mm disc set as the chevron is (it was a flat one .1 mm off the cloth) */}")],
  '5': [
    ("{const p0=PX0,p1=.59,L=p1-p0;B(L,.049,.07,kerb,(p0+p1)/2,.021,.93);",
     "{const p0=PX0,p1=.59,L=p1-p0;B(L-.003,.049,.07,kerb,(p0+p1)/2+.0015,.021,.93)/* [flickerfix] its left end 3 mm inside the asphalt's edge (it lay in the plane of the asphalt's side) */;")],
  '6': [
    ("const shp=(P,hole)=>{const s=new THREE.Shape(P.map(V2));if(hole)s.holes.push(new THREE.Path(hole.map(V2)));return s};",
     "const shp=(P,hole)=>{const s=new THREE.Shape(P.map(V2));if(hole)s.holes.push(new THREE.Path(hole.map(V2).reverse()/* [flickerfix] wound against the outline (three does not turn it): the hole's wall faces the hole and its bevel makes the hole smaller by s */));return s};"),
    ("exS(shp(hp(.004),hp(.04)),Y0,.06,",
     "exS(shp(hp(.004),hp(.034)/* [flickerfix] its inner wall at .038, 2 mm inside the first flat heart's edge (.036) */),Y0,.06,"),
    ("if(winter)exS(shp(hp(.011),hp(.033)),Y0+.052,.014,",
     "if(winter)exS(shp(hp(.011),hp(.028)),Y0+.052,.014,")],
  '7': [
    ("DK.push(Bx(.002,y1-y0,Lz-.03,e*(a+.0005),(y0+y1)/2,0));",
     "DK.push(Bx(.002,y1-y0,Lz-.026/* [flickerfix] 2 mm longer than the slats at each end */,e*(a+.0005),(y0+y1)/2,0));")],
  '8': [
    ("const aw=B(W,.01,.07,'#ee7a3a',tx,.27,tz+D/2+.03);aw.rotation.x=.42;B(W,.02,.006,'#ee7a3a',tx,.245,tz+D/2+.06);",
     "const aw=B(W-.012,.01,.07,'#ee7a3a',tx,.27,tz+D/2+.03);aw.rotation.x=.42;B(W-.012,.02,.006,'#ee7a3a',tx,.245,tz+D/2+.06);/* [flickerfix] the awning's ends 6 mm inside the booth's sides */")]}
t = open(a.src, encoding='utf-8').read()
done = []
for p in '12345678':
    if p not in parts or (p == '5' and HALLFIX in t):
        continue
    for old, new in E[p]:
        if t.count(old) != 1:
            sys.exit('anchor x%d (%s): %s' % (t.count(old), p, old[:60]))
        t = t.replace(old, new)
    done.append(p)
if a.check:
    print('ok', ','.join(done)); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
