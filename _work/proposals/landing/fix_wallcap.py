#!/usr/bin/env python3
"""The stone return at the end of a stair notch, where the neighbouring plot has a retaining wall (later_list: 「ここがちらつくのは大丈夫？」, 井郎).
Before: the return was two blocks, one standing on the notch's paving 3 mm short of the strip's end (w .33-.497) and one stood down in the
paving out to the wall's face (w .497-.54); the 3 mm slit between the first and the next plot (the neighbour's wall runs 3 mm into this
cell, but only under its own coping, w .495-.54) showed the next plot's brown soil as a thin line that flickered as the view moved, and
the two blocks' tops met along a seam at the same height (a dotted line).
After: one block, the full width of the strip's end (u .47-.5), from the notch's back wall out to the neighbour wall's back (w .33-.495);
in front of it a 3 cm piece of the neighbour's wall runs on over the return's end to its face, and the wall's coping runs on to 5 mm
past it (pieces meeting the wall's and the coping's ends end to end where they stop, 3 and 6 mm into the cell); where the neighbour is
level with this plot the return is instead one block out to the wall's face (to 3 mm short of the strip's end, where the wall's end
lies; the 3 mm slit behind it is roofed by the copings) and a coping across its top joins the neighbour's coping to the notch wall's,
so the return and its coping read as one with the wall (「ここが汚い」: before, the block stopped 3 mm short of the wall's face, whose corner stood
beside it as a thin sliver, and the coping ended 6 mm in, a step over the block's top). Where the neighbour has no wall the return is
as before.
Also (「ちらつき」 again, the far end of a notch's wall beside a lower plot): the wall and its coping both stopped 2.5 mm inside the
cell's edge, so their end faces lay in one plane where they overlap (the coping's lower 2 cm against the wall's top) and flickered.
Now the wall stops 5 mm inside and the coping 2.5 mm, so the coping overhangs the wall's end as it does its face.
  --end wing|pier|flush (「この部分のつながりがきれいになる案を考えて」): the same end of a notch's wall beside a lower plot, where the
      wall and its coping stop just inside the plot's edge while the plot's turf lip (white under snow) runs on 3 cm further out and
      1.4 cm lower, so the coping's end stands as a small box beside the lip:
        wing:  a wing wall (袖壁): the wall and its coping turn the corner and run back along the plot's side for .2, over the lip, as a
               retaining wall that wraps its corner does; its coping stands 5 mm above the wall's, whose end runs into it (so no
               two tops or ends lie in one plane at the corner).
        pier:  an end post (親柱): a square stone post a little taller than the coping, with a cap, stands over the wall's end and the
               lip's, as at the end of a garden wall or a flight's foot.
        flush: the wall and its coping run on to the lip's outer line (wall 2.5 mm past it, coping 5 mm), so the wall's end lies in line
               with the bank's edge (only where the lower plot is not lower than the street, so the wall's foot stays in the ground).
      Not where fix_landing.py --fill covers that end (its block meets the lower plot there; fix_landing.py --end does the same there).
usage: fix_wallcap.py [--end wing|pier|flush] --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

EDITS = [
    ("/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: its face and coping stop 2.5 mm inside the cell's edge instead of running on over that plot */,e0=on(-1,NB)?-.0025:lo(-1)?-.0025:.003,e1=on(1,NB)?.0025:lo(1)?-.0025:.003",
     "/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: its coping stops 2.5 mm inside the cell's edge and its face 5 mm, instead of running on over that plot (the coping overhangs the wall's end as it does its face, so the two ends never lie in one plane) */,e0=on(-1,NB)?-.0025:lo(-1)?-.005:.003,e1=on(1,NB)?.0025:lo(1)?-.005:.003"),
    ("the strip's two ends, where the neighbouring ground still stands at full height (and does not carry the strip on), get the same stone facing, out to the face of the neighbour's retaining wall where it has one (3 mm thinner there, so it meets that wall's end, which runs 3 mm into this cell), so the two read as one wall; the piece from 3 mm short of the strip's edge out to that wall's face stands down in the paving as the wall does (3.5 cm), so neither its underside nor its end lies in a plane of the paving's */",
     "the strip's two ends, where the neighbouring ground still stands at full height (and does not carry the strip on), get the same stone facing, the full width of the strip's end; where the neighbour has a retaining wall the block runs out to that wall's back and the wall itself, with its coping, runs on over the rest of the end (below), so no slit opens down to the soil between the two and no two tops meet in one plane */"),
    ("const ww=wallAt(m,na,nb)?.04:0,fw=ww?.027:.03,fu=sg*(.5-fw/2-(ww?.003:0)),d=ww?.003:0;box(na?NOTD-d:fw,hh,na?fw:NOTD-d,sx-(na?na*d/2:-fu),tn,sz-(na?-fu:nb*d/2),'#bdb5a8');if(ww)box(na?ww+d:fw,hh+.035,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035,sz+(na?fu:nb*(NOTD+ww-d)/2),'#bdb5a8')",
     "const ww=wallAt(m,na,nb),tm=topY(m),ce=nb?.005:0,B=(u0,u1,w0,w1,y0,y1,col)=>box(na?w1-w0:u1-u0,y1-y0,na?u1-u0:w1-w0,x0+na*(w0+w1)/2+(na?0:sg*(u0+u1)/2),y0,z0+nb*(w0+w1)/2+(na?sg*(u0+u1)/2:0),col);"
     "/* where the neighbour has a retaining wall its coping runs on over the return to 5 mm past its face (a 3 cm piece meeting the coping's end end to end, 6 mm into this cell), so the coping turns onto the return with no step; "
     "level with this plot, the return is one block in the wall's face (3 mm short of the strip's end, where the wall's own end lies), from the notch's back wall out to the wall's face, and a coping across its top joins the neighbour's to the notch wall's, "
     "so the return and its coping read as one with the wall (the 3 mm slit left behind it is roofed by the copings); otherwise the block stops at the wall's back and a 3 cm piece of the wall runs on in front of it to its face */"
     "if(!ww)B(.47,.5,.5-NOTD,.5,tn,tn+hh,'#bdb5a8');else if(Math.abs(tm-ty)<.001){B(.47,.497,.5-NOTD,.54,tn-.035,ty-.01,'#bdb5a8');B(.465,.506,.375,.468,ty-.03-ce,ty+.01+ce,'#9d958a')}"
     "else{B(.47,.5,.5-NOTD,.495,tn,tn+hh,'#bdb5a8');B(.47,.497,.495,.54,tn-.035,tm-.01,'#bdb5a8')}if(ww)B(.465,.494,.468,.545,tm-.03-ce,tm+.01+ce,'#9d958a')"),
]


ENDS = ('wing', 'pier', 'flush')
SAY = {'wing': "turn the corner as a wing wall (袖壁), wall and coping running back along the plot's side over its lip, its coping 5 mm above the wall's, whose end runs into it",
       'pier': "stand an end post (親柱) with a cap over the wall's end and the lip's",
       'flush': "the wall and its coping run on to the lip's outer line, so the wall ends in line with the bank's edge"}
B = "B=(u0,u1,w0,w1,y0,y1,col)=>{const um=s*(u0+u1)/2,ul=u1-u0,wm=(w0+w1)/2,wl=w1-w0;box(a?wl:ul,y1-y0,a?ul:wl,x0+a*wm+(a?0:um),y0,z0+b*wm+(a?um:0),col)}"
BODY = {'wing': "B(.47,.535,.17,w1-.002,yb,ty-.01,'#bdb5a8');B(.465,.54,.167,w1+.005,ty-.035,ty+.015+kc,'#9d958a')",
        'pier': "B(.465,.54,w0-.008,w1+.01,yb,ty+.03,'#bdb5a8');B(.46,.545,w0-.013,w1+.015,ty+.025,ty+.05,'#9d958a')"}


def end_edits(e):
    if e == 'flush':
        return [("e0=on(-1,NB)?-.0025:lo(-1)?-.005:.003,e1=on(1,NB)?.0025:lo(1)?-.005:.003,f0=on(-1,NB)?.0025:lo(-1)?-.0025:.006,f1=on(1,NB)?-.0025:lo(1)?-.0025:.006",
                  "fl=s=>topY(C[c.i+(a?0:s)][c.j+(a?s:0)])>=tn-.03/* flush: run on to the lip's line where the lower plot's ground is there for the wall to stand in */,e0=on(-1,NB)?-.0025:lo(-1)?(fl(-1)?.0325:-.005):.003,e1=on(1,NB)?.0025:lo(1)?(fl(1)?.0325:-.005):.003,f0=on(-1,NB)?.0025:lo(-1)?(fl(-1)?.035:-.0025):.006,f1=on(1,NB)?-.0025:lo(1)?(fl(1)?.035:-.0025):.006")]
    return [("const NB=nbOf(c,a,b),px=x0+a*(.52-NB),pz=z0+b*(.52-NB);",
             "const NB=nbOf(c,a,b),px=x0+a*(.52-NB),pz=z0+b*(.52-NB),/* the end of a run of wall beside a lower plot m, at side s along it (w0, w1: the run's inner extent and its coping's outer face, from the cell's middle): "
             + SAY[e] + " */wEnd=(s,w0,w1,m)=>{const yb=Math.min(topY(m),tn)-.035," + ("kc=b?.005:0," if e == 'wing' else '') + B + ";" + BODY[e] + "};"),
            ("ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))};RVT=0}",
                  "ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))};[-1,1].forEach(s=>{if(!lo(s))return;const Z=stairAt(c,a,b),F=Z?.mid&&flight(c,a,b,Z);if(F?.pf&&s===F.sg)return;wEnd(s,ci-NB,co-NB,C[c.i+(a?0:s)][c.j+(a?s:0)])});RVT=0}")]


def apply(t, e=None):
    for a, b in EDITS + (end_edits(e) if e else []):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--end', choices=ENDS)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t)
        for e in ENDS:
            apply(t, e)
        print('check ok')
        sys.exit()
    if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('refusing: give -o, never under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.end))
    print('wrote', a.o)
