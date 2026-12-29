#!/usr/bin/env python3
"""towerbase: the observation tower's grey base stood barely taller than a person, the door filling most of it (user: 「展望タワーの土台自体が高さが低い気がしてきた
高さを増して」). Real tower podiums (東京タワーのフットタウン, 通天閣の足もと, 京都タワーの下のビル) are halls of one tall storey or several floors.
The base wall goes from .2 to HB; the cap, the corner footings, the legs, the braces, the central shaft, the deck and everything above it go up with it
(the legs keep their length, so the tower keeps its shape). A slim canopy (ひさし) runs over the door, and the name board moves up with wall between.
--variant 1: one tall storey (HB .33, x1.65), the name board high on the wall.
--variant 2: three storeys (HB .46, x2.3): the name board on the ground floor's fascia, two floor bands and two rows of ribbon windows on all four sides, lit at night.
Works on main alone and on top of fix_towerdoor2.py (either order: it does not touch the door).
Usage: fix_towerbase.py --variant 1|2 --src IN -o OUT  |  fix_towerbase.py --variant 1|2 --check --src IN"""
import argparse, os, sys

A1 = ("/* the base: grey concrete with corner footings under the legs, a glass door, the red name board */\n"
      "        const BS=.31,by=.064;B(BS*2,.2,BS*2,'#c9c6c0',0,by,0);B(BS*2+.02,.02,BS*2+.02,'#b9b5ae',0,by+.2,0);\n"
      "        [[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>B(.15,.27,.15,'#bdb9b2',a*.36,by,b*.36));")
A2 = "B(.34,.07,.02,'#ffffff',0,by+.135,BS+.01,{},false);sign('展望タワー','#d6413a','#ffffff',.32,.06,0,by+.17,BS+.022);"
A3 = "y0=by+.27,DY=1.6,"
HB = {1: '.33', 2: '.46'}
SY = {1: '.235', 2: '.195'}  # the name board's middle above the paving
N1 = ("/* [towerbase] the base: a hall of grey concrete (after the podiums of 東京タワー, 通天閣 and 京都タワー), HB high, corner footings under the legs standing .07 above its cap,"
      " a glass door under a slim canopy, the red name board higher up with wall between; everything above the base stands HB-.2 higher than before */\n"
      "        const BS=.31,by=.064,HB=@HB@;B(BS*2,HB,BS*2,'#c9c6c0',0,by,0);B(BS*2+.02,.02,BS*2+.02,'#b9b5ae',0,by+HB,0);\n"
      "        [[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([a,b])=>B(.15,HB+.07,.15,'#bdb9b2',a*.36,by,b*.36));\n"
      "        B(.3,.012,.066,'#b9b5ae',0,by+.138,BS+.027)/* the canopy: its back 6 mm into the wall, its underside 8 mm over the door's top */;")
WIN = ("\n        /* [towerbase] floors 2 and 3: a floor band round the building under each, and a ribbon window on each face (dark frame, glass, mullions), clear of the corner footings (|u|<.26);"
       " the panes 1 mm proud of the frame with 2 mm gaps between them, a mullion 3 mm proud of the glass over each gap, 1 mm short of the glass's top and bottom */\n"
       "        {const fc='#6d737a',gc=lit?winLit:'#8fb6c6',go=lit?emis:{roughness:.25,metalness:.1},F=[[0,1],[0,-1],[1,0],[-1,0]],"
       "P=(sx,sz,u,w,y,h,d,z,c,o)=>sx?B(d,h,w,c,sx*(BS+z),by+y,u,o,false):B(w,h,d,c,u,by+y,sz*(BS+z),o,false);"
       "[.245,.35].forEach(y=>B(BS*2+.012,.01,BS*2+.012,'#b9b5ae',0,by+y,0));"
       "[.275,.38].forEach(y=>F.forEach(([sx,sz])=>{P(sx,sz,0,.52,y-.008,.071,.006,.001,fc);"
       "for(let q=-2;q<=2;q++)P(sx,sz,q*.1,.098,y,.055,.008,.003,gc,go)/* five panes, each its own mesh, so at night the app leaves some lit and some dark */;"
       "for(let q=-1.5;q<2;q++)P(sx,sz,q*.1,.008,y+.001,.053,.012,.004,fc)}))}")
N3 = "y0=by+HB+.07,DY=1.4+HB,"


def patch(s, v):
    new2 = (f"B(.34,.07,.02,'#ffffff',0,by+{SY[v]}-.035,BS+.01,{{}},false);sign('展望タワー','#d6413a','#ffffff',.32,.06,0,by+{SY[v]},BS+.022);"
            + (WIN if v == 2 else ""))
    return s.replace(A1, N1.replace('@HB@', HB[v])).replace(A2, new2).replace(A3, N3)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2], required=True)
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf8').read()
    if '[towerbase]' in s:
        sys.exit('already patched')
    for k, x in (('base', A1), ('sign', A2), ('legs', A3)):
        n = s.count(x)
        if n != 1:
            sys.exit(f'anchor {k} x{n}')
    if a.check:
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('need -o')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town' + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(patch(s, a.variant))
    print('wrote', a.o)
