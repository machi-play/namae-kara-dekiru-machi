#!/usr/bin/env python3
"""[hokora2] the wayside shrine (祠) (user, 12/31: "the stepping stones are suddenly far apart, and the precinct is too cramped: make it look right").
Before: the torii stood 1.7 m in front of the offering box with the lanterns tucked under its beam, the gravel ended 1.5 m past the torii,
and two stepping stones lay out on the lawn 10 cm apart (5 cm gaps) while the dressed stones inside were 8 mm apart.
Now (t = toward the street): the gravel runs 8 cm further forward (t -.27..+.31, was ..+.23); the torii stands at its front (t .08 -> .2) as the
way in, 2.9 m before the offering box; the dressed stones run on under it to the gravel's front (5 -> 7 stones, same pitch); the lanterns stand
half way between the shrine and the torii (t -.012 -> .06); the two stepping stones outside lie close, in the same rhythm (as deep as the dressed
stones, 1.5 cm apart, t .345 and .4: their far edge .42, where the old one's was .425). No random draw is touched.
usage: fix_hokora.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("Bx(.5,g,.5,0,0,-.02,'#d2cdc2',false);", "Bx(.5,g,.58,0,0,.02,'#d2cdc2',false);/* [hokora2] the gravel 8 cm further forward: room between the shrine and the torii */"),
     ("[-1,1].forEach(e=>{Cy(.009,.222,8,e*.08,g,.08,'#d9442f');Cy(.0115,.016,8,e*.08,g,.08,'#2b2e36')});Bx(.23,.016,.026,0,.23,.08,'#d9442f');Bx(.25,.01,.03,0,.246,.08,'#2b2e36');Bx(.19,.01,.018,0,.19,.08,'#d9442f');",
      "[-1,1].forEach(e=>{Cy(.009,.222,8,e*.08,g,.2,'#d9442f');Cy(.0115,.016,8,e*.08,g,.2,'#2b2e36')});Bx(.23,.016,.026,0,.23,.2,'#d9442f');Bx(.25,.01,.03,0,.246,.2,'#2b2e36');Bx(.19,.01,.018,0,.19,.2,'#d9442f');/* [hokora2] at the gravel's front, the way in */"),
     ("for(let k=0;k<5;k++)Bx(.06,.006,.04,0,g,-.016+k*.048,k%2?'#c4beb2':'#b8b2a6',false);[.3,.4].forEach(t=>Bx(.06,.008,.05,0,0,t,'#b8b2a6',false));",
      "for(let k=0;k<7;k++)Bx(.06,.006,.04,0,g,-.016+k*.048,k%2?'#c4beb2':'#b8b2a6',false);[.345,.4].forEach(t=>Bx(.06,.008,.04,0,0,t,'#b8b2a6',false));/* [hokora2] seven, on under the torii to the gravel's front; the two outside close by, in the same rhythm */"),
     ("[-1,1].forEach(e=>{const s=e*.112,t=-.012;Bx(.034,.01,.034,s,g,t,'#a39d91');", "[-1,1].forEach(e=>{const s=e*.112,t=.06/* [hokora2] half way between the shrine and the torii */;Bx(.034,.01,.034,s,g,t,'#a39d91');"),
     ("rod([-.0745,.184,.08],[.0745,.184,.08],.0015,SH,6);[-.04,0,.04].forEach(s=>shide(s,.184,.08));", "rod([-.0745,.184,.2],[.0745,.184,.2],.0015,SH,6);[-.04,0,.04].forEach(s=>shide(s,.184,.2));"),
     ("/* the 敷石: five dressed stones from the base to past the torii, then the stepping stones to the street */", "/* the 敷石: seven dressed stones from the base to the gravel's front, under the torii, then the stepping stones to the street */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
