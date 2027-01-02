#!/usr/bin/env python3
"""sidewalk: how the edges of a street are laid out (歩道の付け方).

Variants (each is a different rule for the two edges of every straight street cell and the corners of a crossroads):
  0  現在           a raised pavement (.13 wide, .035 high) on both sides of every street, whatever is beside it (main as it is)
  1  生活道路       no raised pavement: a white edge line (外側線) and the strip outside it (路側帯) at road level;
                    the strip is painted green (グリーンベルト) where houses, landmarks or steps front the street
  2  片側歩道       a raised pavement along one side of each block: the side more houses / landmarks front (the whole block);
                    the other side a white line and 路側帯 (a block nothing fronts gets lines on both sides)
  3  道路の格       the main street (the long east-west street; every street in a 'traffic' town) gets kerbed pavements on both
                    sides with street trees in pits (街路樹); side streets get a white line only
  4  必要な所だけ   a raised pavement only where something fronts the street (door, landmark, steps, station); beside fields,
                    water, beaches and open lots an earth-and-weed shoulder (路肩) and no line (農道)
  5  リアル詳細     pavements as now (kerb stones shown) plus dropped kerbs (切り下げ) and yellow tactile tiles (点字ブロック) at every
                    crossing, and a white guard fence (転落防止柵) along a pavement over water or a drop

Only drawing changes; the town plan (and its random stream) is not touched.  Lamps, signal poles and the dead-end kerb follow the
footway: a signal pole stands on whatever surface is under it, a lamp is never set back off the walking surface, a dead-end kerb runs
to the edge where there is no pavement.

usage:  python3 fix_sidewalk.py [--check] [--variant N] [--param] [-o OUT] [SRC]
   --check     only verify every anchor occurs exactly once in SRC (nothing written)
   --variant   1..5 (default 1); 0 writes SRC unchanged
   --param     (test page only) read the variant from window.__SWV at build time
   -o OUT      output file (default: SRC with .sidewalk-vN.html)
SRC defaults to /home/user/name-town/index.html (read only).
"""
import os, sys

MAIN = '/home/user/name-town/index.html'

