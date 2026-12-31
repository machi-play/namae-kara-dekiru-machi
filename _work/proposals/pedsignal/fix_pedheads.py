#!/usr/bin/env python3
"""[pedheads] the pedestrian signal heads follow the Japanese layout (user, 12/31: "the pedestrian signal faces the wrong way";
"pedestrian signals are on both sides of a zebra crossing, aren't they?").
Before: every signal pole carried exactly one pedestrian head, facing back along its own street, whether or not a crossing ended
there; most crossings had a head at one end only, and at the top of a T a head showed its lamps to a pavement that just runs on.
Now every zebra crossing of a signalled junction has a head at each end, each seen from the opposite kerb and aimed at the middle of
the crossing's other end, showing the phase the walkers use for that crossing (the axis they walk along: people cross a street while its cars wait):
 - a signal pole stands on the pavement at the left end of the crossing of the street it stands on: it carries a head facing across
   that street (toward its mast arm's side), and, if there is a side street on its left, a second head at right angles, facing back
   along its own street for the people crossing the side street toward it (as before); a head that would face no crossing is gone
 - the one corner of a T-junction that has no signal pole (the stem's far side) gets a slim post of its own, as tall as the heads,
   standing where a crossroads would have its fourth pole, carrying the same two heads at its top
 - each head is held off the pole by two short arms (above and below), so that two heads on one pole do not run into each other;
   one yellow push-button box per pole or post, under the head of the crossing at its foot
The head is built in one place (pedHead) from shared shapes. No random draw is involved; cars, walkers and the zebras are untouched.
Replaces pedsignal/fix_pedturn.py (do not apply both).
usage: fix_pedheads.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("const hoodG=new THREE.CylinderGeometry(.023,.023,.03,10,1,true,Math.PI/2,Math.PI).rotateX(Math.PI/2),",
      "/* [pedheads] a pedestrian head on parent p (a pole's or post's group), facing rotY about the pole (0: the group's +z, PI/2: its +x), its lamps showing axis pa's walk phase: the housing with the two arms that hold it off the pole (one shape), red over green, and, if btn, the pole's push-button box under it */\n"
      "        const phG=BGU.mergeGeometries([new THREE.BoxGeometry(.042,.088,.028),...[.03,-.03].map(v=>new THREE.BoxGeometry(.012,.008,.017).translate(0,v,-.0225))]),lampG=new THREE.BoxGeometry(.03,.034,.004),btnG=new THREE.BoxGeometry(.03,.045,.022),postG=new THREE.CylinderGeometry(.008,.01,.41,6).translate(0,.205,0),\n"
      "          pedHead=(p,rotY,pa,btn)=>{const ph=new THREE.Group();ph.rotation.y=rotY;ph.position.set(Math.sin(rotY)*.037,.36,Math.cos(rotY)*.037);p.add(ph);M3(phG,bodyM,0,0,0,ph);[['r',.021],['g',-.021]].forEach(([k,yy])=>M3(lampG,LMAT['p'+pa+k],0,yy,.015,ph));if(btn)M3(btnG,btnM,0,-.13,-.013,ph)},\n"
      "          hoodG=new THREE.CylinderGeometry(.023,.023,.03,10,1,true,Math.PI/2,Math.PI).rotateX(Math.PI/2),"),
     ("DIR.forEach(([hx,hz],d)=>{if(!link(c,opp(d)))return;const lx=hz,lz=-hx,st=!link(c,d),fa=",
      "DIR.forEach(([hx,hz],d)=>{/* [pedheads] zb: a zebra lies across that street; where no car comes this way (no pole) but the street ahead has a zebra, a post for its pedestrian heads stands in the pole's place */const zb=e=>nb(c,e)?.t==='road',pole=link(c,opp(d));if(!pole&&!zb(d))return;const lx=hz,lz=-hx,st=pole&&!link(c,d),fa="),
     ("          M3(new THREE.CylinderGeometry(.013,.017,.66,8).translate(0,.33,0),poleM,0,0,0,g);M3(SPH(.015,8,6),poleM,0,.66,0,g);",
      "          if(pole){M3(new THREE.CylinderGeometry(.013,.017,.66,8).translate(0,.33,0),poleM,0,0,0,g);M3(SPH(.015,8,6),poleM,0,.66,0,g);"),
     ("M3(hoodG,hoodM,x,0,.032,hd)});\n"
      "          const ph=new THREE.Group();ph.position.set(0,.36,.024);g.add(ph);\n"
      "          M3(new THREE.BoxGeometry(.042,.088,.028),bodyM,0,0,0,ph);\n"
      "          [['r',.021],['g',-.021]].forEach(([k,yy])=>M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+a+k],0,yy,.015,ph));\n"
      "          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.13,0,ph)})})}",
      "M3(hoodG,hoodM,x,0,.032,hd)})}else M3(postG,poleM,0,0,0,g);\n"
      "          /* [pedheads] the heads: one facing across this street (the zebra at the pole's foot, walked on the other axis's phase), one facing back along it for the zebra of the side street on the left (walked on this axis's phase); each only where that zebra is, and each turned about the pole to look at the middle of its zebra's other end (.64 out from the junction's middle, .41 across) */\n"
      "          const hx2=!st&&zb(d),hz2=zb(DIR.findIndex(([u,v])=>u===lx&&v===lz));if(hx2)pedHead(g,Math.atan2(la+.41,fa-.64),a==='i'?'j':'i',true);if(hz2)pedHead(g,Math.atan2(la-.64,fa+.41),a,!hx2)})})}")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
