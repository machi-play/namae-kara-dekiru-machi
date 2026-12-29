#!/usr/bin/env python3
"""winterbloom: winter flowers in the small planters that are plain white slabs in winter today.
Today in winter the stadium plaza's three planters, the park's three flower boxes, the tower plaza's corner and side beds (under their hedges)
and the city hall forecourt's two tree boxes each show a flat white slab where the soil and the plants are.

Here, in winter only, each of them is a real planter: its own rim of four walls in its own colour (the snow shader leaves a thin line of snow
on the rim's top), and inside, the sleeper beds' winter soil (lumpy, dusted by the snow shader, the clods showing) with plants standing in it.
Flowers and leaves keep no snow, as in the plaza sleeper beds (the user kept those as they are).
  * stadium planters, park flower boxes: planted all over with the variant's flowers (the park boxes' clipped bushes are left out in winter: flower boxes are replanted for the season);
  * tower corner and side beds: the hedges stay (the winter hedges), standing in the soil, and flower: camellia blossoms on their sides, in the variant's colours;
  * city hall tree boxes: the tree stays, standing in the soil, the variant's flowers round its foot.
Variants (what is planted):
  1 パンジーとビオラ   the plaza sleeper beds' violas (the same code: bedWinter's clumps are moved into wViolas and shared); hedges: red 寒椿
  2 ガーデンシクラメン  garden cyclamen, red, pink, white and magenta over dark and marbled leaves; hedges: pink サザンカ
  3 クリスマスローズと日本水仙  nodding hellebores (white, dusky purple, pink, plum) with clumps of 日本水仙 (white, yellow cups, upright leaves); hedges: white and blush サザンカ
  4 寒椿の植えこみ   low clipped camellia bushes, dark glossy green with red and pink flowers; hedges: red 寒椿
Spring to autumn are unchanged. The hospital forecourt's plain-bed branch and tree-box branch (plant(...,0) / ptree(...,nb=0)) are never called in the app, so they are left alone.

  --variant N  1 (default) .. 4      --check  verify every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read   -o DST   where to write (never into the main app's folder)"""
import sys, os

MAIN_DIR = '/home/user/name-town'

