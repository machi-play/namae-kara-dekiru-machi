#!/usr/bin/env python3
"""[halldoor] an entrance at dusk and at night: the lit lobby shows through the two door leaves, both alike and calm; the glass round them is dark
clear glass (the user: 「扉の半分だけ光るのは違和感」「側面も含めて一個だし、扉の光り方は抑えてほしい」「側面って普通光ものだっけ」).
Cause: a pass turns about half of a landmark's lit panes dark, pane by pane; the two leaves of the automatic doors, the porch's side lights and its
glass sides were lit panes of their own, so one leaf could stay lit while the other went dark, and the porch's glass glowed like a lamp.
Change (city hall and hospital; by day nothing changes):
  - the doors' leaves get a light of their own (entE), calmer than a window's, with a dimmer band along the top (the lobby's ceiling seen through the glass);
  - the city hall's porch glass (its sides and the fixed side lights) is unlit glass in the night's glass colour;
  - the pass leaves all of these alone but still takes one random draw for each, so every other window is lit or dark as before;
  - the glow that hung under the city hall's canopy in front of the doors is gone (it lay over the glass as a smear).
  --glow 1  a little calmer:  strength 1.2 -> .8 at night, .85 -> .57 at dusk
  --glow 2  clearly calmer:   .4 at night, .28 at dusk (default)
The school's doors are dark glass at dusk and at night, as before.
usage: fix_halldoor.py (--check | -o OUT) --src IN [--glow N]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--glow', type=int, choices=[1, 2], default=2)
a = ap.parse_args()
n, d = {1: ('.8', '.57'), 2: ('.4', '.28')}[a.glow]
EDITS = [("lampE=Object.assign({},emis,{name:'lamp'});",
          "lampE=Object.assign({},emis,{name:'lamp'}),\n      /* [halldoor] an entrance's glass doors at dusk and at night: the lit lobby seen through them, calmer than a window's light (entE), "
          "and the lobby's ceiling as a dimmer band along the top (entT). The name 'entry' marks an entrance's glass for the night pass */"
          "entE=Object.assign({},emis,{name:'entry',emissiveIntensity:night?%s:%s}),entT=Object.assign({},entE,{name:'lamp',emissiveIntensity:entE.emissiveIntensity*.5});" % (n, d)),
         ("go2=lit?emis:{roughness:.05,metalness:.3};", "go2=lit?entE/* [halldoor] */:{roughness:.05,metalness:.3};"),
         ("B(w/2-.008,h-.014,.008,gc,px+e*w/4,py+.007,pz+.011,go2,false);",
          "B(w/2-.008,h-.014,.008,gc,px+e*w/4,py+.007,pz+.011,go2,false);if(lit)B(w/2-.013,h*.16,.004,gc,px+e*w/4,py+h*.84-.0095,pz+.0155,entT,false)/* [halldoor] the ceiling's band: 2.5 mm proud of the leaf and 2.5 mm in from its top and sides, behind the stile's face */;"),
         ("pg=lit?winLit:'#c4dde8',po=lit?emis:{roughness:.05,metalness:.3}/* the doors' own glass */",
          "pg=lit?/* [halldoor] unlit glass at dusk and at night: the light is the lobby behind the doors, not the porch's glass */(night?glass:mix(glass,'#555a66',.45)):'#c4dde8',"
          "po=Object.assign({roughness:.05,metalness:.3},lit&&{name:'entry'})/* the doors' own glass */"),
         ("ms.forEach(m=>{const mt=m.material;if(!mt||Array.isArray(mt)||!mt.emissive||",
          "ms.forEach(m=>{const mt=m.material;if(mt&&mt.name==='entry'){wq();return}/* [halldoor] an entrance's glass is never switched pane by pane; its draw is taken all the same, so the other panes fall as before */"
          "if(!mt||Array.isArray(mt)||!mt.emissive||"),
         ("          if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(EX,CH-.03,Z1+CD*.5);sp.scale.setScalar(.3);g.add(sp)}\n",
          "          /* [halldoor] no glow hangs under the canopy: the entrance's light is the lobby behind the doors */\n")]
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
