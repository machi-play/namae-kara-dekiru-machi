#!/usr/bin/env python3
"""[lmpeople] people at the landmarks that had none (user, 12/31: "put people at the lookout park and such places").
Standing figures only, built with the landmarks' own person() (the pill figure on two legs that the station's travellers and the stage's crowd use),
in clothes colours those figures already wear, chosen from a private stream (rng(T.seed^0x1a9e0^...)): no existing stream gains or loses a draw.
They stay out in winter and at night, as the existing landmark figures do. No motion, nothing per frame.
Parts (--part, default all):
  lookout   on the wooden deck (the lookout the town builds: LKOPT.v 1; the terrace and timber-tower options, not in use, get nobody):
            one at the telescope, three at the rail over the view (the rail ones only where the deck is wide enough)
  fountain  three on the middle paving ring between the benches, one nearer the basin watching the water (the card already speaks of people here)
  tower     two talking at the front of the plaza left of the way in, one on the right looking up at the tower (feet between the paving's joint lines)
  park      two grown-ups on the paved square, two children (smaller figures) on the sand beside the slide's chute and near the swings
usage: fix_lmpeople.py (--check | -o OUT) --src IN [--part lookout,fountain,tower,park]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default='lookout,fountain,tower,park')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
HELP = ("p.add(b,h);par.add(p);return p};",
        "\n      /* [lmpeople] a visitor standing still at a landmark: one of the town's people (person), soles at height y on par (a figure's soles are .028 above its origin), turned by ry;"
        " clothes in the colours the town's other standing and seated figures wear, from a stream of this landmark's own */"
        "\n      const lmQ=rng(T.seed^0x1a9e0^k.length*131),lmC=['#d9534f','#3d78b0','#ff922b','#4dabf7','#ffb400','#7bd389','#ff8fab','#ffffff'],lmStand=(par,x,y,z,ry=0,sc=.8)=>{const p=person(x,z,lmC.splice(lmQ()*lmC.length|0,1)[0],sc,par);p.position.y=y-.028;p.rotation.y=ry+(lmQ()-.5)*.3;return p};")
P = {
 'lookout': [
  ("(wide?[cx-.27,cx+.27]:[cx]).forEach(x=>bench(x,.5,0,dy));scope(cx,.8,dy);",
   "/* [lmpeople] on the deck: one at the telescope's eyepieces (3 mm off the deck's middle, where a plank joint runs: the figure is not lifted onto the joint), and where the deck is wide enough"
   " three at the rail over the view, 2 cm off the rail, 8 cm or more from the side rails, their feet between the plank joints (every .24 from the middle) */"
   "{lmStand(vg,cx+.003,dy,.715);const h=(dr-dl)/2-.08,a=h>=.3?.3:h>=.2?.2:0;if(a){lmStand(vg,cx-a,dy,.86);lmStand(vg,cx-a+.085,dy,.86);lmStand(vg,cx+a,dy,.86)}}")],
 'fountain': [
  ("        /* benches, flower beds, lamps, a few strollers */",
   "\n        /* [lmpeople] the strollers: three on the middle paving ring (top .047) between the benches, one on the inner ring (top .049, between its joint lines) watching the water; all turned to the fountain, off the way in at the front */"
   "\n        [[160,.62,.047],[168.5,.62,.047],[15,.62,.047],[-27,.5,.049]].forEach(([d,r,y])=>{const c=Math.cos(d*Math.PI/180),s=Math.sin(d*Math.PI/180);lmStand(g,c*r,y,s*r,Math.atan2(-c,-s))});\n")],
 'tower': [
  ("        lant(-.42,.62);lant(.42,.62);lant(-.55,-.2);lant(.55,-.2);",
   "\n        /* [lmpeople] on the plaza's tiles (top .064), feet between the joint lines: two talking left of the way in (clear of the lantern, the corner bed and the steps), one on the right looking up at the tower */"
   "\n        lmStand(g,-.35,.064,.75);lmStand(g,-.35,.064,.85,Math.PI);lmStand(g,.35,.064,.75,Math.PI);")],
 'park': [
  ("        /* round low-poly trees */",
   "        /* [lmpeople] two grown-ups on the paved square, clear of the bench, the lamp and the way in; two children on the sand, one beside the foot of the slide, one near the swings (outside the swinging seat's reach) */"
   "\n        lmStand(g,.32,GP,.2,Math.PI);lmStand(g,.39,GP,.115,Math.PI);lmStand(g,-.28,GS,-.2,-Math.PI/2,.55);lmStand(g,.2,GS,-.22,Math.PI*.8,.55);\n")],
}
parts = [p for p in a.part.split(',') if p]
for p in parts:
    if p not in P:
        sys.exit('unknown part %s (have: %s)' % (p, ','.join(P)))
R = [(o, n.lstrip('\n') + o) if o.startswith('        /*') else (o, o + n) for o, n in ([HELP] if parts else []) + [x for p in parts for x in P[p]]]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
