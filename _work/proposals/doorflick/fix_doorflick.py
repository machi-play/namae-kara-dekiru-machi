#!/usr/bin/env python3
"""[doorflick] 「ちらつき」 at the top of the glazing bar of a front door (user511: a red house door, the top of the upright bar where it meets the top of the glass).

Cause: a door's glazed light was one glass box with its glazing bars (an upright and a cross bar) laid over it.
  - house front doors (houses, flats): since [aptdoor] the bars run 3 mm past the glass at each end, so the top of the upright stands
    as a 3 mm stub over the glass, its lit top face 3 mm over the glass's top face, and the cross bar's ends 3 mm past the glass's sides;
    those sub-pixel stubs and steps come and go as the view moves (a speck of glass blue inside the bar's top in the user's picture);
  - doorW (the clock tower's front door): the bars end exactly where the glass ends, so the upright's top and bottom faces lie in the glass's
    top and bottom planes and the cross bar's ends in its side planes (distance 0, same facing, overlapping): glass blue and door colour
    take turns there as the view moves;
  - autoDoor (the landmarks' glass sliding doors): the transom bar ends in the side planes of the dark backing, in the 3 mm slot before the
    jambs: grey and near-black take turns in that slot from an angle.
Fix (the look is unchanged): the light is four panes that stop at the bars, and the bars end flush with the glass, so the bar tops and the
glass tops are one line with no step, no stub and no two faces in one plane; the cross bar is two halves either side of the upright (no
doubled faces where they cross). The sliding door's transom reaches the jambs (same colour), closing the slot.

usage: fix_doorflick.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
Every anchor must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
EDITS = [
    # house front door: four panes between the bars, bars flush with the glass
    ("B(.11,.075,.012,u,.02,y0+.165,lit?winLit:glass,lit?emis:{roughness:.2});B(.116,.008,.016,u,.024,y0+.2,dc);B(.008,.081,.016,u,.024,y0+.162,dc);",
     "/* [doorflick] the light is four panes between its bars and the bars end flush with the glass: no step, no stub, no two faces in one plane */"
     "[-1,1].forEach(e=>{B(.051,.035,.012,u+e*.0295,.02,y0+.165,lit?winLit:glass,lit?emis:{roughness:.2});B(.051,.032,.012,u+e*.0295,.02,y0+.208,lit?winLit:glass,lit?emis:{roughness:.2});"
     "B(.051,.008,.016,u+e*.0295,.024,y0+.2,dc)});B(.008,.075,.016,u,.024,y0+.165,dc);"),
    # doorW: the same
    ("Bx(w*.72,h*.3,.012,0,.02,y+h*.5,gl,ge);Bx(.007,h*.3,.016,0,.024,y+h*.5,dc);Bx(w*.72,.007,.016,0,.024,y+h*.65,dc);",
     "/* [doorflick] four panes between the bars, the bars flush with the glass */"
     "[-1,1].forEach(e=>{const pw=w*.36-.0035,pu=e*(w*.36+.0035)/2;Bx(pw,h*.15,.012,pu,.02,y+h*.5,gl,ge);Bx(pw,h*.15-.007,.012,pu,.02,y+h*.65+.007,gl,ge);Bx(pw,.007,.016,pu,.024,y+h*.65,dc)});"
     "Bx(.007,h*.3,.016,0,.024,y+h*.5,dc);"),
    # autoDoor: the transom reaches the jambs
    ("if(tr)B(w,.01,.016,fr,px,py+h*tr,pz+.012,{},false);",
     "if(tr)B(w+.006,.01,.016,fr,px,py+h*tr,pz+.012,{},false)/* [doorflick] it reaches the jambs: its ends never lie in the backing's sides */;"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf8').read()
    bad = [(s.count(o), o[:70]) for o, _ in EDITS if s.count(o) != 1]
    if bad:
        sys.exit('anchors not found exactly once: ' + '; '.join(f'x{n} {t}' for n, t in bad))
    if a.check:
        print(f'check ok: {len(EDITS)} anchors, each found once')
        return
    if not a.out:
        sys.exit('give -o OUT (or --check)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath('/home/user/name-town') or out.startswith(os.path.realpath('/home/user/name-town') + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in EDITS:
        s = s.replace(o, n)
    open(out, 'w', encoding='utf8').write(s)
    print('wrote', out)


if __name__ == '__main__':
    main()
