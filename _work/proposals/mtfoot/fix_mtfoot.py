#!/usr/bin/env python3
"""[mtfoot] 山あいの山のすそ：「ここの段差が嫌かも。せっかく山を曲線にしたから、草原まで曲線にして」(review 234_mountain_foot.png).

What it was: the mountain of a 山あい town is one curved height field, but only over the open mountain cells at level 3 and up (MSET). Its foot was
held at level 3 (.9) and stood one full step (+.3) above every town cell beside it, and the open lawn at levels 1-2 between the mountain and the town
stayed square blocks: flat grass terraces with brown earth cliffs, stepping down to the grassland.

The fix (variants 1-3): the open lawn round the foot (grass at level 1 or 2 with nothing but trees on it: never a house, a house's front cell, a
landmark's ground or its cleared ring, a path, a flight, a flower bed, water or a tunnel's hill, road or railway) joins the field, up to `ap`
cells out from the open slope. The field's floor runs from level 3 down to the grassland's level (STEP + bk) near the town's ground, so the slope
comes down in one curve. Where the field meets a kept cell:
  - plain ground (grass, a house's plot, a tree's plot, the railway's bed) at level 1-2: the field comes down flush with its top (+bk: the bank of variant 3);
  - a road, a plaza, a paddy, water, a flight: the field keeps the foot cell's own level along that side (the retaining wall and the
    river bank stay as they were), or the mountain's old step (+.3) where it is the mountain itself;
  - a kept mountain block (a tunnel's hill): its top, as before.
Each such edge height carries a soft shoulder (radius R) so the ground leaves it in a curve, not a kink. The facets go from the mountain's colours to
the lawn's colour as they come down (snow-white in winter), and the forest thins out toward the lawn. Every cell keeps its level (e): streets,
houses, landmarks, flights, tunnels, the railway and the door-reachability walk are unchanged.

Rebased on main 33ce02a8 (12/11). Since merge 7 ('ground') the app builds the mountain's height field with field(PN,MS) twice: gD, the ground as it
is, and gB, the ground as it was without the flights added so that every door can be walked to (nw); the forest is chosen on gB. The curved foot
now lives inside field(PN,MS,FT): gD gets the foot FOOT, grown from the open slope as before; gB gets FOOTB, grown the same way from the slope
without the added flights (MSET + NEWK, the flights that were there before). Where there is no added flight, gB is gD, as in the app. The result
is the same as the 6b76 version (fix_mtfoot_6b76.py, kept beside it) on the old base.

  --variant 1  すそを次の段まで（山に接する空き地 1 列）
  --variant 2  広くゆるやかなすそ（空き地 2 列まで、長い曲線）
  --variant 3  いちばん下に低い土手（1 と同じで、草原の手前に .1 の低い段）
  --variant 0  the app unchanged (writes a copy)

  python3 fix_mtfoot.py --variant N --src FILE -o OUT    write the patched app (never into /home/user/name-town/)
  python3 fix_mtfoot.py --check --src FILE               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, json, os, sys

VARIANTS = [0, 1, 2, 3]
# ap: rings of open lawn taken into the field; w: width of the mountain's fall to the town's ground (cells); ws: width of the floor's fall from
# level 3 to the grassland; R: the shoulder round an edge that keeps its height; bk: the bank left at the bottom
P = {1: {'ap': 1, 'w': 2.6, 'ws': 1.6, 'R': 1.0, 'bk': 0},
     2: {'ap': 2, 'w': 3.6, 'ws': 2.6, 'R': 1.2, 'bk': 0},
     3: {'ap': 1, 'w': 2.6, 'ws': 1.6, 'R': 1.0, 'bk': .1}}

A_DECL = "    const MSET=new Set();let mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
N_DECL = "    const MSET=new Set(),FOOT=new Set(),MV=%s;let mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"

A_SET = "MTN.forEach(c=>{if(open(c,LSC,q=>STAIRS.has(q)))MSET.add(c)});"
N_SET = A_SET + (
    "/* [mtfoot] the foot: the open lawn round it (grass at level 1 or 2 with nothing but trees on it; never a house or its front cell, a landmark's ground or its cleared ring, "
    "a path, a flight, a flower bed, water or a tunnel's hill, road or railway) joins the field, MV.ap cells out from the open slope, so the slope runs on down to the grassland. "
    "growF(seed,ls,st): those rings round the slope seed, with the flights ls/st (all of them for the ground as it is, only the ones that were there before for gB below) */"
    "const D4F=[[1,0],[-1,0],[0,1],[0,-1]],DF=new Set(),FS=STEP+MV.bk;L.all.forEach(c=>{if(c.o?.k!=='b')return;const [a,b]=doorOf(c),n=C[c.i+a]?.[c.j+b];if(n)DF.add(n)});"
    "const okF=(c,ls,st)=>c&&c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!c.clear&&!c.fore&&!c.flw&&!c.fst&&!TUN.has(c)&&!st(c)&&!ls.has(c)&&!DF.has(c)&&(!c.o||c.o.k==='t')&&!tunSides(c).length,"
    "growF=(seed,ls,st)=>{const S=new Set(seed),F=new Set();let fr=[...seed];for(let k=0;k<MV.ap;k++){const nx=[];fr.forEach(c=>D4F.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(!S.has(n)&&okF(n,ls,st)){S.add(n);F.add(n);nx.push(n)}}));fr=nx}return F};"
    "growF(MSET,LSC,q=>STAIRS.has(q)).forEach(c=>{MSET.add(c);FOOT.add(c)});")

# the height field: the curved foot's own, for the kept blocks PN, the open cells MS and the foot FT among them
A_FLD = ("      const field=(PN,MS)=>{const G=new Float32Array(NV*NV).fill(NaN);return (u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];const ci=u/RS,cj=v/RS;"
         "let y=shape(ci,cj);y=.9+(y-.9)*ss(-.15,2.1,dT(ci,cj));")
N_FLD = (
    "      const field=(PN,MS,FT)=>{const G=new Float32Array(NV*NV).fill(NaN);"
    "/* [mtfoot] the town's ground the foot comes down to (dK), and how far a point is from plain ground or the foot (dS): there the floor falls from level 3 to the grassland */"
    "const KEPT=L.all.filter(c=>!isW(c)&&c.e<3&&!MS.has(c)),dK=(ci,cj)=>{let m=9;KEPT.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m},"
    "softC=c=>c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.fallc&&!TUN.has(c)&&!notchOf(c)&&c.o?.k!=='lm',"
    "SOFT=[...KEPT.filter(softC),...FT],dS=(ci,cj)=>{let m=9;SOFT.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m};"
    "/* the height a kept cell asks for where the field meets it: plain ground or the railway's bed its top (+ the bank); a road, a plaza, a paddy, water or a flight the foot cell's own level "
    "(its retaining wall and bank stay as they were), or the mountain's step (+.3) beside the mountain itself; a kept mountain block its top */"
    "const tch=(ci,cj)=>{const cs=[];[Math.ceil(ci-1e-6)-1,Math.floor(ci+1e-6)].forEach(i=>[Math.ceil(cj-1e-6)-1,Math.floor(cj+1e-6)].forEach(j=>{const c=C[i]?.[j];if(c)cs.push(c)}));return cs},"
    "pinAt=(ci,cj)=>{const cs=tch(ci,cj);let r=-1,mt=false;const ft=[];cs.forEach(c=>{if(MS.has(c)){if(FT.has(c))ft.push(topY(c));else mt=true}});"
    "cs.forEach(c=>{if(MS.has(c))return;if(isW(c)){if(ft.length)r=Math.max(r,...ft);return}r=Math.max(r,c.e>=3?topY(c):softC(c)?topY(c)+MV.bk:mt||!ft.length?topY(c)+.3:Math.max(...ft))});return r},"
    "sOnly=(ci,cj)=>{const ks=tch(ci,cj).filter(c=>!MS.has(c));return ks.length&&ks.every(c=>!isW(c)&&softC(c))};"
    "/* the floor: level 3 away from the town, the grassland's level near plain ground and over the foot, raised in a soft shoulder round every edge that keeps a height */"
    "let PINS=null;const fl=(ci,cj)=>{if(!PINS){PINS=[];const sn=new Set();MS.forEach(c=>{for(let a=0;a<=RS;a++)for(let b=0;b<=RS;b++){const u=c.i*RS+a,v=c.j*RS+b;if(sn.has(u*NV+v))continue;sn.add(u*NV+v);const r=pinAt(u/RS,v/RS);if(r>FS+1e-3)PINS.push([u/RS,v/RS,r])}})}"
    "const F0=.9-(.9-FS)*(1-ss(0,MV.ws,dS(ci,cj)));let F=F0;PINS.forEach(([a,b,r])=>{if(r<=F)return;const d=Math.hypot(ci-a,cj-b);if(d<MV.R)F=Math.max(F,r-(r-F0)*ss(0,MV.R,d))});return F};"
    "return (u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];const ci=u/RS,cj=v/RS,F=fl(ci,cj);"
    "let y=shape(ci,cj);y=F+(y-F)*Math.max(ss(0,MV.w,dK(ci,cj)),ss(-.15,2.1,dT(ci,cj)));/* never below the app's own slope away from the foot, so the summit and the snow line stay where they were */")
A_WP = "let wp=0;PN.forEach(p=>{wp=Math.max(wp,cl(1.5-dRect(ci,cj,p),0,1))});"
N_WP = ("/* [mtfoot] a kept mountain block (a tunnel's hill) is met at its own level only right beside it, so the foot can still come down past it */"
        "let wp=0;PN.forEach(p=>{wp=Math.max(wp,cl(1-(dRect(ci,cj,p)-.1)/.7,0,1))});")
A_LO = ("        const ti=[Math.ceil(ci-1e-6)-1,Math.floor(ci+1e-6)],tj=[Math.ceil(cj-1e-6)-1,Math.floor(cj+1e-6)];let lo=.9;\n"
        "        ti.forEach(i=>tj.forEach(j=>{const c=C[i]?.[j];if(!c||MS.has(c)||isW(c))return;lo=Math.max(lo,topY(c)+(c.e>=3?0:.3))}));\n"
        "        y=Math.max(y,lo);G[k]=y;return y}},")
N_LO = ("        /* [mtfoot] where only plain ground is beside it the edge lies exactly on that ground's top, so the two meet without a step; elsewhere never under the floor or what a kept cell asks for */\n"
        "        const pn=pinAt(ci,cj);\n"
        "        y=pn>=0&&sOnly(ci,cj)?pn:Math.max(y,F,pn);G[k]=y;return y}},")
A_GD = "gD=field(PIN,MSET),gH=(u,v)=>{const y=gD(u,v);GMAX=Math.max(GMAX,y);return y},gB=NEWK.size?field(PIN.filter(c=>!NEWK.has(c)),new Set([...MSET,...NEWK])):gD;"
N_GD = ("gD=field(PIN,MSET,FOOT),gH=(u,v)=>{const y=gD(u,v);GMAX=Math.max(GMAX,y);return y},"
        "/* [mtfoot] the ground without the added flights has its own foot (FOOTB), grown from the slope as it was with only the flights that were there before */"
        "gB=(()=>{const MS0=[...MSET].filter(c=>!FOOT.has(c)),FOOTB=growF([...MS0,...NEWK],LS0,q=>STAIRS.has(q)&&!STAIRS.get(q).nw);"
        "return NEWK.size||FOOTB.size!==FOOT.size||[...FOOTB].some(c=>!FOOT.has(c))?field(PIN.filter(c=>!NEWK.has(c)),new Set([...MS0,...NEWK,...FOOTB]),FOOTB):gD})();")
A_FC = "            const fc=fujiCol((A[0]+B[0]+Cc[0])/3,(A[1]+B[1]+Cc[1])/3,(A[2]+B[2]+Cc[2])/3,[_n.x,_n.y,_n.z]);tri("
N_FC = ("/* [mtfoot] coming down the foot the facets turn to the lawn's colour (snow in winter) */"
        "let fc=fujiCol((A[0]+B[0]+Cc[0])/3,(A[1]+B[1]+Cc[1])/3,(A[2]+B[2]+Cc[2])/3,[_n.x,_n.y,_n.z]);"
        "{const yc=(A[1]+B[1]+Cc[1])/3;if(yc<1)fc=mix(fc,SEAS===3?'#f2f6fb':GR[T.season],ss(1,FS+.08,yc))}tri(")
A_SIDE = "col=sideCol((t0+t1)/2),"
N_SIDE = ("/* [mtfoot] where the slope stops above a kept block (a tunnel's hill, a house plot, a road) the cut is faced with the town's dressed retaining-wall stone, not raw soil */"
          "col=n&&!mine&&!isW(n)&&(TUN.has(n)||n.e<3)?'#bdb5a8':sideCol((t0+t1)/2),")
A_TREE = "const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,h=fjH(surfB(x,z));"
N_TREE = ("const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,y0=surfB(x,z),h=fjH(y0);"
          "/* [mtfoot] the forest thins out down the foot toward the lawn */if(y0<1&&q()>.15+.85*ss(FS+.05,1,y0))continue;")

PAIRS = lambda mv: [(A_DECL, N_DECL % mv), (A_SET, N_SET), (A_FLD, N_FLD), (A_WP, N_WP), (A_LO, N_LO), (A_GD, N_GD), (A_FC, N_FC), (A_SIDE, N_SIDE), (A_TREE, N_TREE)]


def mvjs(v):
    return json.dumps(P[v], separators=(',', ':')).replace('"', '')


def edits(variant):
    """(anchor, replacement) pairs for one variant (0: none)"""
    return PAIRS(mvjs(variant)) if variant else []


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    bad = 0
    for o, n in edits(1):
        c = s.count(o)
        print(f'{c}x {o[:70]!r}')
        bad |= c != 1
    if bad:
        sys.exit('anchor mismatch')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    if os.path.abspath(a.o).startswith('/home/user/name-town/') or os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
