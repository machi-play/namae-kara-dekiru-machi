#!/usr/bin/env python3
"""[heartflick] the heart garden's round flowering bushes no longer flicker where two rows meet.
Cause: in summer the hedge rows bent along the heart's band were not fitted to their run (only winter rows were, with hwFit): hedgeM rounds a row's
length and its end bushes reach 2.6 cm past it, and the bend clamps everything past the run's ends flat onto the end plane, so the end bushes' caps
and the flowers on them (about 4-6 per row end) were squashed into one plane with the leaves there and with the next row's end (z-fighting).
Fix: every row bent along the band is fitted to its run (summer too, as winter already was), and the round rows of the band keep their flowers off
the row's two end caps, where the row butts onto the next row (a flower there came within 1 mm of the next row's hedge); the flowers go to the
rest of the bush instead (same number per row, same colours). Other users of the shared hedge helper are unchanged (they pass fl true/false).
usage: fix_heartflick.py --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'
R = [
    # the fit: summer rows too
    ("/* a winter hedge row bent along a run (the heart's band) is first fitted to the run's length: hedgeM rounds a row's length (at least 6 cm), and the bend would squash what reaches past the run's ends flat onto the end */",
     "/* a hedge row bent along a run (the heart's band), summer or winter, is first fitted to the run's length: hedgeM rounds a row's length (at least 6 cm) and its end bushes reach past it, and the bend would squash what reaches past the run's ends flat onto the end\n     ([heartflick] in summer the end bushes' caps and their flowers then lay flat in one plane with the next row's end, and flickered) */"),
    ("bend(winter?hwFit(hm.geometry,sl):hm.geometry.clone(),sub,.158)",
     "bend(hwFit(hm.geometry,sl),sub,.158)"),
    # the band's round rows: flowers kept off the rows' end caps
    ("hedgeM(sl,up?.11:.1,.11,up,up?'round':'box')",
     "hedgeM(sl,up?.11:.1,.11,up&&'mid',up?'round':'box')"),
    ("const p=new THREE.Vector3(cx+ax*u.x,cy+ay*u.y,az*u.z);if(p.y<h*.25||inE(p,k)||",
     "const p=new THREE.Vector3(cx+ax*u.x,cy+ay*u.y,az*u.z);if(p.y<h*.25||fl==='mid'&&Math.abs(p.x)>len/2/* [heartflick] fl 'mid': a row that butts onto the next at both ends (the heart's band): none on the end bushes' caps past the row's ends */||inE(p,k)||"),
]


def apply(t):
    for o, n in R:
        if t.count(o) != 1:
            sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    return t


p = argparse.ArgumentParser()
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    apply(t)
    print('check ok')
    sys.exit()
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t))
print('wrote', o)
