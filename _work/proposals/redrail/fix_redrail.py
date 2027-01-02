#!/usr/bin/env python3
"""[redrail] the vermilion railing (高欄) round each upper storey of the five-storey pagoda: its posts no longer run up through the top rail.

Before: every post (1 cm square) rose from the floor through both rails and stood 4 mm (along x) or 9 mm (along z) above the top rail,
so a small block sat on the rail at each post, and the rails ran through the middle of the posts.

  v1 (組高欄, as on the railings of 法隆寺の五重塔): the top rail (架木) is laid on the posts (束): each post stops right under it, and the top rail is a little
     wider than the posts; the middle rail (平桁) runs from post to post, its ends against their sides; at the corners the rails cross and run on a little, as before.
  v2 (擬宝珠高欄, as on 清水寺の舞台 and old bridges such as 三条大橋): as v1 along the sides, and a corner post (親柱) at each corner with a bronze-gold cap (擬宝珠: neck, bulb, point);
     the rails stop against the corner posts and all four sides are at one height.

  python3 fix_redrail.py --variant N --src index.html -o OUT    write the patched app to OUT (never the main app)
  python3 fix_redrail.py --variant N --check --src index.html   only verify that the anchor is found exactly once; writes nothing
"""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

OLD = """its top clear of it; a railing (高欄) round it: rails along x a little higher than along z, so no faces meet */
              const e=w/2+.03;let top=rfM(w/2,RP)+.008;for(let k=0;k<=6;k++)top=Math.max(top,rfC(w/2-.01+(e-w/2+.01)*k/6,RP)+.005);
              const sb=rbP+rfM(e,RP)-.003;yb=rbP+top;bx(2*e,yb-sb,2*e,PG.floor,px,sb,pz);
              const ri=e-.008;[-1,1].forEach(s=>{bx(2*e-.004,.005,.005,PG.rail,px,yb+.021,pz+s*ri);bx(2*e-.004,.004,.004,PG.rail,px,yb+.008,pz+s*ri);
                bx(.005,.005,2*ri,PG.rail,px+s*ri,yb+.016,pz);bx(.004,.004,2*ri,PG.rail,px+s*ri,yb+.002,pz);
                [-e/2,0,e/2].forEach(u=>{bx(.01,.033,.01,PG.rail,px+u,yb-.003,pz+s*ri);bx(.01,.033,.01,PG.rail,px+s*ri,yb-.003,pz+u)})})}"""

HEAD = """              const e=w/2+.03;let top=rfM(w/2,RP)+.008;for(let k=0;k<=6;k++)top=Math.max(top,rfC(w/2-.01+(e-w/2+.01)*k/6,RP)+.005);
              const sb=rbP+rfM(e,RP)-.003;yb=rbP+top;bx(2*e,yb-sb,2*e,PG.floor,px,sb,pz);
"""

# one side of the railing, shared by both variants: a member from u0 to u1 along the side (along x when q=0, along z when q=1, at s*ri);
# the top rail over the whole side, the middle rail in pieces between the posts, the posts from inside the floor up to the top rail's underside
SIDE = """              const ri=e-.008,pw=.006,P=[-e/2,0,e/2],bar=(s,q,u0,u1,h,d,y0)=>q?bx(d,h,u1-u0,PG.rail,px+s*ri,y0,pz+(u0+u1)/2):bx(u1-u0,h,d,PG.rail,px+(u0+u1)/2,y0,pz+s*ri),
                side=(s,q,a,yT,yL)=>{bar(s,q,-a,a,.005,.008,yb+yT);const C=[-a,...P.flatMap(u=>[u-pw/2,u+pw/2]),a];for(let i=0;i<C.length;i+=2)bar(s,q,C[i],C[i+1],.004,.004,yb+yL);
                  P.forEach(u=>bar(s,q,u-pw/2,u+pw/2,yT+.003,pw,yb-.003))};
"""

V1 = ("""its top clear of it; a railing (高欄) round it, after the crossed-corner railings (組高欄) of old pagodas: the top rail (架木) laid on the posts (束), the middle rail (平桁) from post to post;
               rails along x a little higher than along z, so where they cross at the corners no faces meet */
""" + HEAD + SIDE +
"""              [-1,1].forEach(s=>{side(s,0,e-.002,.021,.008);side(s,1,ri,.016,.002)})}""")

V2 = ("""its top clear of it; a railing (高欄) round it, after the railings with capped corner posts (擬宝珠高欄) of temple verandas and old bridges:
               the top rail (架木) laid on the posts (束), the middle rail (平桁) from post to post, and at each corner a post (親柱) with its cap (擬宝珠: neck, bulb and point); the rails stop against the corner posts */
""" + HEAD + SIDE +
"""              const cw=.009;[-1,1].forEach(s=>{side(s,0,ri-cw/2,.021,.008);side(s,1,ri-cw/2,.021,.008);
                [-1,1].forEach(r=>{const x=px+s*ri,z=pz+r*ri;bx(cw,.043,cw,PG.rail,x,yb-.003,z);pb(new THREE.CylinderGeometry(.0032,.0032,.003,10).translate(x,yb+.0415,z),gold);
                  pb(new THREE.SphereGeometry(.0045,12,8).scale(1,.9,1).translate(x,yb+.0465,z),gold);pb(new THREE.ConeGeometry(.0017,.005,10).translate(x,yb+.0525,z),gold)})})}""")

ap = argparse.ArgumentParser()
ap.add_argument('--src', required=True)
ap.add_argument('-o')
ap.add_argument('--variant', choices=['1', '2'], required=True)
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf-8').read()
n = s.count(OLD)
if n != 1:
    sys.exit('anchor found %d times (must be exactly once)' % n)
s = s.replace(OLD, V1 if a.variant == '1' else V2)
if a.check:
    print('check ok: anchor found once (variant %s)' % a.variant)
    sys.exit()
if not a.o:
    sys.exit('need -o OUT (or --check)')
if os.path.realpath(a.o) == MAIN:
    sys.exit('refusing to write the main app')
open(a.o, 'w', encoding='utf-8').write(s)
print('wrote', a.o)
