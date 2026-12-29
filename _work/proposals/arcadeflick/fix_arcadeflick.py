#!/usr/bin/env python3
"""arcadeflick: the flicker on the red gate banner of the shopping arcade (商店街), seen from below (item 80, 「商店街の下の所もちらつく」),
and (part 2) the house windows' mullions and transom bars, which the glass broke through where depth precision is low.

The banner (a .66 x .14 x .03 box, y .43-.57) had its two dark trims wrapped round its bottom and top edges as boxes .034 deep
(y .428-.442 and .558-.572), so the banner's bottom, top, front and back faces lay inside the trims, each exactly 2 mm behind a trim face
facing the same way. 2 mm is exactly the coplanar checker's limit (distance < 2 mm), so it was never flagged, but on a 16/24-bit depth
buffer at a grazing view from below the two planes fight (fine diagonal dark/light red streaks).
Fix (trim, no offsets): the banner now spans only the red part that shows between the trims (y .442-.558), the trims stay exactly where they were.
The look is unchanged; no face of one box lies inside or near a parallel face of another any more (they only touch along the trims' inner faces,
back to back), and the trims no longer pierce the banner.
Part 2: in every house's windows (wnHouse) the glass lay 3 mm (aluminium mullion) or 4 mm (white transom bar) behind the bar's face, and the app's
per-batch depth ranking draws the smaller glass faces a little nearer; with a 16-bit depth buffer, far off, the glass broke through the bar
(a gap and a diagonal notch in the mullion). The glass is now cut round the bar and the bar goes back to the wall between the pieces: same look, no overlap.

  --variant N  0 as now (nothing changed); 1 fixed (the default)
  --check      only verify that every anchor occurs exactly once (nothing written)
  -o DST       write here (default: in place)

usage: python3 fix_arcadeflick.py [--variant N] [--check] [-o DST] --src SRC   (or SRC as the last argument)
Every replacement must match exactly once or nothing is written. Independent of arcadewin (either order).
"""
import sys

BANNER_OLD = "B(.66,.14,.03,'#e0475a',0,.43,gz);[0,Math.PI].forEach(r=>sign(nm0,'#e0475a','#ffffff',.6,.11,0,.5,gz+Math.cos(r)*.023,r));B(.68,.014,.034,'#b8324a',0,.428,gz);B(.68,.014,.034,'#b8324a',0,.558,gz)/* the trims wrap the banner's bottom and top edges (.428 below, .572 above), never sharing its planes */"
BANNER_NEW = "B(.66,.116,.03,'#e0475a',0,.442,gz);[0,Math.PI].forEach(r=>sign(nm0,'#e0475a','#ffffff',.6,.11,0,.5,gz+Math.cos(r)*.023,r));B(.68,.014,.034,'#b8324a',0,.428,gz);B(.68,.014,.034,'#b8324a',0,.558,gz)/* the banner fills only the gap between its two trims (.442-.558) and the trims sit on its bottom and top, so no face of one lies inside the other a hair behind a face of the same way (that flickered seen from below) */"

def edits(param=False):
    """param: for the test page, every change switched on window.__AFL (0 = as before) instead of written in"""
    A = 'window.__AFL' if param else None
    sel = (lambda new, old: '(%s?%s:%s)' % (A, new, old)) if param else (lambda new, old: new)
    E = []
    # 1. the arcade gate's red banner
    E.append((BANNER_OLD, ('if(%s){%s}else{%s}' % (A, BANNER_NEW, BANNER_OLD)) if param else BANNER_NEW))
    # 2. the house windows (wnHouse): the glass is cut round the mullion (aluminium windows, balcony doors) or the transom bar (white windows)
    #    and the bar goes back to the wall between the pieces, so no glass lies 3-4 mm behind a bar's face; the app's per-batch depth ranking
    #    pulls the glass a little nearer, and where depth precision is low (16-bit) the glass then broke through the bar
    E.append(("const pane=(on,W,H,at,n,u,y)=>{const P=[];wnq(P,[-W/2,0,gz],[W/2,0,gz],[W/2,H,gz],[-W/2,H,gz]);wput(P,on&&lit?winLit:glass,on&&lit?emis:{roughness:.25},at,n,u,y)};",
              "/* the glass, cut round the bar in front of it (cx: a mullion's half-width; cy: a transom's [from,to]) */\n"
              "      const pane=(on,W,H,at,n,u,y,cx,cy)=>{const P=[],xs=cx?[[-W/2,-cx],[cx,W/2]]:[[-W/2,W/2]],ys=cy?[[0,cy[0]],[cy[1],H]]:[[0,H]];"
              "xs.forEach(([a,b])=>ys.forEach(([c,e])=>wnq(P,[a,c,gz],[b,c,gz],[b,e,gz],[a,e,gz])));wput(P,on&&lit?winLit:glass,on&&lit?emis:{roughness:.25},at,n,u,y)};"))
    E.append(("if(al)wcub(F,-.0035,.0035,0,H,gz,gz+.003,'lr');else wcub(F,-W/2,W/2,H*.5-.005,H*.5+.005,gz,gz+.004,'tb');\n          wput(F,fc,{},at,n,u,zz);pane(on,W,H,at,n,u,zz)}",
              "if(al)wcub(F,-.0035,.0035,0,H,%s,gz+.003,'lr');else wcub(F,-W/2,W/2,H*.5-.005,H*.5+.005,%s,gz+.004,'tb');\n          wput(F,fc,{},at,n,u,zz);pane(on,W,H,at,n,u,zz,%s,%s)}"
              % (sel('0', 'gz'), sel('0', 'gz'), sel('al&&.0035', '0'), sel('!al&&[H*.5-.005,H*.5+.005]', '0'))))
    E.append(("wcub(F,-.0035,.0035,0,H,gz,gz+.003,'lr');\n          wput(F,fc,{},at,n,u,fb+b);pane(on,W,H,at,n,u,fb+b)}",
              "wcub(F,-.0035,.0035,0,H,%s,gz+.003,'lr');\n          wput(F,fc,{},at,n,u,fb+b);pane(on,W,H,at,n,u,fb+b,%s)}" % (sel('0', 'gz'), sel('.0035', '0'))))
    return E

E = edits()


def main(argv):
    v = 1; check = False; src = dst = None; i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--variant': v = int(argv[i + 1]); i += 2
        elif a == '--check': check = True; i += 1
        elif a == '-o': dst = argv[i + 1]; i += 2
        elif a == '--src': src = argv[i + 1]; i += 2
        elif a.startswith('-'): sys.exit('unknown option ' + a + '\n' + __doc__)
        else: src = a; i += 1
    if src is None: sys.exit(__doc__)
    if v not in (0, 1): sys.exit('--variant 0..1')
    t = open(src, encoding='utf-8').read()
    bad = [(a[:80], t.count(a)) for a, b in E if t.count(a) != 1]
    if bad:
        sys.exit('anchors not found exactly once (nothing written): %r' % bad)
    if check:
        print('check ok: %d anchor(s), each exactly once in %s' % (len(E), src)); return
    dst = dst or src
    if v == 1:
        for a, b in E: t = t.replace(a, b, 1)
    open(dst, 'w', encoding='utf-8').write(t)
    print('written %s (variant %d)' % (dst, v))


if __name__ == '__main__':
    main(sys.argv[1:])