# ---- the shared helper, inside bedT's scope (next to the sleeper beds' winter code) ----
F_OLD = "    const f=(w,d,shape='box',h=.055)=>WINTER?bedWinter(w,d,shape,h):Math.min(w,d)<.2?bedTimber(w,d,shape,h):bedT2L(w,d,shape,h);f.cascade=bedCascade;return f})();"
F_NEW = r"""/* [winterbloom] winter flowers in the small planters (stadium plaza planters, park flower boxes, tree boxes) and the soil under the tower's flowering hedges.
   wBloom(w,d,shape,h): the inside of a planter w x d whose rim is h tall (its base at y 0): the sleeper beds' winter soil (wSoil/wField), dark: it keeps no snow (the rim's top does), and,
   shape 'box' planted all over, 'tree' planted round a trunk at the centre, 'soil' bare (a hedge stands in it). __WHAT__; flowers and leaves keep no snow.
   wbRim(B,col,x,y,z,w,d,h,tx,tz,shape): the caller's planter in winter: four walls (tx, tz thick) with its B, and wBloom inside; returns wBloom's group, placed.
   wBlossom(m): camellia flowers on a winter hedge mesh m (its own frame): on the leafy sides (not the snow, not the top, clear of the soil it stands in), as meshes of m, cached by its geometry */
__PLANTS__
const wBloom=mkW('w_bloom',({w,d,h,shape,r,P})=>{const A=w/2-.0005,B=d/2-.0005,bare=shape==='soil',hf=wSoil(r,A,B,h,bare?.0012:.0022,650);wField(P,'#5b3f2d',false,A,B,h,hf,bare?.006:.0028);
  if(!bare)wPlants(P,r,A,B,hf,shape==='tree')},[...WSHED,'#5b3f2d']);
const wbRim=(B,col,x,y,z,w,d,h,tx,tz,shape)=>{[-1,1].forEach(s=>{B(w,h,tz,col,x,y,z+s*(d-tz)/2);B(tx,h,d-2*tz,col,x+s*(w-tx)/2,y,z)});const m=wBloom(w-2*tx,d-2*tz,shape,h);m.position.set(x,y,z);delete m.userData.bed/* like the plain blocks it replaces, no obstacle that moves a tree */;return m};
const WBH=new Map(),wBlossom=m=>{const geo=m.geometry;let G=WBH.get(geo);
  if(!G){const P=Parts(),p=geo.attributes.position,c=geo.attributes.color,ix=geo.index,n=ix?ix.count:p.count,r=rng(n),v=[0,1,2].map(()=>new THREE.Vector3()),e1=new THREE.Vector3(),e2=new THREE.Vector3(),nm=new THREE.Vector3(),at=[],R=.006;
    for(let t=0;t+2<n;t+=3){const id=[0,1,2].map(k=>ix?ix.getX(t+k):t+k);id.forEach((q,k)=>v[k].fromBufferAttribute(p,q));e1.subVectors(v[1],v[0]);e2.subVectors(v[2],v[0]);nm.crossVectors(e1,e2);const ar=nm.length()/2;
      if(ar<1e-8)continue;nm.normalize();if(nm.y<-.1||nm.y>.3||!id.every(q=>c.getY(q)>c.getX(q)*1.3&&c.getX(q)+c.getY(q)+c.getZ(q)<.6))continue;
      for(let k=Math.floor(ar*WBL.n+r());k>0;k--){let a=r(),b=r();if(a+b>1){a=1-a;b=1-b}const q=v[0].clone().addScaledVector(e1,a).addScaledVector(e2,b).addScaledVector(nm,.0004);
        if(q.y<.016||at.some(o=>o.distanceTo(q)<R*2.3))continue;at.push(q);bloom(P,WBL.c[Math.floor(r()*WBL.c.length)],'#f2cf4a',6,R,q.x,q.y,q.z,nm.clone().add(new THREE.Vector3(0,.25,0)).normalize(),.5,.0016)}}
    G=P.done();WBH.set(geo,G)}
  G.forEach(([col,s,g])=>{const b=new THREE.Mesh(g,mat(col));b.castShadow=b.receiveShadow=true;b.userData.nosnow=1;m.add(b)});return m};
""" + F_OLD.replace("f.cascade=bedCascade;", "f.cascade=bedCascade;f.wb=wbRim;f.wbl=wBlossom;")

