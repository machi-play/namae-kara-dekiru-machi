#!/usr/bin/env python3
"""A house's (or a block of flats') wall-stair landing ends near the door (later_list 287:
「ドアより右まで踊り場があるけど、そこまでいらない」).
Before: the landing under a door ran on along the wall to the end of the stair notch, about .2 past the door's
far jamb and .07-.13 past the house's side, and its railing turned back there. Flights not under a door
(a footpath's) are unchanged; so is a flight that climbs back from beyond the door (tunnel mouth): its landing
already ends .04 past the door's near jamb.
  v1: the porch runs to the house's corner: it ends 1 cm past the plinth's side (house half-width + .035), the
      railing turns back there to the wall as now; the posts stand on the landing's top (.004 up), not in the
      plinth top's plane where they now cross it.
  v2: the porch is the door plus the flight's top: it ends .036 past the door's far jamb and the railing turns
      back into the house wall right after the door (fixed to the wall, no post there); the same in the
      tunnel-mouth case, whose railing now goes into the house wall instead of stopping in front of it.
  Both: the flight under a landing is as deep as the landing (later_list 398 「ここが気になる」). Its steps were .13 deep (w .34-.47
      from c's middle), the landing reaches .493 (out to where its railing posts stand, .48), so the 2.3 cm of the landing's end
      that stood proud of the flight showed beside the top step as a thin light strip from the railing post down to the pavement.
      The steps now reach .493 too (street faces in the landing's plane; they meet end to end, no overlap) and the sloped rail's
      foot post, which stood just clear of the old step front, moves .008 back along the street so it stays clear of the first step.
      Landmark flights (no landing) are unchanged.
  Both: the notch's floor is laid at the pavement's height (「ここが一段横の歩道と比べて下がっている」): the strip's paving lay at the street's
      level, 3.5 cm (a kerb) under the pavement beside it, so from the pavement one stepped down into the notch before the first step.
      A 3.5 cm floor now lies on it, from inside the notch's back wall to the pavement's back edge, along the strip to 3 mm into a stone
      return at an end where there is one, else to the cell's edge; the flight (re-spaced over the smaller rise), its landing, rails and
      whatever fills the notch beyond stand on it, their tops unchanged.
  --fill A|B (later_list 「空いたこの部分が気になるかも」): with the landing ending near the door, the stair notch ran on empty beyond it to the
      strip's end (the paving at street level, the notch's back wall and its coping, the stone return or the next plot's soil side), a hole
      between the porch and the next wall. Beyond the porch the notch is now filled out again, from the landing's end to the strip's end:
      a stone block standing down in the paving as the walls do, its top level with the garden (it meets the plot's top at the notch's back
      line), a coping on its street edge as on every wall; the notch's own coping stops 2 mm inside the landing's end.
        A: the block's face lies in the retaining wall's line (.54, as the next wall's), so the porch and the flight stand in a niche cut into
           the wall.
        B: the block's face lies in the porch's plane (.493), so flight, porch and the wall beyond read as one face.
      At its far end it meets the stone return where the next plot stands at full height (its coping on to the next wall's, end to end;
      with no wall there the coping stops 2.5 mm short of the return), stops 2.5 mm short of where the next notch's coping starts where
      the notch carries on into the next plot (its coping on to there), else runs 3 mm on (its coping 6 mm) as a wall's end does. At the
      landing's end its coping starts 5 mm back along the landing (hidden in it but where it overhangs the block's end), so no end face of
      the coping lies in the plane of the block's (they flickered there, 「ちらつき」). Not where the flight climbs back past the door (tunnel mouth): its landing ends at the door as before.
  --end wing|pier|flush (with --fill): the fill's end beside a lower plot gets the same treatment as fix_wallcap.py --end gives the
      notch's wall there (wing, pier: apply fix_wallcap.py --end first, its helper is used).
  --tail slope|steps|hedge|planter|align|earth (with --fill; later_list 「ここが全部いまいち」): where the strip ends beside a lower plot, the fill's full-height
      block stood out there as a tall box with a cap. There the notch beyond the porch is filled low instead, in front of the notch's own
      back wall, which keeps its coping to the plot's edge as in main; elsewhere (a stone return, the notch carrying on) the block is as before.
        slope: a planted bank (法面): from the garden's level at the landing's end down to 1.5 cm over the paving at the plot's edge.
        steps: two planted terraces (段々の植え込み): stone, about 6/10 and 3/10 of the wall's height, a planted top on each.
        hedge: a low stone planter (a tenth of a plot high) with a clipped hedge in it (植え込み), well under the wall's top.
        planter: the hedge planter without its hedge (simpler, fewer parts): its face in the landing's line (3 mm behind it, the planted
               top 2 mm proud of the stone), its end in line with the notch wall's end, one planted top over it with no rim.
        align (そろえる): not low: the full-height block and its coping as before, but with its face in the porch's plane (3 mm behind the
               landing's face, the coping 2 mm proud), so it no longer stands out past the flight toward the street.
        earth (土手のまま): not stone: the plot's own ground carried on to its edge, earth body and top slab level with the garden, its end
               in the plane of the plot's side bank toward the lower plot, whose turf lip runs on along it; the notch's coping stops at
               the landing's end.
               Beside a plot whose notch carries on (its own flight along the street) the block is set back into the porch's plane, as
               align does, so it lines up with that flight and landing; elsewhere the full-height block stands as with --fill. Over
               these stone fills one coping covers the whole top from the notch wall's coping to the front, so no coping end, groove or
               step shows at the landing's end.
      All stand within the landing's depth (its face's plane at the front, the notch wall behind), so nothing reaches the pavement.
usage: fix_landing.py --variant 1|2 [--fill A|B [--end wing|pier|flush] [--tail slope|steps|hedge|planter|align|earth]] --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
VARIANTS = (1, 2)
RAIL0 = "wR=.48,wI=.5-NB+.012,uA=uTop,uB=uF-.012*sg,pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);pts.slice(1).concat([P((uA+uB)/2,wR)]).forEach(q=>cyl(.006,.006,.14,5,q.x,ty+LU,q.z,'#6b6f78'))"
RAIL = {
    1: "wR=.48,wI=.5-NB+.012,uA=uTop,uB=uF-.012*sg,pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);pts.slice(1).concat([P((uA+uB)/2,wR)]).forEach(q=>cyl(.006,.006,.14,5,q.x,ty+LU+.004,q.z,'#6b6f78'))",
    2: "wR=.48,wI=dr?(a?c.o.a:c.o.b)+.004:.5-NB+.012,uA=uTop,uB=uF-.012*sg,pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);(dr?[pts[1]]:pts.slice(1)).concat([P((uA+uB)/2,wR)]).forEach(q=>cyl(.006,.006,.14,5,q.x,ty+LU,q.z,'#6b6f78'))",
}
END = {1: 'dm/.48+.035', 2: 'dm+DW+.036'}
SAY = {1: "ends at the house's corner, 1 cm past its plinth (dm/.48: the house's half-width; its plinth runs .025 beyond)",
       2: "ends .036 past it, the door and the flight's top and no more (its rail just clears the door surround, its end stays inside the house's side for every house width .3-.37)"}
RSAY = {1: "the landing outside the door is railed on its open sides: toward the street and over the drop at its far end (the posts stand on the landing's top, a hair above the house's plinth) */",
        2: "the landing outside the door is railed on its open sides: toward the street and over the drop at its far end; under a door the rail turns back into the house wall (dr: fixed to it, no post) */"}


COMMON = [
    ("const LU=SR.mid&&landDoor(c)?.06:0,",
     "const tn=topY(n)+(NB?.035:0)/* in a notch the flight stands on the floor laid at the pavement's height (below) */,LU=SR.mid&&landDoor(c)?.06:0,"),
    ("st=Lr/ns;if(skip)return;RVT=1;",
     "st=Lr/ns;/* the notch's floor lies at the pavement's height, 3.5 cm over the street (its kerb), so the way in from the pavement to the first step is level (「ここが一段横の歩道と比べて下がっている」: it lay at the street's, a step down from the pavement beside it); "
     "the flight, its landing and rails and the fill beyond stand on it (tn): over the strip's paving, from inside the notch's back wall to the pavement's back edge, along the strip to 3 mm into the stone return at an end where there is one, else to the cell's edge */"
     "if(NB){const fe=s=>endFace(C[c.i+tx*s]?.[c.j+tz*s],a,b,topY(n))?.473*s:.5*s,f0=fe(-1),f1=fe(1);box(tx?f1-f0:NB,.035,tz?f1-f0:NB,x0+a*(.5-NB/2)+tx*(f0+f1)/2,topY(n),z0+b*(.5-NB/2)+tz*(f0+f1)/2,'#e4ded2',{},false)}"
     "if(skip)return;RVT=1;"),
    ("a,b,tn)?.47*sg:uF", "a,b,topY(n))?.47*sg:uF"),
    ("ox=x0+a*(.575-NB),oz=z0+b*(.575-NB)",
     "sw=SR.mid&&NB?NB-.017:.13,so=SR.mid&&NB?(1.003-NB)/2:.575-NB,ox=x0+a*so,oz=z0+b*so"),
    ("for(let k=0;k<ns;k++){const u=uTop-sg*(Lr-(k+.5)*st);box(tx?st+.002:.13,(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13,ox+tx*u,tn-.01,oz+tz*u,'#cfc6b6')}",
     "/* under a landing the steps are as deep as the landing (their street faces in its plane, .493 out), so no sliver of the landing's end stands proud of the flight beside its top step */for(let k=0;k<ns;k++){const u=uTop-sg*(Lr-(k+.5)*st);box(tx?st+.002:sw,(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:sw,ox+tx*u,tn-.01,oz+tz*u,'#cfc6b6')}"),
    ("const u0=uTop-sg*Lr,u1=uTop,",
     "const u0=uTop-sg*(Lr+(sw>.13?.008:0))/* clear of the first step, which now reaches the rail's line */,u1=uTop,"),
]


def edits(v):
    return COMMON + [
        ("uF the landing's far end (all along the wall, from c's middle); far: it climbs back from beyond the door (its landing then ends at uF); skip: no flight here */",
         "uF the landing's far end (along the wall, from c's middle); dr: under a house door (its landing then ends at uF, near the door); skip: no flight here */"),
        ("so the landing it steps onto lies right in front of the door and runs on along the wall past it to the railed end. With a tunnel mouth at the end of the wall on that side, the flight climbs back",
         "so the landing it steps onto lies right in front of the door and " + SAY[v] + ", at the railed end (a 玄関 porch). With a tunnel mouth at the end of the wall on that side, the flight climbs back"),
        ("uF=far?dsg*(dm-DW-.04):.467*sg;return {sg,uTop,Lr,uF,far,skip:",
         "uF=dS?dsg*(far?dm-DW-.04:" + END[v] + "):.467*sg;return {sg,uTop,Lr,uF,dr:!!dS,skip:"),
        ("{sg,uTop,Lr,uF,far,skip}=flight(c,a,b,SR)", "{sg,uTop,Lr,uF,dr,skip}=flight(c,a,b,SR)"),
        ("it starts right at the top step and runs to the stone return at the strip's end where there is one (else to the railed end), so no gap shows */",
         "it starts right at the top step and, under a door, ends at the railed end near the door; elsewhere it runs to the stone return at the strip's end where there is one (else to the railed end), so no gap shows */"),
        ("ue=!far&&endFace(", "ue=!dr&&endFace("),
        ("the landing outside the door is railed on its open sides: toward the street and over the drop at its far end */", RSAY[v]),
        (RAIL0, RAIL[v]),
    ]


FW = {'A': .54, 'B': .493}
FSAY = {'A': "in the retaining wall's line, so the flight and the porch stand in a niche cut into the wall",
        'B': "in the porch's plane, so the flight, the porch and the wall beyond read as one face"}


ESAY = {'wing': "; beside a lower plot its end turns the corner as a wing wall (袖壁, fix_wallcap.py --end wing)",
        'pier': "; beside a lower plot an end post (親柱, fix_wallcap.py --end pier) stands over its end and the plot's lip",
        'flush': "; beside a lower plot (not below the street) it and its coping run on to the plot's lip line, 3 mm past it (its coping 6 mm), as fix_wallcap.py --end flush does the notch's wall"}


def FE(e):
    """the fill's far end (fe) and its coping's (ce); lo: beside a lower plot (the --end treatments)"""
    if e == 'flush':
        return "lo=!ef&&!on&&!!m&&topY(m)<ty-.05&&topY(m)>=tn-.03,fe=sg*(ef?.47:on?.495:lo?.533:.503),ce=sg*(ef?(wallAt(m,a,b)?.465:.4675):on?.4975:lo?.536:.506),"
    return ("lo=!ef&&!on&&!!m&&topY(m)<ty-.05," if e else '') + "fe=sg*(ef?.47:on?.495:.503),ce=sg*(ef?(wallAt(m,a,b)?.465:.4675):on?.4975:.506),"


TAILS = ('slope', 'steps', 'hedge', 'align', 'planter', 'earth')
LOWT = ('slope', 'steps', 'hedge', 'planter')  # tails lower than the wall: the notch's back wall keeps its coping to its end
TSAY = {'slope': "a planted bank (法面) from the garden's level at the landing's end down to 1.5 cm over the paving at the plot's edge",
        'steps': "two planted terraces (段々の植え込み) of stone, about 6/10 and 3/10 of the wall's height, each with a planted top inset 1 cm from its open edges and 8 mm proud (running 3 mm into the landing and the wall, so none of its faces lies in a stone face's plane)",
        'hedge': "a low stone planter, a tenth of a plot high, planted (the planting running 3 mm into the landing and the wall) and with a clipped hedge in it, its top well under the wall's",
        'align': "the full-height fill as elsewhere, but its face set back into the porch's plane (3 mm behind the landing's face, its coping 2 mm proud of it), so the landing, the flight and the fill end read as one front; it ends as a wall's end does",
        'planter': "a low stone planter, a tenth of a plot high, the hedge planter without its hedge and without the planting's inset rim (「ここが右か左とどちらとも段差がある」): its stone face 3 mm behind the landing's face and its end 2.5 mm short of the plot's edge, in line with the notch wall's end; the planted top covers it whole, 2 mm proud of its face (still 1 mm behind the landing's) and 2 mm past its end, running 3 mm into the landing and the wall, so the front reads as one line with the landing's and no two faces lie in one plane",
        'earth': "the plot's own ground carried on (土手のまま, 「左の素材を右の土をそのまま続けて」): an earth body and its top slab as the plot's (the same colours, snow and season), level with the garden, from 3 mm inside the landing's end to the plot's edge, where its end lies in the plane of the plot's side bank toward the lower plot and meets it end to end; its back meets the plot's ground at the notch's back line (the notch wall's top and end lie inside it), its face toward the street 3 mm behind the landing's; the plot's turf lip on that side runs on along it to 1 mm behind the landing's face instead of stopping at the notch's back wall, so the bank reads as one, with no stone end"}
TB = ("const ut=sg*.4975,wb=.5-NB+.002,wf=.493,H=ty-tn,L=Math.abs(ut-uF),gc=capTone(c,capC(c)),"
      "Bx=(u0,u1,w0,w1,y0,y1,col,o)=>box(tx?Math.abs(u1-u0):w1-w0,y1-y0,tz?Math.abs(u1-u0):w1-w0,x0+a*(w0+w1)/2+tx*(u0+u1)/2,y0,z0+b*(w0+w1)/2+tz*(u0+u1)/2,col,o);")
TBODY = {
    'slope': "const g=new THREE.BoxGeometry(tx?L:wf-wb,H,tz?L:wf-wb),P=g.attributes.position;for(let k=0;k<P.count;k++)if(P.getY(k)>0&&(tx?P.getX(k):P.getZ(k))*sg>0)P.setY(k,.015-H/2);g.computeVertexNormals();"
             "put(TR(g,x0+a*(wb+wf)/2+tx*(uF+ut)/2,tn+H/2,z0+b*(wb+wf)/2+tz*(uF+ut)/2),gc,GO(c))",
    'steps': "const um=(uF+ut)/2;[[uF,um,.62],[um,ut,.3]].forEach(([u0,u1,k])=>{const y=tn+H*k;Bx(u0,u1,wb,wf,tn,y,'#bdb5a8');Bx(u0===uF?uF-.003*sg:u0+.01*sg,u1-.01*sg,wb-.003,wf-.01,y-.015,y+.008,gc,GO(c))})",
    'hedge': "Bx(uF,ut,wb,wf,tn,tn+.1,'#bdb5a8');Bx(uF-.003*sg,ut-.012*sg,wb-.003,wf-.012,tn+.085,tn+.106,gc,GO(c));Bx(uF+.02*sg,ut-.03*sg,.362,wf-.035,tn+.1,tn+.24,'#4d7a3c')",
    'align': "Bx(uF,fe,w0,wf-.003,tn-.035,ty,'#bdb5a8');Bx(cs,ce,wf+.002-cw,wf+.002,ty-.03-kc,ty+.01+kc,'#9d958a')",
    'planter': "Bx(uF,ut,wb,wf-.003,tn,tn+.09,'#bdb5a8');Bx(uF-.003*sg,sg*.4995,wb-.003,wf-.001,tn+.085,tn+.105,gc,GO(c))",
    'earth': "Bx(uF-.003*sg,sg*.5,w0,wf-.003,topY(n),ty-.08,c.e>=3&&T.ter==='山あい'?mtnSide(c):'#8d603f');Bx(uF-.003*sg,sg*.5,w0,wf-.003,ty-.08,ty,gc,GO(c))"}
# --tail earth, the fill beyond the porch: beside a lower plot the plot's ground (TBODY); beside a plot whose notch carries on (its own flight
# along the same street) a stone block set back into the porch's plane, as --tail align, so it lines up with that flight and landing
# (「横も階段で土手が横にないときは、ついている階段の方に合わせるべくセットバックする」); elsewhere the full-height block of --fill. Over a stone fill
# one coping covers the whole top, from the notch wall's coping (cut at the landing's end, which it meets end to end) out to the front, so
# no coping end, groove or step shows at the landing's end (「前のブロックとブロックの間の段差みたいなのが残っていたりする」); at a stone return
# level with the plot it runs on over the notch wall's line to where that coping would have ended, beside the return's own copings
EARTHFILL = ("{" + TB + "const cp=(u0,u1,w0,w1)=>Bx(u0,u1,w0,w1,ty-.03-kc,ty+.01+kc,'#9d958a');"
             "if(on){/* the next plot's notch carries on, with its own flight: the fill is set back into the porch's plane, one coping over it */"
             "Bx(uF,fe,w0,wf-.003,tn-.035,ty,'#bdb5a8');cp(uF-.002*sg,ce,w0-.032,wf+.002)}"
             "else if(!ef&&!!m&&topY(m)<ty-.05){/* beside a lower plot the notch is filled with " + TSAY['earth'] + " */" + TBODY['earth'] + "}"
             "else{/* the full-height block, one coping over it */Bx(uF,fe,w0,FW,tn-.035,ty,'#bdb5a8');cp(uF-.002*sg,ce,w0-.032,FW+.005);if(ef&&topY(m)>=ty-.001)cp(ce,sg*.506,w0-.032,w0+.045)}}")
# --tail earth: the plot's turf lip toward the lower plot runs on along the filled notch (eTail: that side of c is such a fill)
EARTH = [
    ("endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)},",
     "endFace=(m,na,nb,tn)=>{if(!m||isW(m)||topY(m)-tn<.05)return false;const q=notchOf(m);return !(q&&q[0]===na&&q[1]===nb&&Math.abs(q[2]-tn)<.05)},"
     "/* side s (along its notch) of plot c is where the notch beyond a house porch is filled with the plot's own ground (pf, beside a lower plot: fix_landing.py --tail earth) */"
     "eTail=(c,s)=>{const q=notchOf(c),Z=q&&wallAt(c,q[0],q[1])&&stairAt(c,q[0],q[1]),F=Z?.mid&&flight(c,q[0],q[1],Z);if(!F?.pf||F.sg!==s)return false;const m=C[c.i+(q[1]?s:0)]?.[c.j+(q[0]?s:0)];"
     "return !!m&&!endFace(m,q[0],q[1],q[2])&&!(wallAt(m,q[0],q[1])&&nbOf(m,q[0],q[1])===NOTD)&&topY(m)<topY(c)-.05},"),
    ("?-NOTD-.004/* [lookoutway] (later_list 283) its own stair notch on that side: the lip stops inside the notch's back wall instead of running on over the notch */:",
     "?(eTail(c,a+b)?-.008:-NOTD-.004)/* [lookoutway] (later_list 283) its own stair notch on that side: the lip stops inside the notch's back wall instead of running on over the notch; where the notch is filled with the plot's ground beyond the porch (eTail) it runs on along that to 1 mm behind the landing's face */:"),
    ("const fe=s=>endFace(C[c.i+tx*s]?.[c.j+tz*s],a,b,topY(n))?.473*s:.5*s,",
     "const fe=s=>pf&&s===sg&&eTail(c,sg)?uF+.003*sg:endFace(C[c.i+tx*s]?.[c.j+tz*s],a,b,topY(n))?.473*s:.5*s,"),
    ("z0+b*(.5-NB/2)+tz*(f0+f1)/2,'#e4ded2',{},false)}",
     "z0+b*(.5-NB/2)+tz*(f0+f1)/2,'#e4ded2',{},false);/* beyond a porch where the notch is filled with the plot's ground (eTail) the floor stops 3 mm inside it, the earth going down to the street's paving so the bank's side is earth to its foot; a 1 cm band of floor runs on in front of it to the edge, along the pavement */"
     "if(pf&&eTail(c,sg)){const u0=uF+.003*sg,u1=.5*sg;box(tx?Math.abs(u1-u0):.01,.035,tz?Math.abs(u1-u0):.01,x0+a*.495+tx*(u0+u1)/2,topY(n),z0+b*.495+tz*(u0+u1)/2,'#e4ded2',{},false)}}"),
]


def fill_edits(f, e=None, tl=None):
    return [
        ("dr: under a house door (its landing then ends at uF, near the door); skip: no flight here */",
         "dr: under a house door (its landing then ends at uF, near the door); pf: beyond that landing the notch is filled out again (not where the flight climbs back past the door); skip: no flight here */"),
        ("return {sg,uTop,Lr,uF,dr:!!dS,skip:", "return {sg,uTop,Lr,uF,dr:!!dS,pf:!!dS&&!far,skip:"),
        ("{sg,uTop,Lr,uF,dr,skip}=flight(c,a,b,SR)", "{sg,uTop,Lr,uF,dr,pf,skip}=flight(c,a,b,SR)"),
        ("{const Z=stairAt(c,a,b),cut=Z?.zp&&[-.18,.47].map(u=>u*flight(c,a,b,Z).sg).sort((p,q)=>p-q);/* [stairpath] no coping along a footpath's landing: the path runs over the wall top onto it */\n            (cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:[[-.5-f0,.5+f1]])",
         "{const Z=stairAt(c,a,b),F=Z?.mid&&flight(c,a,b,Z),cut=Z?.zp&&[-.18,.47].map(u=>u*F.sg).sort((p,q)=>p-q);/* [stairpath] no coping along a footpath's landing: the path runs over the wall top onto it; beyond a house porch the notch is filled out again (pf, below): its coping stops 2 mm inside the landing's end" + (" (not where it is filled low, beside a lower plot: the wall stands there to its end)" if tl in LOWT else '') + " */\n            (cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:F?.pf" + ("&&!(lo(F.sg)&&!on(F.sg,NB)&&!endFace(C[c.i+(a?0:F.sg)]?.[c.j+(a?F.sg:0)],a,b,tn))" if tl in LOWT else '') + "?(F.sg>0?[[-.5-f0,F.uF-.002]]:[[F.uF+.002,.5+f1]]):[[-.5-f0,.5+f1]])"),
        ("if(SR.zp)SR.ul=[Math.min(uTop,ue),Math.max(uTop,ue)]",
         "/* beyond the porch the notch is filled out again (pf), from the landing's end to the strip's end: a stone block, its face " + FSAY[f] + ", standing down in the paving as the walls do, its top level with the garden (meeting the plot's top at the notch's back line), with a coping on its street edge (starting 5 mm back along the landing, so it overhangs the block's end and no two end faces lie in one plane); "
         "at a stone return (the next plot at full height) it meets it and its coping runs on to the next wall's, end to end (where fix_wallcap.py runs that wall's coping on over the return, to its start; with no wall there it stops 2.5 mm short); where the notch carries on into the next plot it stops 2.5 mm short of where that one's coping starts, its coping on to there; elsewhere it runs 3 mm on, its coping 6 mm, as a wall's end does" + ESAY.get(e, '') + " */"
         "if(pf){const m=C[c.i+tx*sg]?.[c.j+tz*sg],ef=endFace(m,a,b,topY(n)),on=!ef&&wallAt(m,a,b)&&nbOf(m,a,b)===NB," + FE(e) + "cs=uF-.005*sg,FW=" + repr(FW[f]).lstrip('0') + ",w0=.5-NB,cw=.077,kc=b?.005:0,fl=Math.abs(fe-uF),fm=(fe+uF)/2,cl=Math.abs(ce-cs),cm=(ce+cs)/2;"
         + (EARTHFILL if tl == 'earth' else ("if(!ef&&!on&&!!m&&topY(m)<ty-.05){/* beside a lower plot the notch is filled " + ("low: " + TSAY[tl] + "; the notch's back wall stands behind to its end" if tl in LOWT else "with " + TSAY[tl]) + " */" + TB + TBODY[tl] + "}else{" if tl else '') + "box(tx?fl:FW-w0,ty-tn+.035,tz?fl:FW-w0,x0+a*(FW+w0)/2+tx*fm,tn-.035,z0+b*(FW+w0)/2+tz*fm,'#bdb5a8');box(tx?cl:cw,.04+2*kc,tz?cl:cw,x0+a*(FW+.005-cw/2)+tx*cm,ty-.03-kc,z0+b*(FW+.005-cw/2)+tz*cm,'#9d958a')" + (";if(lo)wEnd(sg,w0,FW+.005,m)" if e in ('wing', 'pier') else '') + ("}" if tl else '')) + "}"
         "if(SR.zp)SR.ul=[Math.min(uTop,ue),Math.max(uTop,ue)]"),
    ] + (EARTH if tl == 'earth' else [])


def apply(t, v, f=None, e=None, tl=None):
    if (e or tl) and not f:
        sys.exit('--end and --tail go with --fill')
    if e in ('wing', 'pier') and t.count('wEnd=(s,w0,w1,m)=>') != 1:
        sys.exit('--end %s needs fix_wallcap.py --end %s applied first' % (e, e))
    for a, b in edits(v) + (fill_edits(f, e, tl) if f else []):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=[1, 2])
p.add_argument('--fill', choices=sorted(FW))
p.add_argument('--end', choices=['wing', 'pier', 'flush'])
p.add_argument('--tail', choices=TAILS)
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in VARIANTS:
        apply(t, v)
        for f in FW:
            apply(t, v, f)
            apply(t, v, f, 'flush')
            for tl in TAILS:
                apply(t, v, f, None, tl)
    print('check ok')
    sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, never under /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant, a.fill, a.end, a.tail))
print('wrote', a.o)
