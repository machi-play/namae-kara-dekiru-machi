#!/usr/bin/env python3
"""[endrail] a door landing whose end is closed by high ground runs on to that ground; no railing across that end.
Body: the landing outside a house door (and an apartment's) stops 3 cm short of the strip's end where a stone return stands there (the next
plot at full height, not carrying the notch on): from above a grey band (the return's top, the coping's corner over it) lies 5 to 6 cm below
the landing's top, between the landing and the next ground. The rail turns back to the wall at the landing's far end wherever that end is.
After, where the end is closed (cl: the landing runs to the strip's end, and the ground beside it is a stone return's, no lower than this
plot's own: a level neighbour, a higher block, the mountain's foot):
  - the landing itself runs on 3.15 cm, to 1.5 mm past the plot's edge (into the next block, as walls run on), over the return and the
    coping's corner: its top, colour and street face carry on to the high ground, no grey piece, no gap;
  - the coping's corner over the return stops at the plot's edge (under the landing; it ran 6 mm on, onto the next plot);
  - the rail toward the street runs on to a post 1.2 cm short of the landing's new end (3.45 cm further); no rail across the end, no post
    at the wall.
Also:
  - beside a notch of the next plot's that carries on (same floor, that plot no lower): the landing runs on 3.2 to 3.7 cm, to 1.5 mm past the
    copings' joint, its turned-back rail and posts with it. This plot's coping (whose face can stand a few mm off the next plot's) ends
    inside the landing; the next plot's wall and coping butt the landing's end face: no stub of coping at the corner;
  - a stone return beside higher ground (the mountain's foot, a higher block) that no landing runs over (the flight's foot end): it stopped at this plot's height, a
    ledge under the wall above. It now rises to that ground's line (1 cm under it, sloping with the mountain's edge), its piece in the
    street wall's line to that wall's top, with a coping's end that meets the wall's coping: one face from the pavement to the coping.
Unchanged: an end over a lower plot, a flight that climbs back past the door and ends mid-strip.
Applies before or after landing2/fix_landing2.py (either fill) and fix_notchalign.py: with landing2 a door's landing ends at the house's
corner, not at the strip's end, so it and its turned-back rail stay as they are there.
usage: fix_endrail.py --src IN (--check | -o OUT)   (never writes under /home/user/name-town)"""
import argparse, os, sys