# ---- what each variant plants: wPlants(P,r,A,B,hf,tree) over the soil hf, WSHED its colours that keep no snow, WBL the hedges' blossoms (c colours, n per m2 of leafy side) ----
WHAT = {
 1: "Planted with the plaza sleeper beds' violas (wViolas, shared with bedWinter); the hedges flower with red 寒椿",
 2: "Planted with garden cyclamen (red, pink, white, magenta) over dark and marbled heart-shaped leaves; the hedges flower with pink サザンカ",
 3: "Planted with nodding hellebores (クリスマスローズ: white, dusky purple, pink, plum) and, every third clump, 日本水仙 (upright blue-green leaves, white flowers with yellow cups); the hedges flower with white and blush サザンカ",
 4: "Planted with low clipped camellia bushes (寒椿), dark glossy green with red and pink flowers; the hedges flower with red 寒椿",
}
# where a clump may stand: inside the rim by m, and round a tree clear of its trunk
OK = "const ok=(m,c)=>(x,z)=>Math.abs(x)<=A-m&&Math.abs(z)<=B-m&&(!tree||Math.hypot(x,z)>c);"
PLANTS = {
 1: "const wPlants=(P,r,A,B,hf,tree)=>{" + OK + "wViolas(P,r,A-.008,B-.008,hf,ok(.0135,.035))},WSHED=WVC,WBL={c:['#c81f3c'],n:3200};",
 2: "const wPlants=(P,r,A,B,hf,tree)=>{" + OK + r"""const FC=['#d81f48','#f27aa8','#fbf4f6','#b3246f'],
    lf=(c,x,y,z,a,s)=>{const g=ICO1.clone();g.scale(.0058*s,.0016,.0042*s);g.translate(.0042*s,0,0);g.rotateY(a);g.translate(x,y,z);P.put(c,g)};
  hexPts(r,A-.008,B-.008,.025,ok(.0135,.036),.15).forEach(([x,z])=>{const y=hf(x,z),col=FC[Math.floor(r()*FC.length)];
    for(let q=0;q<6;q++)lf(q%2?'#2b4632':'#5d7a63',x,y+.0016+q*.0003,z,q/6*TAU+r()*.5,.9+r()*.25);
    const nf=2+Math.floor(r()*3),a0=r()*TAU;for(let q=0;q<nf;q++){const a=a0+q/nf*TAU,tip=wStem(P,'#6a3a3e',.0007,.0006,x,y+.001,z,.011+r()*.004,Math.cos(a)*.003,Math.sin(a)*.003);
      P.put('#7a1834',puff(ICO0,.0013,1,tip.x,tip.y,tip.z));
      for(let k=0;k<5;k++){const g=ICO0.clone();g.scale(.0014,.0038,.0026);g.translate(0,.0036,0);g.rotateZ(-.4);g.rotateY(a+k/5*TAU);g.translate(tip.x,tip.y,tip.z);P.put(col,g)}}})},
  WSHED=['#d81f48','#f27aa8','#fbf4f6','#b3246f','#2b4632','#5d7a63','#6a3a3e','#7a1834'],WBL={c:['#ef7fa6','#f6a8c4'],n:3200};""",
 3: "const wPlants=(P,r,A,B,hf,tree)=>{" + OK + r"""const HC=[['#f4f0e2','#cfd27a'],['#8b4a70','#e6d67a'],['#e9b6c6','#d9d27a'],['#6a2d4b','#e0cf72']],
    lf=(c,x,y,z,a,s)=>{const g=ICO1.clone();g.scale(.0052*s,.0015,.0022*s);g.translate(.0048*s,0,0);g.rotateZ(.25);g.rotateY(a);g.translate(x,y,z);P.put(c,g)};
  hexPts(r,A-.008,B-.008,.026,ok(.0135,.036),.15).forEach(([x,z],i)=>{const y=hf(x,z);
    if(i%3===1){/* 日本水仙: upright strap leaves, one stem with three flowers turned outward */
      for(let q=0;q<6;q++){const a=q/6*TAU+r()*.4,H=.017+r()*.006,g=new THREE.BoxGeometry(.0024,H,.0007);g.translate(0,H/2,0);g.rotateX(.12+r()*.1);g.rotateY(-a);g.translate(x+Math.cos(a)*.0015,y-.001,z+Math.sin(a)*.0015);P.put('#5d8c6c',g)}
      const tip=wStem(P,'#5d8c6c',.0008,.0007,x,y-.001,z,.027+r()*.004,(r()-.5)*.002,(r()-.5)*.002),a0=r()*TAU;
      for(let k=0;k<3;k++){const a=a0+k/3*TAU,dir=new THREE.Vector3(Math.cos(a)*Math.sin(1.3),Math.cos(1.3),Math.sin(a)*Math.sin(1.3)),fp=wStem(P,'#5d8c6c',.0005,.0005,tip.x,tip.y,tip.z,-.002,Math.cos(a)*.0035,Math.sin(a)*.0035,4);
        bloom(P,'#fbf8ee','#f2b632',6,.0042,fp.x,fp.y,fp.z,dir,.45,.0019)}
      return}
    /* クリスマスローズ: a low ring of dark leaves, two or three flowers nodding outward on arching stems */
    for(let q=0;q<7;q++)lf(q%2?'#2f5638':'#3b6844',x,y+.0012+q*.0003,z,q/7*TAU+r()*.4,.9+r()*.2);
    const [col,eye]=HC[Math.floor(r()*HC.length)],nf=2+Math.floor(r()*2),a0=r()*TAU;
    for(let q=0;q<nf;q++){const a=a0+q/nf*TAU,el=1.75+r()*.3,tip=wStem(P,'#4d6b45',.0007,.0006,x,y+.001,z,.012+r()*.003,Math.cos(a)*.004,Math.sin(a)*.004);
      bloom(P,col,eye,5,.0052,tip.x,tip.y,tip.z,new THREE.Vector3(Math.cos(a)*Math.sin(el),Math.cos(el),Math.sin(a)*Math.sin(el)),.62,.0018)}})},
  WSHED=['#f4f0e2','#8b4a70','#e9b6c6','#6a2d4b','#cfd27a','#e6d67a','#d9d27a','#e0cf72','#2f5638','#3b6844','#4d6b45','#5d8c6c','#fbf8ee','#f2b632'],WBL={c:['#fbf6ee','#f4c9d6'],n:3200};""",
 4: "const ICO2=new THREE.IcosahedronGeometry(1,2),wPlants=(P,r,A,B,hf,tree)=>{" + OK + r"""const R0=Math.min(.016,(Math.min(A,B)-.004)/1.3),FL=['#c81f3c','#c81f3c','#e0577a'];
  hexPts(r,A-R0*1.1,B-R0*1.1,R0*1.7,ok(R0*1.3+.003,.035+R0*1.3),.12).forEach(([x,z])=>{const y=hf(x,z),S=[];
    for(let q=0;q<3;q++){const a=q/3*TAU+r(),o=q?R0*.35:0,rr=R0*(q?.75:1)*(.92+r()*.12);S.push([x+Math.cos(a)*o,y+rr*.3,z+Math.sin(a)*o,rr])}
    S.forEach(([cx,cy,cz,rr],q)=>P.put(q%2?'#2d5e35':'#264f2e',puff(ICO2,rr,.85,cx,cy,cz,r()*6)));
    /* the flowers on each bush's sides and shoulders, none hidden in a neighbour */
    S.forEach(([cx,cy,cz,rr])=>{for(let k=0;k<4;k++){const a=r()*TAU,el=.75+r()*.75,d=new THREE.Vector3(Math.cos(a)*Math.sin(el),Math.cos(el),Math.sin(a)*Math.sin(el)),p=new THREE.Vector3(cx+d.x*rr,cy+d.y*rr*.85,cz+d.z*rr);
      if(S.some(([bx,by,bz,br])=>((p.x-bx)/br)**2+((p.y-by)/(br*.85))**2+((p.z-bz)/br)**2<.98))continue;
      const n=new THREE.Vector3(d.x/rr,d.y/(rr*.85),d.z/rr).normalize();bloom(P,FL[Math.floor(r()*FL.length)],'#f2cf4a',6,.0046,p.x+n.x*.0004,p.y+n.y*.0004,p.z+n.z*.0004,n,.5,.0016)}})})},
  WSHED=['#c81f3c','#e0577a','#f2cf4a','#2d5e35','#264f2e'],WBL={c:['#c81f3c','#e0577a'],n:3200};""",
}

