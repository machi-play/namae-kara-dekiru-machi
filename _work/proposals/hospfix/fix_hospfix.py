#!/usr/bin/env python3
"""[hospfix] two small things at the hospital (user, 12/31).
 slope: a thin dark line ran across each way in at the plot's edge, where the asphalt sheet meets the wedge that eases down to the carriageway.
        The wedge's corners were shared between its top, back and sides, so its smoothed normals tipped the top's light along that edge.
        Now each face has its own corners (flat normals): the top is lit as the asphalt beside it (it falls 3 mm in 1.3 m).
 lamp:  the car park lamps' white lens (4 cm wide, centred 4 cm out) stuck 5 mm out past the end of the head it hangs under (head: -.5 .. 5.5 cm).
        Now it is centred under the head's outer part (1 .. 5 cm), 5 mm inside its end; the night glow and pool of light move with it.
usage: fix_hospfix.py (--check | -o OUT) --src IN [--part slope,lamp]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--part', default='slope,lamp')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
def rep(old, new):
    global t
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
for p in a.part.split(','):
    if p == 'slope':
        rep("ge.setIndex([0,3,2,0,2,1,4,0,1,4,1,5,4,5,2,4,2,3,4,3,0,5,1,2]);ge.computeVertexNormals();add(ge,asph,0,.02,0,",
            "ge.setIndex([0,3,2,0,2,1,4,0,1,4,1,5,4,5,2,4,2,3,4,3,0,5,1,2]);const gf=ge.toNonIndexed()/* [hospfix] each face its own corners: the top is lit flat, as the asphalt it runs on from (no dark line at the plot's edge) */;gf.computeVertexNormals();add(gf,asph,0,.02,0,")
    elif p == 'lamp':
        rep("B(.04,.01,.02,lit?winLit:'#eef1f5',px+.04,.362,pz,lit?lampE:{},false);if(lit){gl2(px+.04,.35,pz,.35);pl2(px+.04,pz,1)}}",
            "B(.04,.01,.02,lit?winLit:'#eef1f5',px+.03,.362,pz,lit?lampE:{},false)/* [hospfix] the lens under the head, 5 mm inside its end (it stuck out past it) */;if(lit){gl2(px+.03,.35,pz,.35);pl2(px+.03,pz,1)}}")
    else:
        sys.exit('unknown part ' + p)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