HELPER = r"""
    /* ---- [sidewalk] the two edges of a street. Each side of a straight street cell gets one of:
       'P' a raised pavement (.13 wide, .035 high), 'L' a white edge line (外側線) with the strip outside it (路側帯) at road level,
       'G' the same strip painted green (グリーンベルト), 'S' an earth-and-weed shoulder (路肩) with no line.
       SWV picks the rule: 0 pavements everywhere (as before), 1 生活道路, 2 片側歩道 (the fronted side of a block), 3 by the street's class
       (幹線: kerbed pavements and street trees; side streets: a line), 4 only where something fronts the street (農道 elsewhere),
       5 pavements with dropped kerbs, tactile tiles at the crossings and a guard fence over water or a drop ---- */
    const SWV=__SWVEXPR__,swRd=q=>q&&(q.t==='road'||q.t==='bridge'),
      swNb=(c,s)=>{const al=c.dir==='i';return C[c.i+(al?0:s)]?.[c.j+(al?s:0)]},
      /* something fronts the street: a house, a landmark's plot or its forecourt, a flight of steps down to it */
      swNeedN=n=>!!n&&(!!(n.o&&(n.o.k==='b'||n.o.k==='lm'))||n.t==='plaza'||!!n.fore||!!n.fst),
      swNeed=(c,s)=>swNeedN(swNb(c,s)),
      /* a block: the run of straight cells of one street between crossroads (or its ends); its pavement goes on the side more of it fronts (none if nothing does) */
      swRun=new Map(),swRunSide=c=>{const k=c.i+','+c.j;if(swRun.has(k))return swRun.get(k);const d=c.dir==='i'?[1,0]:[0,1],run=[c];
        [1,-1].forEach(g=>{for(let q=C[c.i+g*d[0]]?.[c.j+g*d[1]];q&&q.t==='road'&&q.dir===c.dir;q=C[q.i+g*d[0]]?.[q.j+g*d[1]])run.push(q)});
        const n=s=>run.filter(q=>swNeed(q,s)).length,a=n(-1),b=n(1),v=a+b===0?0:b>=a?1:-1;run.forEach(q=>swRun.set(q.i+','+q.j,v));return v},
      swMain=c=>T.fx.has('traffic')||c.dir==='i',
      swKind=(c,s)=>{if(c.t==='bridge')return 'P';/* a bridge keeps its kerbs */if(!SWV||SWV===5)return 'P';if(c.dir==='x')return 'L';
        if(SWV===1)return swNeed(c,s)?'G':'L';if(SWV===2)return swRunSide(c)===s?'P':'L';if(SWV===3)return swMain(c)?'P':'L';
        const n=swNb(c,s);return swNeed(c,s)?'P':n&&!swRd(n)?'S':'L'},
      /* the side of a crossroads with no street: n is the cell beyond it; along: true when that side runs east-west (the main street's way) */
      swKindE=(n,along)=>{if(!SWV||SWV===5)return 'P';const nd=swNeedN(n);if(SWV===1)return nd?'G':'L';if(SWV===2)return nd?'P':'L';
        if(SWV===3)return T.fx.has('traffic')||along?'P':'L';return nd?'P':n&&!swRd(n)?'S':'L'},
      /* what lies past each end of a straight cell: 'X' a crossroads (its zebra crossing and stop line reach .32 into this cell), 'E' a dead end (its end kerb), 'T' a tunnel portal (its headwall stands .14 into this cell), '' anything else */
      swEnd=(c,g)=>{const d=c.dir==='i'?[g,0]:[0,g],m=C[c.i+d[0]]?.[c.j+d[1]];if(m&&m.t==='road'&&m.dir==='x')return 'X';if(!m||swRd(m))return '';
        if(!isW(m)&&topY(m)>topY(c)+.3&&R3.tunAt&&R3.tunAt(c,d[0],d[1]))return 'T';return 'E'},
      SWC={P:'#dcdcd8',K:'#c8c8c2',L:'#fbfaf5',G:'#3f9b5c',S:'#a9a27c',Y:'#efc02b',F:'#f2f2ee',low:'#d6d6d1'},
      /* a slab beside a street: u along the street, w across it (signed), y its foot, h its height */
      swB=(al,x0,z0,u0,u1,w0,w1,y,h,col)=>{if(u1-u0<.002||w1-w0<.002)return;/* thin paint and strips stand .5 mm clear of what they lie on, tops unchanged, so no underside shares a plane with the ground or with things standing on it */if(h<.006){y+=.0005;h-=.0005}box(al?u1-u0:w1-w0,h,al?w1-w0:u1-u0,x0+(al?(u0+u1)/2:(w0+w1)/2),y,z0+(al?(w0+w1)/2:(u0+u1)/2),col,{},0,false)},
      /* a dropped kerb (切り下げ) at a crossing: from .24 in from the cell's end the pavement is .012 high, with one .0235 step before it */
      SWLO=.012,SWMID=.0235,
      swTopKind=(k,lo)=>k==='P'?(lo===2?SWLO:lo===1?SWMID:.035):k==='G'?.003:k==='S'?.004:0;
    /* the height of the walking surface at (x,z) above its street cell's top (a signal pole stands on it) */
    const swAt=(x,z)=>{const c=C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];if(!c||c.t!=='road')return .035;const x0=WX(c.i)+.5,z0=WX(c.j)+.5;
      if(c.dir==='x'){const a=Math.sign(x-x0),b=Math.sign(z-z0),ex=C[c.i+a]?.[c.j],ez=C[c.i]?.[c.j+b];
        if(Math.abs(x-x0)>=.37&&Math.abs(z-z0)>=.37){const k=swCorner(c,a,b);return k?swTopKind(k,SWV===5?2:0):0}
        if(Math.abs(x-x0)>=.37&&!swRd(ex))return swTopKind(swKindE(ex,false),SWV===5?(Math.abs(z-z0)>=.24?2:0):0);
        if(Math.abs(z-z0)>=.37&&!swRd(ez))return swTopKind(swKindE(ez,true),SWV===5?(Math.abs(x-x0)>=.24?2:0):0);return 0}
      const al=c.dir==='i',u=al?x-x0:z-z0,w=al?z-z0:x-x0,s=w<0?-1:1,k=swKind(c,s),g=u<0?-1:1,e=swEnd(c,g),aw=Math.abs(w),au=Math.abs(u);
      if((k==='L'||k==='G'||k==='S')&&(e==='X'&&au>.18&&k!=='S'||e==='E'&&au>.43||e==='T'&&au>.34))return 0;if(aw<.37){if((k==='L'||k==='G')&&aw>=.33)return aw<.35?.004:k==='G'?.003:0;return 0}
      return swTopKind(k,SWV===5&&e==='X'?(Math.abs(u)>=.26?2:Math.abs(u)>=.2295?1:0):0)};
    /* a street lamp stays on the walking strip: no set-back off it toward the carriageway beside a retaining wall; where a landmark's flight of steps lands on that strip the lamp is left out */
    const swLampOut=c=>{if(!SWV||c.dir==='x')return false;const al=c.dir==='i',n=al?C[c.i]?.[c.j-1]:C[c.i-1]?.[c.j],e=n&&STAIRS.get(n);return !!(e&&typeof e==='object'&&!e.mid&&(al?e.a===0&&e.b===1:e.a===1&&e.b===0))};
    /* the corner square of a crossroads: a pavement when the footway on either side of it is one, a shoulder when either is, else nothing */
    const swCorner=(c,a,b)=>{const ex=C[c.i+a]?.[c.j],ez=C[c.i]?.[c.j+b],kx=swRd(ex)?(ex.dir==='x'?'L':swKind(ex,b)):swKindE(ex,false),kz=swRd(ez)?(ez.dir==='x'?'L':swKind(ez,a)):swKindE(ez,true);
      return kx==='P'||kz==='P'?'P':kx==='S'||kz==='S'?'S':''};
    /* one side of a straight street cell */
    const swSide=(c,al,s,x0,ty,z0)=>{const k=swKind(c,s),e0=swEnd(c,-1),e1=swEnd(c,1),W=s>0?[.37,.5]:[-.5,-.37],ws=(a,b)=>s>0?[a,b]:[-b,-a];
      if(k==='P'){const kerb=SWV===3||SWV===5,lo0=SWV===5&&e0==='X',lo1=SWV===5&&e1==='X',u0=lo0?-.2295:-.5,u1=lo1?.2295:.5,[k0,k1]=ws(.37,.39),[p0,p1]=kerb?ws(.39,.5):W;
        /* the pavement (with its kerb stone along the road edge in 3 and 5) */
        swB(al,x0,z0,u0,u1,p0,p1,ty,.035,SWC.P);if(kerb)swB(al,x0,z0,u0,u1,k0,k1,ty,.035,SWC.K);
        /* 5: the dropped kerb toward a crossing, a step and the low run, its yellow warning tiles behind the crossing (clear of the lamp and the signal pole) */
        [[lo0,-1],[lo1,1]].forEach(([lo,g])=>{if(!lo)return;const m=(a,b)=>g>0?[a,b]:[-b,-a],[a0,a1]=m(.2295,.26),[b0,b1]=m(.26,.5);
          swB(al,x0,z0,a0,a1,...W,ty,SWMID,SWC.low);swB(al,x0,z0,b0,b1,...W,ty,SWLO,SWC.low);const [t0,t1]=m(.27,.36),[v0,v1]=ws(.385,.445);swB(al,x0,z0,t0,t1,v0,v1,ty+SWLO-.001,.003,SWC.Y)});
        /* 5: a guard fence along the outer edge where the pavement looks over water or a drop (not where steps lead down) */
        if(SWV===5){const n=swNb(c,s),d=al?[0,s]:[s,0];if(n===undefined||n&&!swRd(n)&&!swNeedN(n)&&(isW(n)||topY(n)<ty-.05)&&!lsAt(c,d[0],d[1])){const f0=lo0?-.2:-.5,f1=lo1?.2:.5,wf=s*.478;
          for(let p=Math.ceil((f0+.02)/.2-1e-9)*.2;p<=f1-.02+1e-9;p+=.2){const X=x0+(al?p:wf),Z=z0+(al?wf:p);cyl(.007,.007,.115,6,X,ty+.03,Z,SWC.F)}
          [.07,.11].forEach(h=>swB(al,x0,z0,f0+.004,f1-.004,wf-.005,wf+.005,ty+h,.01,SWC.F))}}
        /* 3: a street tree in a pit (植樹桝), on every other cell of the main street, where nothing fronts the street and no crossing, bridge or tunnel is near */
        if(SWV===3&&((c.i+c.j)&1)===0&&!e0&&!e1&&!swNeed(c,s)&&!c.rail&&![-1,1].some(g=>{const d=al?[g,0]:[0,g],m=C[c.i+d[0]]?.[c.j+d[1]];return !m||m.t!=='road'||m.dir!==c.dir})){
          const tu=.12,tw=s*.445,X=x0+(al?tu:tw),Z=z0+(al?tw:tu);swB(al,x0,z0,tu-.045,tu+.045,tw-.04,tw+.04,ty+.03,.0075,winter?'#e9edf0':'#6a5038');
          const tc=LEAF[T.season][(c.i*7+c.j*3)%2?3:2];if(winter||!inst('oak',X,ty+.0375,Z,(c.i*31+c.j*17)%6,fitS('oak',0,.34),tc)){cyl(.009,.012,.17,6,X,ty+.0375,Z,'#6b4a33');if(!winter)put(TR(SPH(.07,8,6),X,ty+.24,Z),tc)}}
        return}
      if(k==='L'||k==='G'){/* the edge line (and the green strip outside it) stops short of a crossing's stop line, and of a dead end's kerb */
        const u0=e0==='X'?-.18:e0==='E'?-.43:e0==='T'?-.34:-.5,u1=e1==='X'?.18:e1==='E'?.43:e1==='T'?.34:.5;const [l0,l1]=ws(.33,.35);swB(al,x0,z0,u0,u1,l0,l1,ty,.004,SWC.L);
        if(k==='G'){const [g0,g1]=ws(.35,.5);swB(al,x0,z0,u0,u1,g0,g1,ty,.003,SWC.G)}return}
      if(k==='S'){const u0=e0==='E'?-.43:e0==='T'?-.34:-.5,u1=e1==='E'?.43:e1==='T'?.34:.5,[g0,g1]=ws(.37,.5);swB(al,x0,z0,u0,u1,g0,g1,ty,.004,SWC.S)}};
    /* a crossroads: the sides with no street get a footway of their own kind; the corners a pavement or shoulder square where one meets them */
    const swCross=(c,x0,ty,z0)=>{const rd=q=>swRd(q),lo=SWV===5;
      [[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const n=C[c.i+a]?.[c.j+b];if(rd(n))return;const k=swKindE(n,a===0),al=a===0,s=a||b,ws=(p,q)=>s>0?[p,q]:[-q,-p];
        if(k==='P'){const [p0,p1]=ws(.37,.5);if(lo){swB(al,x0,z0,-.24,.24,p0,p1,ty,.035,SWC.P);[[-.37,-.24],[.24,.37]].forEach(([u0,u1])=>swB(al,x0,z0,u0,u1,p0,p1,ty,SWLO,SWC.low))}
          else swB(al,x0,z0,-.5,.5,p0,p1,ty,.035,SWC.P);return}
        if(k==='S'){const [p0,p1]=ws(.37,.5);swB(al,x0,z0,-.37,.37,p0,p1,ty,.004,SWC.S);return}
        const [l0,l1]=ws(.33,.35);swB(al,x0,z0,-.33,.33,l0,l1,ty,.004,SWC.L);if(k==='G'){const [g0,g1]=ws(.35,.5);swB(al,x0,z0,-.37,.37,g0,g1,ty,.003,SWC.G)}});
      [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>{const ex=C[c.i+a]?.[c.j],ez=C[c.i]?.[c.j+b];
        /* a full pavement along a side with no street already covers its corners (except where the corner is dropped) */
        if(!lo&&(!rd(ex)&&swKindE(ex,false)==='P'||!rd(ez)&&swKindE(ez,true)==='P'))return;const k=swCorner(c,a,b);if(!k)return;
        const u=a>0?[.37,.5]:[-.5,-.37],w=b>0?[.37,.5]:[-.5,-.37];if(k==='P')swB(true,x0,z0,...u,...w,ty,lo?SWLO:.035,lo?SWC.low:SWC.P);
        else swB(true,x0,z0,...u,...w,ty,.004,SWC.S)})};
    /* the dead-end kerb fits between the pavements, or runs to the edge on a side with none */
    const swEndKerb=(c,lat)=>{const k0=swKind(c,-1)==='P',k1=swKind(c,1)==='P',w0=k0?-.43:-.5,w1=k1?.43:.5;return lat?w1-w0:(w0+w1)/2};"""