# ---- variant 1: bedWinter's viola clumps become wViolas (declared before it), shared with the planters; the same random sequence, so the sleeper beds are unchanged ----
VB_OLD = "const bedWinter=mkW('w_viola',({w,d,h,r,P})=>{const {kh,A,B}=wBox(P,r,w,d,h),hf=wSoil(r,A,B,kh,.0022,650);wField(P,'#5b3f2d',false,A,B,kh,hf,.0022);\n  const big=Math.min(A,B)>.1,"
VB_HEAD = "const bedWinter=mkW('w_viola',({w,d,h,r,P})=>{const {kh,A,B}=wBox(P,r,w,d,h),hf=wSoil(r,A,B,kh,.0022,650);wField(P,'#5b3f2d',false,A,B,kh,hf,.0022);\n"
VB_CLUMPS = "hexPts(r,A,B,sp,wIn(A,B,.011),.18).forEach("
VE_OLD = "bloom(P,col,eye,5,fr,fx,fy,fz,dir,.5,fr*.32)}});\n},['#f7cf2e','#fbf7ee','#5b3f9e','#f39a2b','#3d6b37','#4a7a3f']);"


def violas(t):
    """the text of bedWinter, from its head to its end, and what replaces it"""
    a = t.index(VB_OLD); b = t.index(VE_OLD, a) + len(VE_OLD)
    body = t[a + len(VB_HEAD):b - len(VE_OLD)]
    if body.count(VB_CLUMPS) != 1: sys.exit('anchor x%d: %s' % (body.count(VB_CLUMPS), VB_CLUMPS))
    new = ("/* [winterbloom] the violas, shared by the sleeper beds and the small planters: clumps on a jittered hex grid over the soil hf, in four drifts of colour; ok(x,z): where a clump may stand */\n"
           "const wViolas=(P,r,A,B,hf,ok)=>{" + body.replace(VB_CLUMPS, "hexPts(r,A,B,sp,ok,.18).forEach(").lstrip()
           + "bloom(P,col,eye,5,fr,fx,fy,fz,dir,.5,fr*.32)}})},WVC=['#f7cf2e','#fbf7ee','#5b3f9e','#f39a2b','#3d6b37','#4a7a3f'];\n"
           + VB_HEAD + "  wViolas(P,r,A,B,hf,wIn(A,B,.011))},WVC);")
    return t[a:b], new


