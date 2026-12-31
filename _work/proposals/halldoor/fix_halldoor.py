#!/usr/bin/env python3
"""[halldoor] the lit glass of an entrance is one thing (the user: 「扉の半分だけ光るのは違和感」「側面も含めて一個だし、扉の光り方は抑えてほしい」).
Cause: at dusk and at night a pass turns about half of a landmark's lit panes dark, pane by pane; the two leaves of the automatic doors, the porch's
side lights and its glass sides are panes of their own, so one leaf could stay lit while the other went dark.
Change: the automatic doors' leaves (city hall, hospital) and the city hall's porch glass get a light of their own (entE): the pass leaves it on
(it still takes its random draw, so every other window is lit or dark as before), and it is calmer than a window's light.
  --glow 1  a little calmer:  strength 1.2 -> .8 at night, .85 -> .57 at dusk
  --glow 2  clearly calmer:   .4 at night, .28 at dusk (default)
Day looks are untouched (the glass is not lit by day); the school's doors are dark glass at dusk and at night, as before.
usage: fix_halldoor.py (--check | -o OUT) --src IN [--glow N]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--glow', type=int, choices=[1, 2], default=2)
a = ap.parse_args()
n, d = {1: ('.8', '.57'), 2: ('.4', '.28')}[a.glow]
EDITS = [("lampE=Object.assign({},emis,{name:'lamp'});",
          "lampE=Object.assign({},emis,{name:'lamp'}),\n      /* [halldoor] the glass of an entrance (the automatic doors' leaves, a porch's side lights and glass sides): a lit lobby seen through glass, "
          "calmer than a window's light, and one thing - the night pass leaves every pane of it on */entE=Object.assign({},emis,{name:'entry',emissiveIntensity:night?%s:%s});" % (n, d)),
         ("go2=lit?emis:{roughness:.05,metalness:.3};", "go2=lit?entE/* [halldoor] */:{roughness:.05,metalness:.3};"),
         ("po=lit?emis:{roughness:.05,metalness:.3}/* the doors' own glass */", "po=lit?entE/* [halldoor] */:{roughness:.05,metalness:.3}/* the doors' own glass */"),
         ("if(s?(s.off??=wq()<.5):wq()<.5)m.material=off}",
          "if((s?(s.off??=wq()<.5):wq()<.5)&&mt.name!=='entry'/* [halldoor] an entrance's glass stays lit as one; its draw is taken all the same, so the other panes fall as before */)m.material=off}")]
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
