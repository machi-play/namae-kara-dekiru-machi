#!/usr/bin/env python3
"""winterhedge: 「冬の生垣」 -- winter looks for every hedge in the town (spring to autumn unchanged).

Where the hedges are (found in main, md5 f63e4ddd...):
  - the shared clipped hedge hedgeM / hedgeM0: rows of rounded blocks ('box') or overlapping round bushes ('round'). In winter hedgeM0 hands over
    to hedgeW. Used by the observation tower's corner and side beds (round, flowering), the heart plaza's band (bent along the heart: blocks on the
    sides, round bushes on the lobes), the castle's round shrubs at the walls, the zoo's green strips, the temple's low hedges, the new district's
    plaza, the city hall / hospital forecourt planters and car-park planters.
  - block hedges built box by box with plain colours (in winter painted plain white today): the park's ring of two-tier clipped blocks with its
    gap at the front and the clipped bushes in its three flower boxes, the library's hedges along the forecourt and across the front, the stadium
    plaza's four kerbed hedges.
  - houses and lots have no hedges.
Today in winter: hedgeW keeps the shared hedges a dark green with a patchy pale cushion inset on each block or bush top; the block hedges are plain
white boxes (the snow shader whitens their tops as well). Snow (applySnow / patchSnow / SNP, the top-down height map) never touches a vertex-coloured
material, so every winter hedge carries its own snow, as hedgeW's already does.

The fix: one winter dress for all of them. hwA(r) holds a hedge's parts and the helpers (paint, snow, the top height ys, a snow cushion cap, a snow
dome); HWX is the chosen look: the leaf colours and what each block (HWX.box) or bush (HWX.bush) gets. hedgeW builds the same shapes as before from
the same kind of own random sequence and dresses them; hedgeB(list) builds the block hedges in winter from their boxes (same places and sizes) in
one vertex-coloured mesh, finds which blocks are tops and which sides face a neighbour, and dresses them the same way. Every random draw is from the
hedge's own seeded stream: the town's random streams are untouched.
In winter the heart plaza's bent rows are first fitted to their runs (hwFit): hedgeM rounds a row's length up (at least 6 cm) and the bend
squashes whatever reaches past a run's end flat onto it, which with the snow caps made a coplanar pair. The plain-white winter colours of the block hedges go (winter now builds them
with hedgeB).

  --variant N  the look: 1 雪をかぶった常緑の生垣, 2 冬囲い (こも巻きと縄), 4 落葉した生垣 (ドウダンツツジ), 5 サザンカの生垣
               (3 雪吊り is not offered: see VARIANTS)
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into the main app's folder)

usage: python3 fix_winterhedge.py --variant 1 --src SRC -o DST   |   python3 fix_winterhedge.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'

OLD_HEDGEW = "  /* every winter hedge (hedgeM0 hands winter over to this): hedgeM0's blocks and bushes (the same shapes from the same kind of random sequence) kept a dark winter green, with a snow cap on each block or bush,\n     in one vertex-coloured mesh; after clipped evergreens in snowy formal gardens (兼六園, Japanese parks after snowfall, European box parterres), where snow lies only on the tops. SNW: the snow's pale blue-grey */\n  const SNW='#d3dbe6';\n  const HEDGEW=new Map(),hedgeW=(len,h,d,style)=>{len=Math.max(.06,Math.round(len*40)/40);const key=[len,h,d,style].join();\n    if(!HEDGEW.has(key)){const r=rng(Math.round(len*1000+h*77+d*31)+(style==='round'?11:0)),parts=[],G=['#3f7a34','#467f39','#3a7231','#4b863c'];\n      /* colour by height between y0 and y1, k0 (dark) to k1 (light) */\n      const paint=(geo,col,y0,y1,k0,k1)=>{geo.deleteAttribute('uv');geo.deleteAttribute('normal');const c=new THREE.Color(col),p=geo.attributes.position,ca=new Float32Array(p.count*3);\n        for(let i=0;i<p.count;i++){const t=Math.min(1,Math.max(0,(p.getY(i)-y0)/(y1-y0))),k=k0+(k1-k0)*t;ca[i*3]=Math.min(1,c.r*k);ca[i*3+1]=Math.min(1,c.g*k);ca[i*3+2]=Math.min(1,c.b*k)}\n        geo.setAttribute('color',new THREE.BufferAttribute(ca,3));parts.push(geo.index?geo.toNonIndexed():geo)};\n      const nz=(x,y,z)=>{const v=Math.sin(x*91.7+y*47.3+z*13.1)*43758.5453;return v-Math.floor(v)-.5};\n      /* snow: shaded by height, and patchy (about a quarter of its points let the green through) */\n      const GS=new THREE.Color('#62805a'),snow=(geo,y0,y1)=>{paint(geo,SNW,y0,y1,.8,1);const g2=parts[parts.length-1],p=g2.attributes.position,ca=g2.attributes.color,c=new THREE.Color();\n        for(let i=0;i<p.count;i++){const t=nz(p.getX(i)*1.7,p.getY(i)*.3,p.getZ(i)*2.3);if(t>.22){c.fromBufferAttribute(ca,i).lerp(GS,.6);ca.setXYZ(i,c.r,c.g,c.b)}}};\n      if(style==='round'){const n=Math.max(1,Math.round(len/(h*1.2)));\n        for(let q=0;q<n;q++){const rr=Math.min(h*.62,d*.62)*(.9+r()*.2),ax=len/n*.62,ay=rr*1.05,az=d*.58,cx=-len/2+(q+.5)*len/n,cy=rr*.95;\n          const b=new THREE.IcosahedronGeometry(1,2).scale(ax,ay,az).translate(cx,cy,0),P=b.attributes.position;\n          for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),e=nz(x,y,z)*.006;P.setXYZ(i,x+e,Math.max(0,y+e),z+e)}paint(b,G[q%G.length],0,h*1.4,.8,1.04);\n          /* the cap: the bush's crown down to ~55° from the top, thickest at the crown and thinning to its edge (still clear of the bush's .003 roughness) */\n          const TM=.8,c=new THREE.SphereGeometry(1,14,5,0,Math.PI*2,0,TM),C=c.attributes.position;\n          for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),f=1.06+.1*(1-Math.acos(Math.min(1,y))/TM)+nz(x+q,y,z)*.02;C.setXYZ(i,cx+x*ax*f,cy+y*ay*f,z*az*f)}\n          snow(c,cy+ay*.65,cy+ay*1.15)}}\n      else{const n=Math.max(1,Math.round(len/Math.max(.09,h*1.3))),sl=len/n,R=Math.min(.016,h*.25,d*.25);\n        for(let q=0;q<n;q++){const w=sl-.006,hh=h*(.96+r()*.06),b=new THREE.BoxGeometry(w,hh,d,5,4,4),P=b.attributes.position,hx=w/2-R,hy=hh/2-R,hz=d/2-R,cx=-len/2+(q+.5)*sl;\n          for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),ix=Math.max(-hx,Math.min(hx,x)),iy=Math.max(-hy,Math.min(hy,y)),iz=Math.max(-hz,Math.min(hz,z)),v=new THREE.Vector3(x-ix,y-iy,z-iz);\n            if(v.lengthSq()>1e-9)v.setLength(R);const e=nz(x+q,y,z)*.002;P.setXYZ(i,ix+v.x+e,iy+v.y+e*.6+hh/2,iz+v.z+e)}\n          b.translate(cx,0,0);paint(b,G[(q+Math.floor(r()*2))%G.length],0,h,.8,1.04);\n          /* the cap: a cushion on the flat top, leaving the rounded shoulders green; its base sits .006 into the block */\n          const cw=w-.012,cd=d-.016,c=new THREE.BoxGeometry(cw,1,cd,6,1,6),C=c.attributes.position;\n          for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),u=Math.max(Math.abs(x)/(cw/2),Math.abs(z)/(cd/2));\n            C.setXYZ(i,cx+x,y>0?hh-.004+.016*(.3+.7*(1-u**4))+nz(x+q,1,z)*.003:hh-.006,z)}\n          snow(c,hh-.006,hh+.012)}}\n      const geo=BGU.mergeGeometries(parts);geo.computeVertexNormals();HEDGEW.set(key,geo)}\n    const m=new THREE.Mesh(HEDGEW.get(key),mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.9}));m.castShadow=m.receiveShadow=true;return m};\n"

# the shared kit (every variant): parts and helpers, hedgeW and hedgeB; @@V@@ is replaced by the variant's comment and its HWX
KIT = r"""  /* every winter hedge, dressed alike (案 winterhedge): the shared clipped hedges and bushes (hedgeM0 hands winter over to hedgeW: the same shapes from the same kind of own random sequence)
     and the block hedges built box by box (the park's ring and the clipped bushes in its flower boxes, the library's, the stadium plaza's: hedgeB), each in one vertex-coloured mesh with its own snow
     (the snow shader leaves vertex-coloured materials alone). @@V@@
     hwA(r): a hedge's parts (r its own random sequence) and the helpers that add to them. paint: colour by height between y0 and y1, k0 (dark) to k1 (light), each point varied by up to ±j;
     snow: SNW (the snow's pale blue-grey) shaded by height, the points above pat in the noise letting the leaves (HWX.show) through; ys(b,x,z): the height of block b's top at x,z (over its rounded shoulders, radius b.R);
     cap(b,T,o,pat): a cushion of snow up to T thick over block b's top, its base 4 mm into the block; over a free side (b.f: -x,+x,-z,+z) it thins to the edge and reaches o past it (o<0: stops short),
     over a side against a neighbouring block it stops 4 mm short at full depth (clear of the next block's cap where a bent hedge closes up its gaps), so no two caps or a cap and a block share a face; dome(b,TM,th,pat): a bush b's snow from its crown down to TM rad, th thick at the crown */
  const SNW='#d3dbe6';
  const hwA=r=>{const parts=[],nz=(x,y,z)=>{const v=Math.sin(x*91.7+y*47.3+z*13.1)*43758.5453;return v-Math.floor(v)-.5};
    const paint=(geo,col,y0,y1,k0,k1,j=0)=>{geo.deleteAttribute('uv');geo.deleteAttribute('normal');const c=new THREE.Color(col),p=geo.attributes.position,ca=new Float32Array(p.count*3);
      for(let i=0;i<p.count;i++){const t=Math.min(1,Math.max(0,(p.getY(i)-y0)/(y1-y0))),k=(k0+(k1-k0)*t)*(1+2*j*nz(p.getX(i)*3.1,p.getY(i)*5.3,p.getZ(i)*2.9));ca[i*3]=Math.min(1,c.r*k);ca[i*3+1]=Math.min(1,c.g*k);ca[i*3+2]=Math.min(1,c.b*k)}
      geo.setAttribute('color',new THREE.BufferAttribute(ca,3));parts.push(geo.index?geo.toNonIndexed():geo)};
    const GS=new THREE.Color(HWX.show),snow=(geo,y0,y1,pat)=>{paint(geo,SNW,y0,y1,.8,1);const g2=parts[parts.length-1],p=g2.attributes.position,ca=g2.attributes.color,c=new THREE.Color();
      for(let i=0;i<p.count;i++){const t=nz(p.getX(i)*1.7,p.getY(i)*.3,p.getZ(i)*2.3);if(t>pat){c.fromBufferAttribute(ca,i).lerp(GS,.6);ca.setXYZ(i,c.r,c.g,c.b)}}};
    const ys=(b,x,z)=>{const dx=Math.max(0,Math.abs(x-b.x)-(b.w/2-b.R)),dz=Math.max(0,Math.abs(z-b.z)-(b.d/2-b.R)),e=Math.min(b.R,Math.hypot(dx,dz));return b.y+b.h-b.R+Math.sqrt(b.R*b.R-e*e)};
    const cap=(b,T,o,pat)=>{const n=b.R?8:6,h=n/2,c=new THREE.BoxGeometry(1,1,1,n,1,n),C=c.attributes.position,
        m=(s,lo,hi,hw,o)=>{const k=Math.round(Math.abs(s)*n),f=s<0?lo:hi,a=!f?k/h*(hw-.004):o>0?(k<h?k/(h-1)*hw:hw+o):k/h*(hw+o);return [s<0?-a:a,f?Math.min(1,k/(o>0?h-1:h)):0,f&&o>0&&k===h?1:0]};
      for(let i=0;i<C.count;i++){const [x,vx,rx]=m(C.getX(i),b.f[0],b.f[1],b.w/2,o),[z,vz,rz]=m(C.getZ(i),b.f[2],b.f[3],b.d/2,o),v=Math.max(vx,vz),rim=Math.max(rx,rz),
          y0=ys(b,b.x+Math.max(-b.w/2,Math.min(b.w/2,x)),b.z+Math.max(-b.d/2,Math.min(b.d/2,z)));
        C.setXYZ(i,b.x+x,C.getY(i)>0?y0+T*(.45+.55*(1-v**4))+nz(x+b.q,1,z)*.003*(1-v)-rim*.004:y0-.004-rim*.002,b.z+z)}
      const I=c.index.array,g3=c.groups[3];c.setIndex([...I.slice(0,g3.start),...I.slice(g3.start+g3.count)]);c.clearGroups();/* no underside: it lies inside the block */
      snow(c,b.y+b.h-.01,b.y+b.h+T,pat)};
    const dome=(b,TM,th,pat)=>{const c=new THREE.SphereGeometry(1,14,5,0,Math.PI*2,0,TM),C=c.attributes.position;
      for(let i=0;i<C.count;i++){const x=C.getX(i),y=C.getY(i),z=C.getZ(i),f=1.06+th*(1-Math.acos(Math.min(1,y))/TM)+nz(x+b.q,y,z)*.02;C.setXYZ(i,b.x+x*b.ax*f,b.y+y*b.ay*f,b.z+z*b.az*f)}
      snow(c,b.y+b.ay*Math.cos(TM),b.y+b.ay*(1.06+th),pat)};
    return {r,parts,nz,paint,snow,ys,cap,dome}};
  /* a winter hedge row bent along a run (the heart's band) is first fitted to the run's length: hedgeM rounds a row's length (at least 6 cm), and the bend would squash what reaches past the run's ends flat onto the end */
  const hwFit=(geo,L)=>{const g=geo.clone();g.computeBoundingBox();const w=g.boundingBox.max.x-g.boundingBox.min.x;return w>L?g.scale(L/w,1,1):g};