# ---- the planters ----
ST_OLD = "const planter=(px,pz,w)=>{B(w,.04,.075,'#e3e1de',px,Y0,pz);B(w-.016,.022,.06,winter?'#eef2f5':SC.plg,px,Y0+.04,pz,{},false);if(!winter)for"
ST_NEW = "const planter=(px,pz,w)=>{if(winter){/* [winterbloom] a rim of four walls, winter flowers in its soil */g.add(bedT.wb(B,'#e3e1de',px,Y0,pz,w,.075,.04,.008,.0075,'box'));return}B(w,.04,.075,'#e3e1de',px,Y0,pz);B(w-.016,.022,.06,SC.plg,px,Y0+.04,pz,{},false);for"

PK_OLD = """const fb=[],fbox=(x,z,nx,nz)=>{const w=nx*.058+.03,d=nz*.058+.03;B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,winter?'#eef2f5':'#7a5a3e',x,GL+.036,z,{},false);let q=0;
          {const ex=(nx-1)*.029+.025,ez=(nz-1)*.029+.025;fb.push(ex>=ez?{p:[[x-ex,z],[x+ex,z]],y:GL+.039,w:2*ez,h:.037}:{p:[[x,z-ez],[x,z+ez]],y:GL+.039,w:2*ex,h:.037})};
          if(!winter)for("""
PK_NEW = """const fb=[],fbox=(x,z,nx,nz)=>{const w=nx*.058+.03,d=nz*.058+.03;if(winter){/* [winterbloom] replanted for the winter: a rim of four walls, winter flowers in its soil, no bushes */g.add(bedT.wb(B,PC.box,x,GL-.004,z,w,d,.04,.012,.012,'box'));return}
          B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,'#7a5a3e',x,GL+.036,z,{},false);let q=0;
          {const ex=(nx-1)*.029+.025,ez=(nz-1)*.029+.025;fb.push(ex>=ez?{p:[[x-ex,z],[x+ex,z]],y:GL+.039,w:2*ez,h:.037}:{p:[[x,z-ez],[x,z+ez]],y:GL+.039,w:2*ex,h:.037})};
          for("""
PH_OLD = "g.add(hedgeR(fb,winter?null:[PC.bush]));"
PH_NEW = "if(!winter)g.add(hedgeR(fb,[PC.bush]));"

TW_OLD = """const bed=(cx,cz,w,d,ry)=>{B(w,.05,d,'#d0c9bd',cx,.06,cz);B(w-.03,.052,d-.03,winter?'#eef2f6':'#7a5a40',cx,.06,cz,{},false);const hm=hedgeM(w-.08,.08,Math.min(.09,d-.05),true,'round');/* round bushes bulge ~12% past their nominal size: the soil is only a little wider than the hedge */hm.position.set(cx,.11,cz+(d>.15?d/2-.065:0));g.add(hm)};
        [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{bed(a*.7,b*.82,.42,.14);B(.13,.053,.5,'#d0c9bd',a*.86,.057,b*.5);B(.1,.043,.47,winter?'#eef2f6':'#7a5a40',a*.86,.069,b*.5,{},false)/* the side bed, butting onto the corner bed; its kerb and soil start a little lower than the paving's and the corner bed's, so no underside shares their plane */;const m=hedgeM(.4,.075,.085,true);m.position.set(a*.86,.11,b*.5);"""
