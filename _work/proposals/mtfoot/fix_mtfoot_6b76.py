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

  --variant 1  すそを次の段まで（山に接する空き地 1 列）
  --variant 2  広くゆるやかなすそ（空き地 2 列まで、長い曲線）
  --variant 3  いちばん下に低い土手（1 と同じで、草原の手前に .1 の低い段）
  --variant 0  the app unchanged

  python3 fix_mtfoot.py --variant N [--src FILE] -o OUT    write the patched app
  python3 fix_mtfoot.py --check [--src FILE]               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, json, sys

VARIANTS = [0, 1, 2, 3]
# ap: rings of open lawn taken into the field; w: width of the mountain's fall to the town's ground (cells); ws: width of the floor's fall from
# level 3 to the grassland; R: the shoulder round an edge that keeps its height; bk: the bank left at the bottom
P = {1: {'ap': 1, 'w': 2.6, 'ws': 1.6, 'R': 1.0, 'bk': 0},
     2: {'ap': 2, 'w': 3.6, 'ws': 2.6, 'R': 1.2, 'bk': 0},
     3: {'ap': 1, 'w': 2.6, 'ws': 1.6, 'R': 1.0, 'bk': .1}}

A_DECL = "    const MSET=new Set();let mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
A_SET = "      MTN.forEach(c=>{if(c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!TUN.has(c)&&!STAIRS.has(c)&&!LSC.has(c)&&!notchOf(c)&&(!c.o||c.o.k==='t'))MSET.add(c)});"
A_TOWN = "      const TOWNC=L.all.filter(c=>!isW(c)&&c.e<3),dT=(ci,cj)=>{let m=9;TOWNC.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m};"
A_GH = "      const gH=(u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];const ci=u/RS,cj=v/RS;let y=shape(ci,cj);y=.9+(y-.9)*ss(-.15,2.1,dT(ci,cj));"
A_GHE = "        y=Math.max(y,lo);G[k]=y;GMAX=Math.max(GMAX,y);return y};"
A_FC = "            const fc=fujiCol((A[0]+B[0]+Cc[0])/3,(A[1]+B[1]+Cc[1])/3,(A[2]+B[2]+Cc[2])/3,[_n.x,_n.y,_n.z]);tri("
A_SIDE = "col=sideCol((t0+t1)/2),"
N_SIDE = ("/* [mtfoot] where the slope stops above a kept block (a tunnel's hill, a house plot, a road) the cut is faced with the town's dressed retaining-wall stone, not raw soil */"
          "col=MV&&n&&!mine&&!isW(n)&&(TUN.has(n)||n.e<3)?'#bdb5a8':sideCol((t0+t1)/2),")
A_TREE = "const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,h=fjH(surfY(x,z));"

N_DECL = "    const MSET=new Set(),FOOT=new Set(),MV=%s;let mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
N_SET = (A_SET + "\n").rstrip("\n") + (
    "/* [mtfoot] the foot: the open lawn round it (grass at level 1 or 2 with nothing but trees on it; never a house or its front cell, a landmark's ground or its cleared ring, "
    "a path, a flight, a flower bed, water or a tunnel's hill, road or railway) joins the field, MV.ap cells out from the open slope, so the slope runs on down to the grassland */"
    "if(MV){const D4=[[1,0],[-1,0],[0,1],[0,-1]],DF=new Set();L.all.forEach(c=>{if(c.o?.k!=='b')return;const [a,b]=doorOf(c),n=C[c.i+a]?.[c.j+b];if(n)DF.add(n)});"
    "const ok=c=>c&&!MSET.has(c)&&c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.rail&&!c.fallc&&!c.clear&&!c.fore&&!c.flw&&!c.fst&&!TUN.has(c)&&!STAIRS.has(c)&&!LSC.has(c)&&!notchOf(c)&&!DF.has(c)&&(!c.o||c.o.k==='t')&&!tunSides(c).length;"
    "let fr=[...MSET];for(let k=0;k<MV.ap;k++){const nx=[];fr.forEach(c=>D4.forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(ok(n)){MSET.add(n);FOOT.add(n);nx.push(n)}}));fr=nx}}")
N_TOWN = A_TOWN + (
    "/* [mtfoot] the town's ground the foot comes down to (dK), and how far a point is from plain ground or the foot (dS): there the floor falls from level 3 to the grassland */"
    "const KEPT=MV?L.all.filter(c=>!isW(c)&&c.e<3&&!MSET.has(c)):null,dK=(ci,cj)=>{let m=9;KEPT.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m},"
    "softC=c=>c.e<3&&c.t==='grass'&&!c.wet&&!c.pond&&!c.fld&&!c.bsn&&!c.grv&&!c.fallc&&!TUN.has(c)&&!notchOf(c)&&c.o?.k!=='lm',"
    "SOFT=MV?[...KEPT.filter(softC),...FOOT]:null,dS=(ci,cj)=>{let m=9;SOFT.forEach(c=>{const d=dRect(ci,cj,c);if(d<m)m=d});return m};")
