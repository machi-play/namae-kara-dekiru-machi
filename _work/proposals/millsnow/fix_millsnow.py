#!/usr/bin/env python3
"""The windmill washes out in a snowy town. Cause: the snow shader whitens every face less steep than about 55 degrees,
and the windmill's red cap is a cone of about 50 degrees, so in winter the whole cap is mixed toward white (pale pink);
the tower itself is cream white and keeps its colour (its walls are too steep for the shader), but cream on white snow has no contrast.

Every variant gives the cap a mesh of its own that keeps no snow wash, with a soft roll of snow on its brim
(the eave), where snow sliding off a steep cap gathers. Then:
  1  only that: the tower keeps its own colours (La Mancha white).
  2  the tower painted Zaan green, as the wooden mills of the Zaanse Schans (all year), and the card says so.
  3  La Mancha trim: an indigo band (zocalo) round the foot of the tower and an indigo frame round its small window,
     and the window lit at dusk and at night.

usage: fix_millsnow.py --variant N --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys

NAME_TOWN = '/home/user/name-town'

CAP_OLD = "oct(.27,.4,1.25,y+.1,'#f1e3cb');cone(.36,.42,8,x,y+1.35,z,'#9b3d2e',{},RW);"
WIN_OLD = ("box(.12,.14,.03,x+wx*.308,y+.72,z+wz*.308,'#5f789a',{},RW);"
           "/* [millwin] the small window up the tower stays dark at night: no one is up there */")
HEAD_OLD = "/* La Mancha-type white tower mill: conical cap,"
CARD_OLD = "m:'モデル：スペイン・ラ・マンチャ地方の白い風車',l:['白い塔の風車が、"

# the cap (all variants): a mesh of its own marked to keep no snow, so its red stays in winter; in winter a soft roll of snow
# on its brim, a ring turned on the cap's own eight sides (its profile starts inside the cone, swells out over the eave and
# curls under the brim's edge back into the cone, so it neither floats nor shows a seam)
CAP = ("/* [millcap] the cap is a mesh of its own that keeps no snow wash (snow slides off a steep cap), so its red stays in winter; "
       "the snow that slides down gathers as a soft roll on the brim: a ring on the cap's eight sides, from inside the cone, out over the eave, "
       "curled under its edge back into the cone */"
       "{const cp=new THREE.Mesh(TR(new THREE.ConeGeometry(.36,.42,8),x,y+1.35+.21,z,RW),mat('#9b3d2e'));cp.castShadow=cp.receiveShadow=true;cp.userData.nosnow=1;world.add(cp);"
       "if(winter)put(TR(new THREE.LatheGeometry([[.35,.006],[.352,-.005],[.368,-.007],[.375,.003],[.362,.016],[.336,.04],[.296,.07]]"
       ".map(([r,h])=>new THREE.Vector2(r,h)),8),x,y+1.35,z,RW),'#f2f5f9')}")

TOWER = {
    1: "oct(.27,.4,1.25,y+.1,'#f1e3cb');",
    2: "oct(.27,.4,1.25,y+.1,'#3d6349');",
    # the indigo band is the lowest part of the same tapered tower (open-ended, the cream tower goes on from its top), so the shape is unchanged
    3: ("/* [millband] La Mancha's indigo band (zocalo) round the foot of the whitewashed tower: the lowest .16 of the same taper */"
        "put(TR(new THREE.CylinderGeometry(.4-.13*.16/1.25,.4,.16,8,1,true),x,y+.18,z,RW+Math.PI/8),'#34558a');"
        "oct(.27,.4-.13*.16/1.25,1.25-.16,y+.26,'#f1e3cb');"),
}

WIN3 = ("/* [millwin] the small window up the tower in an indigo frame, as on La Mancha's mills; lit at dusk and at night, when the miller is at work */"
        "box(.17,.19,.03,x+wx*.304,y+.695,z+wz*.304,'#34558a',{},RW);"
        "box(.12,.14,.03,x+wx*.308,y+.72,z+wz*.308,lit?winLit:'#5f789a',lit?emis:{},RW);")
HEAD2 = "/* a tower mill painted Zaan green (as the wooden mills of the Zaanse Schans) on a La Mancha-type tower: conical cap,"
CARD2 = "m:'モデル：オランダ・ザーンセ・スカンスの緑の風車',l:['緑の塔の風車が、"


def edits(v):
    e = [(CAP_OLD, TOWER[v] + CAP)]
    if v == 2:
        e += [(HEAD_OLD, HEAD2), (CARD_OLD, CARD2)]
    if v == 3:
        e.append((WIN_OLD, WIN3))
    return e


def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


def inside_name_town(p):
    r = os.path.realpath(p)
    return r == NAME_TOWN or r.startswith(NAME_TOWN + os.sep)


ap = argparse.ArgumentParser()
ap.add_argument('--variant', type=int, choices=(1, 2, 3))
ap.add_argument('--src', required=True)
ap.add_argument('-o')
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2, 3):
        apply(src, v)
    print('check ok: every anchor of variants 1-3 matches once')
    sys.exit()
if a.variant is None:
    sys.exit('give --variant 1|2|3')
if not a.o:
    sys.exit('refusing: give -o OUT')
if inside_name_town(a.o):
    sys.exit('refusing: never write inside ' + NAME_TOWN)
open(a.o, 'w', encoding='utf8').write(apply(src, a.variant))
print('wrote', a.o, 'variant', a.variant)
