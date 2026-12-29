#!/usr/bin/env python3
"""[towerdoor3] 展望タワーの自動ドアを大きく (12/29: 「自動ドアの大きさが小さい。せっかく土台を高くしたのでおおきくして」). On the tall one-storey hall (towerbase 案1, in the app)
the automatic door of fix_towerdoor2.py was still the size made for the old low base (2.4 m wide, 1.2 m high). Now it is one and a half times as wide and as high
(3.6 m by 1.75 m: a hall's entrance), every part of it in proportion; the canopy over it is wider and higher (8 mm over the door's head, as before) and the
name board moves up, with wall between it and the canopy, still under the hall's cap.
--variant 1: aluminium silver frame; --variant 2: dark bronze frame (as in fix_towerdoor2.py).
--glass tint (as before: glossy tinted glass) | bright (a paler blue, matt: it no longer reads dark).
usage: fix_towerdoor3.py --variant 1|2 (--check | -o OUT) --src IN   (IN: the app with towerbase 案1; never writes inside /home/user/name-town/)"""
import argparse, os, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('td2', os.path.join(H, 'fix_towerdoor2.py')); td2 = importlib.util.module_from_spec(sp); sp.loader.exec_module(td2)
K = '1.5'
def scaled(tpl):
    for a, b in [("D=(x0,x1,y0,y1,z0,z1,c,o)=>B(x1-x0,y1-y0,z1-z0,c,(x0+x1)/2,by+y0,BS+(z0+z1)/2,o||{},false)",
                  "K=%s/* [towerdoor3] the door's size against the first one's */,D=(x0,x1,y0,y1,z0,z1,c,o)=>B((x1-x0)*K,(y1-y0)*K,z1-z0,c,(x0+x1)/2*K,by+y0*K,BS+(z0+z1)/2,o||{},false)" % K),
                 ("new THREE.BoxGeometry(.0035,.034,.0006)", "new THREE.BoxGeometry(.0035*K,.034*K,.0006)"),
                 (",(a+b)/2-s*.008,by+.072,Z+.0099,", ",((a+b)/2-s*.008)*K,by+.072*K,Z+.0099,"),
                 ("r2.position.x+=.009;r2.position.y-=.004", "r2.position.x+=.009*K;r2.position.y-=.004*K"),
                 ("new THREE.CircleGeometry(.0065,16)", "new THREE.CircleGeometry(.0065*K,16)"),
                 (",s*.014,by+.056,Z+.0101,", ",s*.014*K,by+.056*K,Z+.0101,")]:
        if tpl.count(a) != 1:
            sys.exit('door template anchor: ' + a[:40])
        tpl = tpl.replace(a, b)
    return tpl.replace('[towerdoor2] an automatic sliding door', '[towerdoor2, towerdoor3] an automatic sliding door of a hall (3.6 m by 1.75 m)')
CAN = ("B(.3,.012,.066,'#b9b5ae',0,by+.138,BS+.027)/* the canopy: its back 6 mm into the wall, its underside 8 mm over the door's top */;",
       "B(.44,.012,.066,'#b9b5ae',0,by+.1835,BS+.027)/* the canopy: its back 6 mm into the wall, its underside 8 mm over the door's top ([towerdoor3]: wider and higher, with the larger door) */;")
SGN = ("B(.34,.07,.02,'#ffffff',0,by+.235-.035,BS+.01,{},false);sign('展望タワー','#d6413a','#ffffff',.32,.06,0,by+.235,BS+.022);",
       "B(.34,.07,.02,'#ffffff',0,by+.275-.035,BS+.01,{},false);sign('展望タワー','#d6413a','#ffffff',.32,.06,0,by+.275,BS+.022);")
ap = argparse.ArgumentParser(); ap.add_argument('--variant', type=int, choices=[1, 2], required=True); ap.add_argument('--glass', choices=['tint', 'bright'], default='tint'); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old in (td2.A, CAN[0], SGN[0]):
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
if 'const TDS=' in t:
    sys.exit('already has an automatic door')
fr, st, gc, sl = td2.COL[a.variant]
GO = "gO=lit?emis:{roughness:.18,metalness:.15},"
if td2.TPL.count(GO) != 1:
    sys.exit('door template anchor: glass')
tpl = td2.TPL
if a.glass == 'bright':   # 12/29 「少し暗い色をしている」: the glossy tinted glass mirrors the dark sky and reads dark; a paler blue, matt like the town's other glass
    gc = "'#a9d4ea'"; tpl = tpl.replace(GO, "gO=lit?emis:{roughness:.5,metalness:0},")
t = t.replace(td2.A, td2.TDS + scaled(tpl).replace('@FR@', fr).replace('@ST@', st).replace('@GC@', gc).replace('@SL@', sl)).replace(*CAN).replace(*SGN)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