TW_NEW = """/* [winterbloom] in winter each bed is a kerb of four walls round soil (wbRim, bare); its hedge stands in the soil (.091: 2.5 mm below its lowest clod) and flowers (wBlossom) */
        const bed=(cx,cz,w,d,ry)=>{if(winter)g.add(bedT.wb(B,'#d0c9bd',cx,.06,cz,w,d,.05,.015,.015,'soil'));else{B(w,.05,d,'#d0c9bd',cx,.06,cz);B(w-.03,.052,d-.03,'#7a5a40',cx,.06,cz,{},false)}const hm=hedgeM(w-.08,.08,Math.min(.09,d-.05),true,'round');/* round bushes bulge ~12% past their nominal size: the soil is only a little wider than the hedge */hm.position.set(cx,winter?.091:.11,cz+(d>.15?d/2-.065:0));if(winter)bedT.wbl(hm);g.add(hm)};
        [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{bed(a*.7,b*.82,.42,.14);if(winter)g.add(bedT.wb(B,'#d0c9bd',a*.86,.057,b*.5,.13,.5,.053,.015,.015,'soil'));else{B(.13,.053,.5,'#d0c9bd',a*.86,.057,b*.5);B(.1,.043,.47,'#7a5a40',a*.86,.069,b*.5,{},false)}/* the side bed, butting onto the corner bed; its kerb and soil start a little lower than the paving's and the corner bed's, so no underside shares their plane */;const m=hedgeM(.4,.075,.085,true);m.position.set(a*.86,winter?.091:.11,b*.5);if(winter)bedT.wbl(m);"""

HL_OLD = "const ptree=(px,pz,h=.42,sq=.2)=>{B(sq,.04,sq,kerb,px,.02,pz);B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false);const tm=treeM(crown,hash('hall'+px+pz)%997,h);if(tm){tm.position.set(px,.062,pz);g.add(tm)}};"
HL_NEW = "const ptree=(px,pz,h=.42,sq=.2)=>{if(winter)g.add(bedT.wb(B,kerb,px,.02,pz,sq,sq,.04,.02,.02,'tree'))/* [winterbloom] a kerb of four walls, the tree in its soil (.049: below the soil at the trunk), winter flowers round its foot */;else{B(sq,.04,sq,kerb,px,.02,pz);B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false)}const tm=treeM(crown,hash('hall'+px+pz)%997,h);if(tm){tm.position.set(px,winter?.049:.062,pz);g.add(tm)}};"


def reps(v):
    R = [(F_OLD, F_NEW.replace('__WHAT__', WHAT[v]).replace('__PLANTS__', PLANTS[v])),
         (ST_OLD, ST_NEW), (PK_OLD, PK_NEW), (PH_OLD, PH_NEW), (TW_OLD, TW_NEW), (HL_OLD, HL_NEW)]
    return R


def main(a):
    src = dst = None; var = 1; check = False; i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src: sys.exit('--src is required')
    if var not in WHAT: sys.exit('--variant must be 1, 2, 3 or 4')
    t = open(src, encoding='utf-8').read()
    R = reps(var)
    if var == 1:
        for o in (VB_OLD, VE_OLD):
            if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:90]))
        R.append(violas(t))
    bad = [(o[:90], t.count(o)) for o, _ in R if t.count(o) != 1]
    if bad:
        for o, c in bad: print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(R)); return
    if not dst: sys.exit('-o is required')
    rd, md = os.path.realpath(dst), os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep): sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    for o, n in R: t = t.replace(o, n)
    open(dst, 'w', encoding='utf-8').write(t); print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
