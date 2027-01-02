#!/usr/bin/env python3
"""[landing2] 玄関の前の踊り場は家の角まで、その先は土手のまま (next_week 32: the old test page's 案6, rebuilt on the current body).
Replaces landing/fix_landing.py --variant 1 --fill A --tail earth and landing/fix_wallcap.py, whose anchors are gone; what the body has since
taken over (the notch's floor at the pavement's height, the flight as deep as its landing, the coping over a stone return, no turf lip on a
bank) is not repeated here.

Body: the landing under a house door runs on along the wall to the end of the stair notch, well past the door and past the house's side,
and its railing turns back there.
After (a 玄関 porch):
  - the landing ends at the house's corner, 1 cm past its plinth; the railing turns back to the wall there, its posts on the landing's top
    (4 mm up, clear of the plinth top's plane). Not where the flight climbs back from beyond the door (a tunnel mouth): unchanged.
  - beyond the porch the stair notch is filled out again to the strip's end, and the notch wall's coping stops 3 mm inside the plinth's corner (the lawn
    meets the landing's back behind its end; the landing's back stands 1 mm inside the lawn's edge):
      beside a lower plot: the plot's own ground carried on (土手のまま): an earth body on the notch's floor and the plot's top slab (its colour,
        snow and season) level with the garden, from 3 mm inside the landing's end to the plot's edge, its end in the plane of the plot's
        side bank, its face toward the street 3 mm behind the landing's; the notch's back wall ends 5 mm inside the plot's edge there, so
        its end stays inside the earth;
      beside a plot whose own notch carries on (a flight along the same street, the same floor): nothing (either fill). The notch stays open
        from the landing's end to the plot's edge (its paved floor, as at the flight's foot), and the notch's wall and coping run straight
        on to the next plot's, one plane, one coping line. (A stone block stood there, its face 12 cm in front of the next plot's wall.);
      elsewhere (a stone return, or level ground beyond): a stone block in the retaining wall's line, standing down in the paving as the
        walls do, one coping over its whole top; at a stone return level with the plot the coping runs on over the notch wall's line to
        the return's own coping.
Also (both alternatives carry the same three edits; the body's, at either end of any house's notch):
  - a deep house's plinth (its face up to 2 cm beyond the notch wall's coping, 2.5 cm beyond the wall) hung over the notch beside the flight's
    foot: it now stands on a pier under the house only (the coping's face 4 mm beyond the plinth and at least 5 mm beyond the coping's own, the
    wall's face 5 mm behind that; from 3 cm past one corner of the plinth to 3 cm past the other, under a porch's landing to inside the landing).
    The wall and its coping keep the one face every wall has from end to end (copeOut gives .545 again), so two plots' notch walls and copings
    meet in one plane. (Before: the whole wall and coping of that plot stepped out, a 1.35 cm jog at the plot's edge, a 2.5 mm sliver of it
    showing beside a fill block's end, and the block's coping's end in the plane of that wall's end: flicker.);
  - a fill block beside a notch of the next plot's at another floor, level tops: its coping stops at the copings' joint (it ran 6 mm on, into
    the next plot's coping);
  - the coping's corner at a notch's end beside a plot at this height: the piece beside the next block's coping ended 2.1 cm beyond the
    set-back wall's coping's end (a jog on the next lawn); both now end in one plane, 6 mm into the next block.
--fill lawn (default stone: the above): no wide stone top beyond the porch. "Elsewhere" becomes the plot's own ground as well: the earth body and
  the plot's top slab level with the garden, from 3 mm inside the landing's end to the plot's edge (its end closed, in the plane of the plot's
  side), out to 2.5 mm inside an ordinary retaining wall on the street's line (4 mm back along the landing's face, .5 mm into it) under its
  ordinary coping (6 mm back), which butt the next plot's wall and coping where it has one (else run on 3 and 6 mm, as any wall's end); the
  stone return across the strip's end and the coping's corner over it are left out there, and the notch's back wall ends 5 mm inside the
  plot's edge, under the turf. Stone stays where the next plot has a stair notch of its own on this side at another floor (the block in the wall's line): raw earth
  would stand open over the neighbour's steps there. (Where that notch carries on at this floor nothing is built, as above.)
An alternative to sidestep2/fix_sidestep2.py for the same end of the landing: whichever goes second stops at an anchor.
usage: fix_landing2.py --src IN [--fill stone|lawn] (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    # the landing's far end under a door: the house's corner; dr, pf
    ("uF=far?dsg*(dm-DW-.04):.467*sg;return {sg,uTop,Lr,uF,far,skip:",
     "/* [landing2] under a door (dr) the landing ends at the house's corner, 1 cm past its plinth (dm/.48: the house's half-width; its plinth runs .025 beyond), a 玄関 porch;"
     " pf: beyond it the notch is filled out again (not where the flight climbs back past the door) */"
     "uF=dS?dsg*(far?dm-DW-.04:dm/.48+.035):.467*sg;return {sg,uTop,Lr,uF,far,dr:!!dS,pf:!!dS&&!far,skip:"),
    ("{sg,uTop,Lr,uF,far,skip}=flight(c,a,b,SR)", "{sg,uTop,Lr,uF,dr,pf,skip}=flight(c,a,b,SR)"),
    ("ue=!far&&endFace(", "ue=!dr/* [landing2] under a door it ends at uF, the railed end at the house's corner */&&endFace("),
    # the rail's posts stand on the landing's top
    ("pts.slice(1).concat([P((uA+uB)/2,wR)]).forEach(q=>cyl(.006,.006,.14,5,q.x,ty+LU,q.z,'#6b6f78'))",
     "pts.slice(1).concat([P((uA+uB)/2,wR)]).forEach(q=>cyl(.006,.006,.14,5,q.x,ty+LU+.004/* [landing2] on the landing's top, a hair above the house's plinth */,q.z,'#6b6f78'))"),
    # the notch's back wall: its end inside the earth fill; its coping stops at the landing's end
    (",wl=1+e0+e1,ws=(e1-e0)/2,",
     ",eZ=stairAt(c,a,b),eS=eZ&&flight(c,a,b,eZ),/* [landing2] eT: the end (its sign) where the notch beyond a house porch is filled with the plot's own ground, beside a lower plot:"
     " the wall ends 5 mm inside the plot's edge there, inside the earth */eT=eS&&eS.pf&&lo(eS.sg)&&!on(eS.sg,NB)&&!endFace(C[c.i+(a?0:eS.sg)]?.[c.j+(a?eS.sg:0)],a,b,tn+pvAt(n,a,b))?eS.sg:0,"
     "g0=eT<0?-.005:e0,g1=eT>0?-.005:e1,wl=1+g0+g1,ws=(g1-g0)/2,"
     "/* [landing2] a deep house's plinth (its face within 4 mm of the coping's, or beyond it: up to 2 cm) hung over the notch beside the flight's foot. It stands on a pier: the wall's face and the coping stepped out"
     " (pc: the pier's coping's face, 4 mm beyond the plinth and at least 5 mm beyond the coping's; its wall 5 mm behind) from 3 cm past one corner of the plinth to 3 cm past the other (pr, along the wall;"
     " under a porch's landing to 3 mm short of where the coping stops, inside the landing). The wall itself keeps its face from end to end, in one plane with the next plot's */"
     "/* oN: beyond this house's porch the next plot's notch carries on at this floor: the notch stays open there */oN=!!eS&&eS.pf&&on(eS.sg,NB)&&!endFace(C[c.i+(a?0:eS.sg)]?.[c.j+(a?eS.sg:0)],a,b,tn+pvAt(n,a,b)),"
     "pq=copeOut(c,a,b,NB,1),pc=Math.max(pq,.55),pr=pq>.545?(()=>{const o=c.o,hw=Math.abs(b?o.a:o.b)+.055,dr=doorOf(c),us=lsAt(c,dr[0],dr[1])?-(dr[0]*(b?1:0)+dr[1]*(a?1:0))*.11:0,r=[Math.max(-.49,us-hw),Math.min(.49,us+hw)];"
     "if(eS&&eS.pf){if(eS.sg>0)r[1]=Math.min(r[1],eS.uF-.016);else r[0]=Math.max(r[0],eS.uF+.016)}return r[1]-r[0]>.03?r:null})():null,"),
    ("(cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:[[-.5-f0,.5+f1]])",
     "(cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:eS&&eS.pf&&!oN?/* [landing2] beyond a house porch the notch is filled out again (not beside a notch that carries on: the coping runs on to the next plot's): the coping stops 3 mm inside the plinth's corner (1.3 cm short of the landing's end), so no grey strip lies on the lawn behind the landing's end */"
     "(eS.sg>0?[[-.5-f0,eS.uF-.013]]:[[eS.uF+.013,.5+f1]]):[[-.5-f0,.5+f1]])"),
    # the fill beyond the porch
    ("if(SR.zp)SR.ul=[Math.min(uTop,ue),Math.max(uTop,ue)]",
     "/* [landing2] beyond the porch the notch is filled out again (pf), from the landing's end to the strip's end. ef: a stone return there (the next plot at full height); on: the next plot's notch"
     " carries on. Bx: a box by its ends along the wall (u), across it (v) and in height; cp: a coping over a stone fill's whole top */"
     "if(pf){const m=C[c.i+tx*sg]?.[c.j+tz*sg],ef=endFace(m,a,b,tn),on=!ef&&wallAt(m,a,b)&&nbOf(m,a,b)===NB,fe=sg*(ef?.47:.503),ce=sg*(ef?(wallAt(m,a,b)?.465:.4675):.506),w0=.5-NB,wf=.493,kc=b?.005:0,"
     "Bx=(u0,u1,v0,v1,y0,y1,col,o)=>box(tx?Math.abs(u1-u0):v1-v0,y1-y0,tz?Math.abs(u1-u0):v1-v0,x0+a*(v0+v1)/2+tx*(u0+u1)/2,y0,z0+b*(v0+v1)/2+tz*(u0+u1)/2,col,o),cp=(u0,u1,v0,v1)=>Bx(u0,u1,v0,v1,ty-.03-kc,ty+.01+kc,'#9d958a');"
     "/* beside a notch that carries on nothing is built: the notch stays open, its wall and coping run straight on from the landing's end to the next plot's, in one plane */"
     "if(!on){if(!ef&&!!m&&topY(m)<ty-.05){/* beside a lower plot: the plot's own ground carried on (土手のまま), its end in the plane of the plot's side bank */"
     "const yb=Math.max(tn,ty-.08);if(yb>tn)Bx(uF-.003*sg,sg*.5,w0,wf-.003,tn,yb,c.e>=3&&T.ter==='山あい'?mtnSide(c):'#8d603f');Bx(uF-.003*sg,sg*.5,w0,wf-.003,yb,ty,capTone(c,capC(c)),GO(c))}"
     "else{/* a stone block in the retaining wall's line, standing down in the paving as the walls do */Bx(uF,fe,w0,.54,tn-.035,ty,'#bdb5a8');cp(uF-.002*sg,ce,w0-.032,.545);if(ef&&topY(m)>=ty-.001)cp(ce,wallAt(m,a,b)&&nbOf(m,a,b)===NB?sg*.5-.0025/* a notch of the next plot's at another floor: its coping butts this one there */:sg*.506,w0-.032,copeOut(c,a,b,NB)-NB/* out to the notch wall's coping's face, where the return's own coping begins */)}}}"
     "if(SR.zp)SR.ul=[Math.min(uTop,ue),Math.max(uTop,ue)]"),
    # the notch's wall and coping carry the whole of the house's plinth
    ("copeOut=(c,a,b,NB)=>{let co=.545;", "copeOut=(c,a,b,NB,P)=>{let co=.545;"),
    ("if(Math.abs(co-ph)<.004)co=ph+.004}return co}",
     "if(ph>co-.004)/* [landing2] a plinth that comes within 4 mm of the coping's face or stands beyond it (a deep house): P asks how far out a coping must stand to carry it (4 mm beyond the plinth)."
     " The wall and its coping themselves keep the one face every wall has, so two plots' walls and copings meet in one plane; the plinth gets a pier of its own under the house (below) */co=ph+.004}return P?co:.545}"),
    # the pier under a deep house's plinth: the wall's face and the coping stepped out along the house only
    (".forEach(([u0,u1])=>box(a?co-ci:u1-u0,.04+2*ce,a?u1-u0:co-ci,x0+a*((ci+co)/2-NB)+(a?0:(u0+u1)/2),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))}",
     ".forEach(([u0,u1])=>{box(a?co-ci:u1-u0,.04+2*ce,a?u1-u0:co-ci,x0+a*((ci+co)/2-NB)+(a?0:(u0+u1)/2),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope);"
     "/* [landing2] the pier's coping: butted on the coping's face, 5 mm past the pier's ends, only where the coping itself lies */if(pr){const p0=Math.max(u0,pr[0]-.005),p1=Math.min(u1,pr[1]+.005);"
     "if(p1-p0>.02)box(a?pc-co:p1-p0,.04+2*ce,a?p1-p0:pc-co,x0+a*((co+pc)/2-NB)+(a?0:(p0+p1)/2),ty-.03-ce,z0+b*((co+pc)/2-NB)+(a?(p0+p1)/2:0),cope)}});"
     "if(pr)box(a?pc-.005-wo:pr[1]-pr[0],ty-tn+.025,a?pr[1]-pr[0]:pc-.005-wo,x0+a*((wo+pc-.005)/2-NB)+(a?0:(pr[0]+pr[1])/2),tn-.035,z0+b*((wo+pc-.005)/2-NB)+(a?(pr[0]+pr[1])/2:0),stone)}"),
    # the coping's corner at a notch's end: one straight end
    ("K(k0,.468,.494,.527)}else",
     "K(k0,.468,.494,.506)/* [landing2] the piece beside the next block's coping ends in the plane of the set-back wall's coping's end (6 mm into the next block), not 2 cm further on: the corner has one straight end */}else"),
    # the landing's back edge meets the lawn
    ("const lw=.495-(.5-NB)-.004,lc=(.495+.5-NB)/2,",
     "const lw=.495-(.5-NB)-.001,lc=(.495+.5-NB)/2-.0015,/* [landing2] the landing's back 1 mm inside the lawn's edge (it stood 2 mm off it, behind the coping), so the two meet where no coping lies behind it */"),
]


# --fill lawn: after EDITS, on their text
LAWN = [
    ("else{/* a stone block in the retaining wall's line, standing down in the paving as the walls do */",
     "else if(!(ef&&nbOf(m,a,b))){/* [landing2] (fill lawn) a stone return or level ground beyond, the next plot without a notch of its own here: the plot's own ground again, level with the garden,"
     " out to an ordinary wall on the street's line under its ordinary coping, so the lawn runs straight up to the coping's back; they butt the next plot's wall and coping (ww) or end as any wall's does */"
     "const ww=wallAt(m,a,b),yb=Math.max(tn,ty-.08);if(yb>tn)Bx(uF-.003*sg,sg*.5,w0,.4975,tn,yb,c.e>=3&&T.ter==='山あい'?mtnSide(c):'#8d603f');Bx(uF-.003*sg,sg*.5,w0,.4975,yb,ty,capTone(c,capC(c)),GO(c));"
     "Bx(uF-.004*sg,sg*(ww?.497:.503),.4925,.54,tn-.035,ty-.01,'#bdb5a8');cp(uF-.006*sg,sg*(ww?.494:.506),.468,.545)}"
     "else{/* a stone block in the retaining wall's line, standing down in the paving as the walls do */"),
    ("eT=eS&&eS.pf&&lo(eS.sg)&&!on(eS.sg,NB)&&!endFace(C[c.i+(a?0:eS.sg)]?.[c.j+(a?eS.sg:0)],a,b,tn+pvAt(n,a,b))?eS.sg:0,",
     "/* [landing2] (fill lawn) and wherever else the fill is the plot's ground: all but beside a notch of the next plot's */"
     "eT=eS&&eS.pf&&(M=>!(endFace(M,a,b,tn+pvAt(n,a,b))?nbOf(M,a,b):on(eS.sg,NB)))(C[c.i+(a?0:eS.sg)]?.[c.j+(a?eS.sg:0)])?eS.sg:0,"),
    ("if(!endFace(m,na,nb,tn))return;const hh=",
     "if(!endFace(m,na,nb,tn)||/* [landing2] (fill lawn) not beyond a house porch, where the strip is the plot's ground again out to an ordinary wall: no return across it, no coping's corner on the lawn */"
     "(Z=>Z&&(Z=flight(c,na,nb,Z)).pf&&Z.sg===sg)(stairAt(c,na,nb))&&!nbOf(m,na,nb))return;const hh="),
]


def apply(t, fill='stone'):
    for a, b in EDITS + (LAWN if fill == 'lawn' else []):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    p.add_argument('--fill', choices=['stone', 'lawn'], default='stone')
    a = p.parse_args()
    t = apply(open(a.src, encoding='utf8').read(), a.fill)
    if a.check:
        print('ok')
        sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(o, 'w', encoding='utf8').write(t)
    print('wrote', o)