@@HWX@@
  const HEDGEW=new Map(),hedgeW=(len,h,d,style)=>{len=Math.max(.06,Math.round(len*40)/40);const key=[len,h,d,style].join();
    if(!HEDGEW.has(key)){const r=rng(Math.round(len*1000+h*77+d*31)+(style==='round'?11:0)),A=hwA(r),G=HWX.G,[k0,k1,j]=HWX.k;
      if(style==='round'){const n=Math.max(1,Math.round(len/(h*1.2)));
        for(let q=0;q<n;q++){const rr=Math.min(h*.62,d*.62)*(.9+r()*.2),ax=len/n*.62,ay=rr*1.05,az=d*.58,cx=-len/2+(q+.5)*len/n,cy=rr*.95;
          const b=new THREE.IcosahedronGeometry(1,2).scale(ax,ay,az).translate(cx,cy,0),P=b.attributes.position;
          for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),e=A.nz(x,y,z)*.006;P.setXYZ(i,x+e,Math.max(0,y+e),z+e)}A.paint(b,G[q%G.length],0,h*1.4,k0,k1,j);
          HWX.bush(A,{x:cx,y:cy,z:0,ax,ay,az,q})}}
      else{const n=Math.max(1,Math.round(len/Math.max(.09,h*1.3))),sl=len/n,R=Math.min(.016,h*.25,d*.25);
        for(let q=0;q<n;q++){const w=sl-.006,hh=h*(.96+r()*.06),b=new THREE.BoxGeometry(w,hh,d,5,4,4),P=b.attributes.position,hx=w/2-R,hy=hh/2-R,hz=d/2-R,cx=-len/2+(q+.5)*sl;
          for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),ix=Math.max(-hx,Math.min(hx,x)),iy=Math.max(-hy,Math.min(hy,y)),iz=Math.max(-hz,Math.min(hz,z)),v=new THREE.Vector3(x-ix,y-iy,z-iz);
            if(v.lengthSq()>1e-9)v.setLength(R);const e=A.nz(x+q,y,z)*.002;P.setXYZ(i,ix+v.x+e,iy+v.y+e*.6+hh/2,iz+v.z+e)}
          b.translate(cx,0,0);A.paint(b,G[(q+Math.floor(r()*2))%G.length],0,h,k0,k1,j);HWX.box(A,{x:cx,y:0,z:0,w,h:hh,d,R,q,top:1,f:[q===0,q===n-1,1,1]})}}
      const geo=BGU.mergeGeometries(A.parts);geo.computeVertexNormals();HEDGEW.set(key,geo)}
    const m=new THREE.Mesh(HEDGEW.get(key),mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.9}));m.castShadow=m.receiveShadow=true;return m};
  /* the block hedges in winter: L lists the boxes [x,y(base),z,w,h,d,tone] in the parent's frame. A block is a top when no block stands on it; a side is free unless a block of the same
     height range lies within 12 mm beside it. Roughness .8 (not a leafy .85/.9): like the plain blocks it replaces, it is not one of the plants the reveal grows */
  const hedgeB=L=>{const A=hwA(rng(L.reduce((s,b)=>s+Math.round(b[0]*1e3+b[2]*700+b[4]*3e3),7)>>>0)),G=HWX.G,[k0,k1,j]=HWX.k,
      bs=L.map(([x,y,z,w,h,d,t],q)=>({x,y,z,w,h,d,t,q,R:0})),
      nb=(b,ax,s)=>bs.some(o=>o!==b&&o.y<b.y+b.h&&b.y<o.y+o.h&&(ax?Math.abs(o.z-b.z)<(o.d+b.d)/2-.001&&Math.abs(s*(o.x-b.x)-(o.w+b.w)/2)<.012:Math.abs(o.x-b.x)<(o.w+b.w)/2-.001&&Math.abs(s*(o.z-b.z)-(o.d+b.d)/2)<.012));
    bs.forEach(b=>{b.top=!bs.some(o=>o.y>b.y&&Math.abs(o.x-b.x)<.005&&Math.abs(o.z-b.z)<.005);b.f=[!nb(b,1,-1),!nb(b,1,1),!nb(b,0,-1),!nb(b,0,1)]});
    bs.forEach(b=>{A.paint(new THREE.BoxGeometry(b.w,b.h,b.d).translate(b.x,b.y+b.h/2,b.z),G[b.t%G.length],b.y,b.y+b.h,k0,k1,j);HWX.box(A,b)});
    const geo=BGU.mergeGeometries(A.parts);geo.computeVertexNormals();const m=new THREE.Mesh(geo,mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.8}));m.castShadow=m.receiveShadow=true;return m};