N_GH = A_GH.replace("const gH=", "const gHo=")
N_GHE = A_GHE + (
    "/* [mtfoot] the height a kept cell asks for where the field meets it: plain ground or the railway's bed its top (+ the bank); a road, a plaza, a paddy, water or a flight the foot cell's own level "
    "(its retaining wall and bank stay as they were), or the mountain's step (+.3) beside the mountain itself; a kept mountain block its top */"
    "const FS=STEP+(MV?MV.bk:0),tch=(ci,cj)=>{const cs=[];[Math.ceil(ci-1e-6)-1,Math.floor(ci+1e-6)].forEach(i=>[Math.ceil(cj-1e-6)-1,Math.floor(cj+1e-6)].forEach(j=>{const c=C[i]?.[j];if(c)cs.push(c)}));return cs},"
    "pinAt=(ci,cj)=>{const cs=tch(ci,cj);let r=-1,mt=false;const ft=[];cs.forEach(c=>{if(MSET.has(c)){if(FOOT.has(c))ft.push(topY(c));else mt=true}});"
    "cs.forEach(c=>{if(MSET.has(c))return;if(isW(c)){if(ft.length)r=Math.max(r,...ft);return}r=Math.max(r,c.e>=3?topY(c):softC(c)?topY(c)+MV.bk:mt||!ft.length?topY(c)+.3:Math.max(...ft))});return r},"
    "sOnly=(ci,cj)=>{const ks=tch(ci,cj).filter(c=>!MSET.has(c));return ks.length&&ks.every(c=>!isW(c)&&softC(c))};"
    "/* the floor: level 3 away from the town, the grassland's level near plain ground and over the foot, raised in a soft shoulder round every edge that keeps a height */"
    "let PINS=null;const fl=(ci,cj)=>{if(!PINS){PINS=[];const sn=new Set();MSET.forEach(c=>{for(let a=0;a<=RS;a++)for(let b=0;b<=RS;b++){const u=c.i*RS+a,v=c.j*RS+b;if(sn.has(u*NV+v))continue;sn.add(u*NV+v);const r=pinAt(u/RS,v/RS);if(r>FS+1e-3)PINS.push([u/RS,v/RS,r])}})}"
    "const F0=.9-(.9-FS)*(1-ss(0,MV.ws,dS(ci,cj)));let F=F0;PINS.forEach(([a,b,r])=>{if(r<=F)return;const d=Math.hypot(ci-a,cj-b);if(d<MV.R)F=Math.max(F,r-(r-F0)*ss(0,MV.R,d))});return F};"
    "const gHn=(u,v)=>{const k=u*NV+v;if(!isNaN(G[k]))return G[k];const ci=u/RS,cj=v/RS,F=fl(ci,cj);let y=shape(ci,cj);y=F+(y-F)*Math.max(ss(0,MV.w,dK(ci,cj)),ss(-.15,2.1,dT(ci,cj)));/* never below the app's own slope away from the foot, so the summit and the snow line stay where they were */"
    "/* a kept mountain block (a tunnel's hill) is met at its own level only right beside it, so the foot can still come down past it */"
    "let wp=0;PIN.forEach(p=>{wp=Math.max(wp,cl(1-(dRect(ci,cj,p)-.1)/.7,0,1))});if(wp>0)y=y+(Math.max(Eo(ci,cj,.6),.9)-y)*ss(0,1,wp);"
    "/* where only plain ground is beside it the edge lies exactly on that ground's top, so the two meet without a step */"
    "const pn=pinAt(ci,cj);y=pn>=0&&sOnly(ci,cj)?pn:Math.max(y,F,pn);G[k]=y;GMAX=Math.max(GMAX,y);return y},gH=MV?gHn:gHo;")
N_FC = ("/* [mtfoot] coming down the foot the facets turn to the lawn's colour (snow in winter) */"
        "let fc=fujiCol((A[0]+B[0]+Cc[0])/3,(A[1]+B[1]+Cc[1])/3,(A[2]+B[2]+Cc[2])/3,[_n.x,_n.y,_n.z]);"
        "if(MV){const yc=(A[1]+B[1]+Cc[1])/3;if(yc<1)fc=mix(fc,SEAS===3?'#f2f6fb':GR[T.season],ss(1,FS+.08,yc))}tri(")
N_TREE = ("const x=WX(c.i)+.16+q()*.68,z=WX(c.j)+.16+q()*.68,y0=surfY(x,z),h=fjH(y0);"
          "/* [mtfoot] the forest thins out down the foot toward the lawn */if(MV&&y0<1&&q()>.15+.85*ss(FS+.05,1,y0))continue;")

PAIRS = lambda mv: [(A_DECL, N_DECL % mv), (A_SET, N_SET), (A_TOWN, N_TOWN), (A_GH, N_GH), (A_GHE, N_GHE), (A_FC, N_FC), (A_SIDE, N_SIDE), (A_TREE, N_TREE)]


def mvjs(v):
    return json.dumps(P[v], separators=(',', ':')).replace('"', '')


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at load by window.__DEV (0 = the app as it is)."""
    if page:
        return PAIRS('[null,%s][window.__DEV|0]' % ','.join(mvjs(v) for v in (1, 2, 3)))
    if variant == 0:
        return []
    return PAIRS(mvjs(variant))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', default='/home/user/name-town/index.html')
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
    if a.o and __import__('os').path.abspath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