def edits(variant, param):
    swv = "(window.__SWV??%d)" % variant if param else str(variant)
    return [
      # 1. the helpers, in the build scope before anything is drawn
      ("const topY=c=>isW(c)?WY:c.e*STEP,WX=i=>i-N/2,lamp=[];let curRef=null;",
       "const topY=c=>isW(c)?WY:c.e*STEP,WX=i=>i-N/2,lamp=[];let curRef=null;" + HELPER.replace('__SWVEXPR__', swv)),
      # 2. a straight street cell's two edges
      ("/* wide pavements along both kerbs */[-1,1].forEach(s=>box(al?1:.13,.035,al?.13:1,x0+(al?0:s*.435),ty,z0+(al?s*.435:0),'#dcdcd8',{},0,false))}",
       "/* wide pavements along both kerbs */if(!SWV)[-1,1].forEach(s=>box(al?1:.13,.035,al?.13:1,x0+(al?0:s*.435),ty,z0+(al?s*.435:0),'#dcdcd8',{},0,false));else [-1,1].forEach(s=>swSide(c,al,s,x0,ty,z0))}"),
      # 3. a crossroads' sides and corners
      ("[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(rd(C[c.i+a]?.[c.j+b]))return;box(a?.13:1,.035,a?1:.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false)});\n          [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false))}}",
       "if(SWV)swCross(c,x0,ty,z0);else{[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(rd(C[c.i+a]?.[c.j+b]))return;box(a?.13:1,.035,a?1:.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false)});\n          [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',{},0,false))}}}"),
      # 4. the dead-end kerb
      ("let [px,pz]=P(0,.035);box(along?.07:.86,.035,along?.86:.07,px,ty,pz,'#ece6da',{},0,false);",
       "let [px,pz]=P(SWV?swEndKerb(c,false):0,.035);if(!(SWV&&c.dir==='x'&&swKindE(n,a===0)==='P'))/* (a crossroads' own pavement already runs along that side) */box(along?.07:SWV?swEndKerb(c,true):.86,.035,along?(SWV?swEndKerb(c,true):.86):.07,px,ty,pz,'#ece6da',{},0,false);"),
      # 5. street lamps: on the walking strip, never set back into the carriageway; none where a landmark's steps land
      ("else if(o.k==='lamp'&&[C[c.i-1]?.[c.j],C[c.i]?.[c.j-1],C[c.i-1]?.[c.j-1]].some(q=>q?.o?.k==='lm')){",
       "else if(o.k==='lamp'&&([C[c.i-1]?.[c.j],C[c.i]?.[c.j-1],C[c.i-1]?.[c.j-1]].some(q=>q?.o?.k==='lm')||swLampOut(c))){"),
      ("lx=x0-.4+(hi(C[c.i-1]?.[c.j])?.07:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?.07:0),hs=fitS('lamp',0,.62);",
       "lx=x0-.4+(hi(C[c.i-1]?.[c.j])?(SWV&&c.dir==='j'?0:.07):0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?(SWV&&c.dir==='i'?0:.07):0),hs=fitS('lamp',0,.62);"),
      ("lx=x0-.4+(hi(C[c.i-1]?.[c.j])?.07:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?.07:0);cyl(.016,.022,.58",
       "lx=x0-.4+(hi(C[c.i-1]?.[c.j])?(SWV&&c.dir==='j'?0:.07):0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?(SWV&&c.dir==='i'?0:.07):0);cyl(.016,.022,.58"),
      # 6. a signal pole stands on the surface under it (pavement, dropped kerb or road)
      ("g.position.set(px,y+.035,pz);",
       "g.position.set(px,y+(SWV?swAt(px,pz):.035),pz);"),
      # 7. a shop's banner (のぼり) pole by the road edge stands on the strip under it (green belt or edge line), not inside it
      ("g.position.set(px,ty,pz);const pm=new THREE.Mesh(pole",
       "g.position.set(px,ty+(SWV?swAt(px,pz):0),pz);const pm=new THREE.Mesh(pole"),
    ]