EDITS = [
    ("?.47*sg:uF,ll=",
     "?(topY(C[c.i+tx*sg][c.j+tz*sg])>=ty-.005?.5015/* [endrail] closed by ground no lower than this plot's: the landing runs on over the stone return to 1.5 mm past the plot's edge, up to that ground */:.47)*sg:(Math.abs(uF)>.46&&notchOn(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn,ty,NB)?/* [endrail] beside a notch that carries on: to 1.5 mm past the copings' joint, so this plot's coping ends inside the landing and the next plot's butts its end face */.5015*sg-.0025:uF),ll="),
    ("endFace=(m,na,nb,tn)=>{",
     "/* [endrail] endTop: how high the ground of the next cell m stands along its side toward this plot (sg: the way to m along the wall), v out from the plot's middle toward side na,nb: a block's top, or the mountain slope's own edge as drawn;"
     " notchOn: m carries this plot's stair notch on at the same floor, no lower than this plot */"
     "endTop=(m,na,nb,sg,v)=>MSET.has(m)?(H=>{const x=Math.min(1,Math.max(0,v*(na+nb)+.5))*(H.length-1),k=Math.min(H.length-2,Math.floor(x));return H[k]+(H[k+1]-H[k])*(x-k)})(mtnEdge(m,na?0:-sg,na?-sg:0)):topY(m),"
     "notchOn=(m,a,b,tn,ty,NB)=>!!m&&!endFace(m,a,b,tn)&&wallAt(m,a,b)&&nbOf(m,a,b)===NB&&topY(m)>=ty-.005,endFace=(m,na,nb,tn)=>{"),
    ("if(ww)box(na?ww+d:fw,hh+.035+pv,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035-pv,sz+(na?fu:nb*(NOTD+ww-d)/2),'#bdb5a8');",
     "if(ww)box(na?ww+d:fw,hh+.035+pv,na?fw:ww+d,sx+(na?na*(NOTD+ww-d)/2:fu),tn-.035-pv,sz+(na?fu:nb*(NOTD+ww-d)/2),'#bdb5a8');"
     "/* [endrail] beside higher ground (T1: its height at the street's corner, T0 at the notch's back) the return does not stop at this plot's height, a ledge under the wall above: it rises to 1 cm under that ground's line"
     " (sloping with the mountain's edge), its piece in the wall's line to the next wall's top, under a coping's end that meets that wall's coping. SQ: a block from v0 to v1 out from the plot's middle, uw wide about uc along the wall,"
     " from y0 up to ta at v0 and tb at v1 */"
     "{const T0=endTop(m,na,nb,sg,.5-NOTD),T1=endTop(m,na,nb,sg,.5);if(T1>ty+.02&&!(Z=>!!Z&&!!Z.mid&&(Z=flight(c,na,nb,Z)).sg===sg&&Math.abs(Z.uF)>.46)(stairAt(c,na,nb))/* not under a door landing's closed end: the landing itself runs on to that ground there */){const SQ=(uc,uw,v0,v1,y0,ta,tb,col)=>{const g=new THREE.BoxGeometry(na?v1-v0:uw,1,na?uw:v1-v0),p=g.attributes.position;"
     "for(let i=0;i<p.count;i++){const f=(na?p.getX(i)*na:p.getZ(i)*nb)>0;p.setY(i,p.getY(i)>0?(f?tb:ta):y0)}g.computeVertexNormals();put(TR(g,x0+(na?na*(v0+v1)/2:uc),0,z0+(na?uc:nb*(v0+v1)/2)),col)},ce=nb?.005:0;"
     "SQ(fu,fw,.5-NOTD,.5-d,ty,Math.max(ty+.001,T0-.01),T1-.01,'#bdb5a8');if(ww){SQ(fu,fw,.5-d,.54,ty,T1-.01,T1-.01,'#bdb5a8');SQ(sg*.4795,.029,MSET.has(m)?.497:.468,.545,T1-.03-ce,T1+.01+ce,T1+.01+ce,'#9d958a')}}}"),
    ("uA=uTop,uB=uF-.012*sg,",
     "uA=uTop,uB=(Math.abs(uF)>.46&&notchOn(C[c.i+tx*sg]?.[c.j+tz*sg],a,b,tn,ty,NB)?.5015*sg-.0025/* [endrail] the landing's end beside a notch that carries on */:uF)-.012*sg,"),
    ("K=(d0,d1,u0,u1)=>box(na?d1-d0:u1-u0,.04+2*ce,na?u1-u0:d1-d0,x0+(na?na*(d0+d1)/2:sg*(u0+u1)/2),ty-.03-ce,z0+(na?sg*(u0+u1)/2:nb*(d0+d1)/2),'#9d958a');",
     "kl=(Z=>!!Z&&!!Z.mid&&(Z=flight(c,na,nb,Z)).sg===sg&&Math.abs(Z.uF)>.46)(stairAt(c,na,nb))/* [endrail] a door landing runs on over this corner: the coping stops at the plot's edge, under it */,"
     "K=(d0,d1,u0,U1)=>{const u1=kl?Math.min(U1,.5):U1;box(na?d1-d0:u1-u0,.04+2*ce,na?u1-u0:d1-d0,x0+(na?na*(d0+d1)/2:sg*(u0+u1)/2),ty-.03-ce,z0+(na?sg*(u0+u1)/2:nb*(d0+d1)/2),'#9d958a')};"),
    ("pts=[P(uA,wR),P(uB,wR),P(uB,wI)];rl(pts[0],pts[1]);rl(pts[1],pts[2]);",
     "eM=C[c.i+tx*sg]?.[c.j+tz*sg],/* [endrail] cl: the landing's end is closed: it runs to the strip's end (uF there), against ground at full height (a stone return) no lower than this plot's."
     " The rail toward the street runs on with the landing to its end post; no rail across that end, no post at the wall */cl=Math.abs(uF)>.46&&endFace(eM,a,b,tn)&&topY(eM)>=ty-.005,"
     "pts=[P(uA,wR),P(cl?.4895*sg:uB,wR)].concat(cl?[]:[P(uB,wI)]);rl(pts[0],pts[1]);if(!cl)rl(pts[1],pts[2]);"),
]


def apply(t):
    for a, b in EDITS:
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
    a = p.parse_args()
    t = apply(open(a.src, encoding='utf8').read())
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