"""

# HWX per variant: G the leaf (or wrap / twig) colours, k [k0,k1,j] for paint, show what patchy snow lets through, box(A,b) and bush(A,b) what a block / a bush gets
VARIANTS = {
 1: ("雪をかぶった常緑の生垣. HWX (look 1, after snow on clipped box and イヌツゲ hedges): the leaves a deep winter green; on each block a soft rounded cushion of snow that covers the top and the shoulders "
     "and hangs 4 mm over the free sides; on each bush a dome down to ~55° from the crown",
     r"""  const HWX={G:['#2e6a2f','#33702f','#2a6129','#387634'],k:[.78,1.06,.04],show:'#4f6e4a',
    box:(A,b)=>{if(b.top)A.cap(b,.017,.004,.32)},bush:(A,b)=>A.dome(b,.95,.12,.32)};"""),
 2: ("冬囲い. HWX (look 2, after the 冬囲い of Sapporo and Tohoku gardens): each block wrapped in straw (こも) and bound by two ropes that run round its free sides (ending inside the block "
     "against a neighbour), a thin cushion of snow on the straw top; each bush wrapped in straw, a rope round its shoulder and the straw tied off in a knot at the crown, a little snow on the crown",
     r"""  const HWX={G:['#c8a866','#bea05c','#d0b273','#c3a462'],k:[.82,1.04,.06],show:'#a58a55',
    box:(A,b)=>{[.3,.72].forEach(t=>{const y=b.y+b.h*t,n=b.R?2:1,g=new THREE.BoxGeometry(1,.0045,1,n,1,n),P=g.attributes.position,e=f=>f?.0045:-.007;
        for(let i=0;i<P.count;i++){let x=P.getX(i)*2,z=P.getZ(i)*2;const fx=x<0?b.f[0]:b.f[1],fz=z<0?b.f[2]:b.f[3];x*=b.w/2+e(fx);z*=b.d/2+e(fz);
          if(b.R&&fx&&fz){const cx=b.w/2-b.R,cz=b.d/2-b.R,ix=Math.max(-cx,Math.min(cx,x)),iz=Math.max(-cz,Math.min(cz,z)),v=Math.hypot(x-ix,z-iz);if(v>1e-9){const s=(b.R+.0045)/v;x=ix+(x-ix)*s;z=iz+(z-iz)*s}}
          P.setXYZ(i,b.x+x,y+P.getY(i),b.z+z)}A.paint(g,'#6a4a2e',y-.003,y+.003,.9,1)});
      if(b.top)A.cap(b,.008,-.004,.2)},
    bush:(A,b)=>{const y=b.ay*.68,k=t=>Math.sqrt(1-(t/b.ay)**2)*1.06,g=new THREE.CylinderGeometry(k(y+.0025),k(y-.0025),.005,14,1,true).scale(b.ax,1,b.az).translate(b.x,b.y+y,b.z);A.paint(g,'#6a4a2e',0,1,.95,.95);
      const kh=b.ay*.5;A.paint(new THREE.ConeGeometry(Math.min(b.ax,b.az)*.28,kh,6,1,true).translate(b.x,b.y+b.ay*.8+kh/2,b.z),'#b3924f',b.y+b.ay*.8,b.y+b.ay*1.3,.85,1.05);A.dome(b,.45,.06,.2)}};"""),
 4: ("落葉した生垣. HWX (look 4, after clipped ドウダンツツジ hedges in winter): the leaves gone, a dense grey-brown mass of fine twigs with twig tips standing out of the top and the sides, and a little snow caught "
     "in it in small lumps; the same on each bush's crown",
     r"""  const HWX={G:['#6c5446','#61493b','#76604f','#67503f'],k:[.66,1.04,.16],show:'#6a5446',
    twig:(A,x,y,z,nx=0,nz=0)=>{const h=.01+A.r()*.012,g=new THREE.ConeGeometry(.0024,h,3,1,true).rotateY(A.r()*2).translate(0,h/2-.003,0).rotateX(A.r()*.3-.15);if(nx||nz)g.rotateZ(-nx*1.2).rotateX(nz*1.2);A.paint(g.translate(x,y,z),'#55392c',y-h,y+h,.9,1.15)},
    lump:(A,x,y,z,s)=>A.snow(new THREE.IcosahedronGeometry(1,0).scale(s*(1+A.r()*.6),.0052,s*(1+A.r()*.6)).rotateY(A.r()*3).rotateX(A.r()*.3-.15).rotateZ(A.r()*.3-.15).translate(x,y+.001,z),y-.004,y+.006,.3),
    box:(A,b)=>{if(!b.top)return;const r=A.r,ex=b.w/2-b.R-.012,ez=b.d/2-b.R-.012;
      for(let q=Math.max(3,Math.round(b.w*b.d*1100));q--;){const x=b.x+(r()-.5)*(b.w-.03),z=b.z+(r()-.5)*(b.d-.012);HWX.twig(A,x,A.ys(b,x,z),z)}
      const m=Math.max(1,Math.floor(2*ex/.03));/* one lump to each 3 cm along the top, so no two overlap */for(let q=0;q<m;q++){const x=b.x-Math.max(0,ex)+(q+.5)*2*Math.max(0,ex)/m+(r()-.5)*.002,z=b.z+(r()-.5)*2*Math.max(0,ez);HWX.lump(A,x,A.ys(b,x,z),z,.009)}
      /* twig tips out of the free sides too, leaning out */[[0,-1],[0,1],[1,-1],[1,1]].forEach(([az,s])=>{if(!b.f[az*2+(s>0)])return;const l=(az?b.w-.03:b.d-.02);for(let q=Math.round(l*40);q-->0;){const u=(r()-.5)*l,y=b.y+b.h*(.3+r()*.5);
        if(az)HWX.twig(A,b.x+u,y,b.z+s*(b.d/2-.003),0,s);else HWX.twig(A,b.x+s*(b.w/2-.003),y,b.z+u,s,0)}})},
    bush:(A,b)=>{const r=A.r,at=(u,v)=>{const s=Math.sin(u);return [b.x+s*Math.cos(v)*b.ax,b.y+Math.cos(u)*b.ay,b.z+s*Math.sin(v)*b.az]};
      for(let q=0;q<6;q++){const [x,y,z]=at(r()*.8,r()*6.28);HWX.twig(A,x,y,z)}
      for(let q=0;q<2;q++){const [x,y,z]=at(.15+r()*.15,q*Math.PI+r()*.5);HWX.lump(A,x,y,z,Math.min(b.ax,b.az)*.22)}}};"""),
 5: ("サザンカの生垣. HWX (look 5, after サザンカ and 寒椿 hedges flowering in a Japanese winter): the leaves a dark glossy green, red and pink five-petalled flowers open on the free sides, "
     "a light cushion of snow on the top; on each bush flowers round its sides under a light snow dome",
     r"""  const HWX={G:['#234f2a','#27562e','#204829','#2b5b31'],k:[.74,1.1,.09],show:'#3f5f42',
    flower:(A,x,y,z,nx,ny,nz)=>{const n=new THREE.Vector3(nx,ny,nz).normalize(),c=A.r()<.6?'#c81f3c':'#e8648c';
      A.paint(new THREE.ConeGeometry(.0085,.004,5,1,true).rotateX(Math.PI/2).rotateZ(A.r()*1.3).lookAt(n).translate(x+n.x*.0012,y+n.y*.0012,z+n.z*.0012),c,0,1,.95,1.05);/* five petals as a low open five-sided cone, its rim 0.8 mm in the leaves */
      A.paint(new THREE.TetrahedronGeometry(.0024).rotateZ(A.r()*2).lookAt(n).translate(x+n.x*.0034,y+n.y*.0034,z+n.z*.0034),'#f2cf4a',0,1,1,1)},
    box:(A,b)=>{const r=A.r,y0=b.y+Math.max(b.R,.011),y1=b.y+b.h-Math.max(b.R,.013),S=[[0,-1],[0,1],[1,-1],[1,1]].filter(([az,s])=>b.f[az*2+(s>0)]);/* az 0: the -x/+x sides (along z), 1: the -z/+z sides (along x) */
      if(y1>y0)S.forEach(([az,s])=>{const l=(az?b.w-.03:b.d-.024),c=Math.max(1,Math.floor(l/.022));/* one flower to each slot of 2.2 cm or more along the side, so no two overlap */for(let q=0;q<c;q++){const u=-l/2+(q+.5)*l/c+(r()-.5)*.003,y=y0+r()*(y1-y0);
        if(az)HWX.flower(A,b.x+u,y,b.z+s*b.d/2,0,0,s);else HWX.flower(A,b.x+s*b.w/2,y,b.z+u,s,0,0)}});
      if(b.top)A.cap(b,.009,-.004,.3)},
    bush:(A,b)=>{const r=A.r;for(let q=0;q<5;q++){const u=1.05+r()*.95,v=q*1.2566+r()*.4,s=Math.sin(u),x=s*Math.cos(v),y=Math.cos(u),z=s*Math.sin(v);
        HWX.flower(A,b.x+x*b.ax,b.y+y*b.ay,b.z+z*b.az,x/b.ax,y/b.ay,z/b.az)}A.dome(b,.6,.07,.3)}};"""),
}

REPS_ALL = [
    # the shared winter hedge and the kit: replaced as a whole
    ('OLD_HEDGEW', None),
    # heart plaza: in winter the bent rows are fitted to their runs first
    ("const m=new THREE.Mesh(bend(hm.geometry.clone(),sub,.158),hm.material);",
     "const m=new THREE.Mesh(bend(winter?hwFit(hm.geometry,sl):hm.geometry.clone(),sub,.158),hm.material);"),
    # park: the block hedge's winter white goes (winter builds it with hedgeB)
    ("hedge:winter?'#e4ebe6':'#5ea245',hedge2:winter?'#d9e2dc':'#559b40',hedge3:winter?'#dfe6e1':'#5a9f43',",
     "hedge:'#5ea245',hedge2:'#559b40',hedge3:'#5a9f43',"),
    ("bush:winter?'#e9efe9':'#5d993d'", "bush:'#5d993d'"),
    # park: the ring's blocks are listed, then built plain (spring to autumn, as before) or with hedgeB (winter)
    ("{const tones=[[],[],[]],blk=(x,y,z,w,h,d,t)=>tones[t].push(new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z));",
     "{const bl=[],blk=(x,y,z,w,h,d,t)=>bl.push([x,y,z,w,h,d,t]);"),
    ("[PC.hedge,PC.hedge2,PC.hedge3].forEach((c,t)=>add(BGU.mergeGeometries(tones[t]),c,0,0,0))}",
     "if(winter)g.add(hedgeB(bl));else{const tones=[[],[],[]];bl.forEach(([x,y,z,w,h,d,t])=>tones[t].push(new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z)));[PC.hedge,PC.hedge2,PC.hedge3].forEach((c,t)=>add(BGU.mergeGeometries(tones[t]),c,0,0,0))}}"),
    # park: the clipped bushes in the flower boxes, in winter one hedgeB for all three boxes (based 3 mm up in the soil, so no underside lies in the soil's)
    ("const fbox=(x,z,nx,nz)=>{", "const fb=[],fbox=(x,z,nx,nz)=>{"),
    ("B(.05,.04,.05,PC.bush,px,GL+.036,pz,{},false);",
     "if(winter)fb.push([px,GL+.039,pz,.05,.037,.05,q]);else B(.05,.04,.05,PC.bush,px,GL+.036,pz,{},false);"),
    ("fbox(-.685,.12,3,2);fbox(.155,.52,3,2);fbox(.62,.28,3,2);",
     "fbox(-.685,.12,3,2);fbox(.155,.52,3,2);fbox(.62,.28,3,2);if(winter)g.add(hedgeB(fb));"),
    # library: the blocks and the two low front hedges, in winter one hedgeB
    ("hedge=winter?'#e4ebe6':'#56a63c',hedge2=winter?'#d9e2dc':'#4fa03b';", "hedge='#56a63c',hedge2='#4fa03b';"),
    ("const hb=(x,z,w,h,d,i)=>B(w,h,d,i%2?hedge:hedge2,x,.04,z);",
     "const hl=[],hb=(x,z,w,h,d,i)=>winter?hl.push([x,.04,z,w,h,d,i]):B(w,h,d,i%2?hedge:hedge2,x,.04,z);"),
    ("B(.36,.05,.08,hedge,-.34,.04,.87);B(.452,.05,.08,hedge,.468,.04,.87);",
     "hb(-.34,.87,.36,.05,.08,1);hb(.468,.87,.452,.05,.08,1);if(winter)g.add(hedgeB(hl));"),
    # stadium plaza: each kerbed hedge
    ("B(w-.012,.05,d-.012,winter?'#eef2f5':SC.hedge,px,Y0+.016,pz)",
     "if(winter)g.add(hedgeB([[px,Y0+.016,pz,w-.012,.05,d-.012,0]]));else B(w-.012,.05,d-.012,SC.hedge,px,Y0+.016,pz)"),
]


def kit_js(v):
    c, h = VARIANTS[v]
    return KIT.replace('@@V@@', c).replace('@@HWX@@', h)


def reps(v):
    return [(OLD_HEDGEW, kit_js(v)) if o == 'OLD_HEDGEW' else (o, n) for o, n in REPS_ALL]


def main(a):
    src = dst = None
    check = False
    v = 1
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant':
            v = int(a[i + 1])
            if v not in VARIANTS: sys.exit('--variant: one of ' + ', '.join(map(str, VARIANTS)) + ' (3 雪吊り is not offered)')
            i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    t0 = open(src, encoding='utf-8').read()
    t, bad = t0, []
    for o, n in reps(v):
        c = t.count(o)
        if c != 1:
            bad.append((c, o))
            continue
        t = t.replace(o, n)
    if bad:
        for c, o in bad:
            print('anchor x%d: %s' % (c, o[:90]))
        sys.exit(1)
    if check:
        print('check ok: %d anchors, each exactly once' % len(REPS_ALL))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    md = os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', v)


if __name__ == '__main__':
    main(sys.argv[1:])