def main():
    a = sys.argv[1:]
    check = '--check' in a; param = '--param' in a
    variant = 1; out = None
    if '--variant' in a:
        i = a.index('--variant'); variant = int(a[i + 1]); del a[i:i + 2]
    if '-o' in a:
        i = a.index('-o'); out = a[i + 1]; del a[i:i + 2]
    if '-h' in a or '--help' in a:
        print(__doc__); return
    a = [x for x in a if x not in ('--check', '--param')]
    src = a[0] if a else MAIN
    h = open(src, encoding='utf-8').read()
    E = edits(variant, param)
    bad = 0
    for old, new in E:
        n = h.count(old)
        if n != 1:
            print('ANCHOR x%d: %r' % (n, old[:100])); bad += 1
    if 'swSide(' in h or '[sidewalk]' in h:
        print('already applied?'); bad += 1
    if bad:
        print('FAILED: nothing written'); sys.exit(1)
    if check:
        print('check ok: %d replacements, each anchor found exactly once in %s' % (len(E), src)); return
    if variant == 0 and not param:
        res = h
    else:
        res = h
        for old, new in E:
            res = res.replace(old, new, 1)
    dst = out or (src[:-5] if src.endswith('.html') else src) + '.sidewalk-v%d.html' % variant
    if os.path.realpath(dst) == os.path.realpath(MAIN):
        print('refusing to write over the main app'); sys.exit(1)
    open(dst, 'w', encoding='utf-8').write(res); print('written', dst)


if __name__ == '__main__':
    main()
