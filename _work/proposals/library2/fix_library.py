#!/usr/bin/env python3
"""図書館の前庭の見直し（名前からできるまち）— proposal patch for the library landmark.

User feedback: 「図書館の2×1の花壇がそこまで図書館に会っていないかも … 図書館は少しシンプルな方が良いけど、何があるのか分からないのは嫌」
  -> the three free-standing 2:1 sleeper beds out on the forecourt go in every variant; each variant puts one coherent idea in their place
     and takes out a few small props, while the sign with the book mark, the glass reading room and something that says "books" stay.

Variants (window-free: each one is a plain edit of the library branch; no variant draws a number from the town's random stream,
so the layout and everything outside the library are unchanged):
  0  現在（本番のまま）
  1  木陰の丸ベンチ          one shade tree in a round pit with a timber ring bench (and a reader on it)
  2  入口わきの二段プランター  one tiered sleeper planter beside the entrance steps (the planter the user liked), scaled to the building
  3  建物ぎわの植え込み＋広場  a ground-level strip of clipped azaleas along the glass front; the forecourt becomes one open plaza
  4  返却ポストと駐輪場       a book-return post by the door and a small roofed bicycle stand by the side hedge
  5  本の背表紙ベンチ         a bench of giant upright books in place of the book sculpture and the two benches

Usage:
  python3 fix_library.py --variant N -o OUT [SRC]   write SRC (default: the app's index.html) with variant N applied to OUT
  python3 fix_library.py --check [SRC]              check that every anchor of every variant occurs exactly once in SRC; writes nothing
Nothing is written unless every anchor of the chosen variant is found exactly once.
"""
import sys

MAIN = '/home/user/name-town/index.html'
LIB_START = "      else if(k==='library'){"
LIB_END = "      else if(k==='newtown'){"

# ---------------------------------------------------------------------------------------------------------------------------
# anchors in the library branch (each occurs exactly once in the whole app)
A_PLANT = ("tulips(-.4,FZ+.05,.4,.07);tulips(.38,FZ+.05,.24,.07);/* the free-standing beds out on the forecourt stand out: the featured sleeper bed */"
           "[[-.3,.7,.26,.1],[.4,.64,.26,.1],[.7,.495,.16,.13]].forEach(([x,z,w,d])=>{const m=(winter?bedT:bedT.cascade)(w,d,'box',.06);m.position.set(x,.045,z);g.add(m)});")
A_BENCH = "bench(-.34,.42);bench(-.02,.36);"
A_BENCHDEF = "        const bench=(x,z)=>{B(.26,.018,.08,'#a46a40',x,.09,z);[-1,1].forEach(e=>B(.014,.047,.05,'#5d646e',x+e*.1,.045,z,{},false))};bench(-.34,.42);bench(-.02,.36);\n"
A_LAMP = "glamp(-.52,.6);glamp(.26,.5);"
A_TREES = "ptree(-.75,.52,.42,.17);ptree(.77,.62,.4,.16);ptree(-.87,-.3,.44,.13);ptree(.86,-.56,.4,.12);"
A_BOOK = ("        /* the open-book sculpture on a hexagonal stone plinth */\n"
          "        {const bk=new THREE.Group();bk.position.set(.48,.045,.22);bk.rotation.y=-.35;bk.scale.setScalar(1.35);g.add(bk);const pl=new THREE.Mesh(new THREE.CylinderGeometry(.13,.14,.04,6),mat('#d3d7de'));pl.position.y=.02;pl.castShadow=true;pl.receiveShadow=true;bk.add(pl);\n"
          "          [-1,1].forEach(e=>{const cv=new THREE.Mesh(new THREE.BoxGeometry(.12,.008,.17),mat(blu));cv.position.set(e*.062,.07,0);cv.rotation.z=e*.35;cv.castShadow=true;bk.add(cv);for(let q=0;q<3;q++){const pg=new THREE.Mesh(new THREE.BoxGeometry(.11-q*.006,.006,.16),mat('#ffffff',E('#ffffff',.5)));pg.position.set(e*(.058-q*.003),.079+q*.007,0);pg.rotation.z=e*(.35-q*.08);pg.receiveShadow=true;bk.add(pg)}});\n"
          "          const sp=new THREE.Mesh(new THREE.BoxGeometry(.02,.03,.17),mat(blu));sp.position.y=.058;bk.add(sp)}\n")

# a small merger for the many-part props (bicycles, the book bench): one mesh per colour, as the app's sleeper beds do
MERGE = ("const MP=()=>{const P=new Map();return {put(c,geo){let q=geo.index?geo.toNonIndexed():geo;Object.keys(q.attributes).forEach(a=>{if(a!=='position'&&a!=='normal')q.deleteAttribute(a)});"
         "if(!q.attributes.normal)q.computeVertexNormals();if(!P.has(c))P.set(c,[]);P.get(c).push(q)},"
         "done(o={}){const out=[];P.forEach((a,c)=>out.push(add(BGU.mergeGeometries(a),c,0,0,0,o[c]||{})));return out}}};"
         "const rodG=(a,b,r,n=5)=>{const A=new THREE.Vector3(...a),Bv=new THREE.Vector3(...b),L=A.distanceTo(Bv),q=new THREE.CylinderGeometry(r,r,L,n);"
         "q.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize()));return q.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)};")

# a person seated on a seat whose top is at sy above the paving (top .047): the app's sitter, its shins reaching the paving
SIT = "const sitOn=(px,sy,pz,col,ry=0,sc=.8)=>{const p=sitter(px,sy-.047+.012*sc,pz,col,sc,ry);p.position.y=sy;return p};"

V1 = ("tulips(-.4,FZ+.05,.4,.07);tulips(.38,FZ+.05,.24,.07);\n"
      "        /* 木陰の丸ベンチ: in place of the three sleeper beds, one shade tree (a zelkova, as in many town-library forecourts) in a round pit with a timber ring bench round it,\n"
      "           the forecourt's one place to sit and read outside: an octagonal stone base, a timber seat ring overhanging it, ground cover in the pit, a reader on the street side */\n"
      "        {const PX=-.4,PZ=.46,sb='#ddd6ca',RG=(ri,ro,y0,y1)=>new THREE.LatheGeometry([[ri,y0],[ro,y0],[ro,y1],[ri,y1],[ri,y0]].map(([a,b])=>new THREE.Vector2(a,b)),8,Math.PI/8);\n"
      "          add(RG(.136,.2,.047,.092),sb,PX,0,PZ,E(sb,.1));add(RG(.128,.214,.092,.108),'#b07a4c',PX,0,PZ);CY(.134,.134,.034,8,'#4f7f3c',PX,.047,PZ,{},false).rotation.y=Math.PI/8;\n"
      "          const zc=T.season==='秋'?'#e3a23c':T.season==='春'?'#9fd26c':'#4f9a3e',tm=treeM(zc,300,.66);if(tm){tm.position.set(PX,.079,PZ);g.add(tm)}\n"
      "          " + SIT + "sitOn(PX+.02,.108,PZ+.171,'#e2683c')}")

V2 = ("/* 入口わきの二段の枕木プランター: in place of the three scattered beds and the two tulip boxes, one stepped sleeper planter beside the entrance steps, sized to the front:\n"
      "           the outer half one sleeper higher with upright flowers, the half by the door low, its flowers spilling toward the steps */\n"
      "        {const m=bedT.tiered(.44,.17,'box',.07);m.position.set(-.41,.045,.03);g.add(m)}")

V3 = ("/* 建物ぎわの植え込み: in place of the tulip boxes and the three sleeper beds, a ground-level strip of clipped azaleas in a low granite edging along the glass front,\n"
      "           both sides of the entrance; the forecourt in front stays one open plaza */\n"
      "        [[-.435,.49],[.478,.476]].forEach(([x,w])=>{const m=bedT.azalea(w,.09,'box',.055);m.position.set(x,.047,-.015);g.add(m)});")

V4 = ("tulips(-.4,FZ+.05,.4,.07);\n"
      "        " + MERGE + "\n"
      "        /* 返却ポスト: a book-return post by the door, where the right tulip box was: a blue box on a steel plate, a lid, a slot and a white label (book mark, 返却ポスト) */\n"
      "        {const PX=.36,PZ=.005,bc='#3f74b8';B(.112,.012,.082,'#8d939b',PX,.047,PZ);B(.1,.13,.07,bc,PX,.059,PZ,E(bc,.12));B(.108,.012,.078,'#2f5c98',PX,.189,PZ,E('#2f5c98',.1));\n"
      "          B(.062,.008,.006,'#1c2430',PX,.152,PZ+.037,{},false);\n"
      "          const c=document.createElement('canvas');c.width=256;c.height=128;const t=c.getContext('2d');t.fillStyle=blu;t.fillRect(0,0,108,128);bookIcon(t,54,64,36);\n"
      "          t.fillStyle='#ffffff';t.fillRect(108,0,148,128);t.fillStyle='#1f4f8f';t.font='bold 40px sans-serif';t.textBaseline='middle';t.textAlign='center';t.fillText('返却',182,42);t.fillText('ポスト',182,88);\n"
      "          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;const lb=new THREE.Mesh(new THREE.PlaneGeometry(.084,.042),new THREE.MeshStandardMaterial(Object.assign({map:tx,roughness:.5},lit?{emissive:'#ffffff',emissiveMap:tx,emissiveIntensity:.35}:{})));lb.position.set(PX,.1,PZ+.0385);g.add(lb)}\n"
      "        /* 駐輪場: a small cantilevered shelter by the right-hand hedge, three town bicycles (front baskets) in a rack under it */\n"
      "        {const SX=.79,Z0b=.47,Z1b=.79,gry='#7c8288';B(.018,.24,.018,gry,SX,.047,Z0b+.03);B(.018,.24,.018,gry,SX,.047,Z1b-.03);B(.024,.018,Z1b-Z0b,gry,SX,.287,(Z0b+Z1b)/2);\n"
      "          {const rf=add(new THREE.BoxGeometry(.27,.01,Z1b-Z0b+.02),'#dfe3df',SX-.12,.2935,(Z0b+Z1b)/2);rf.rotation.z=.12}\n"
      "          const M=MP();[[.535,'#e9e4d8'],[.635,'#c9473a'],[.735,'#3e7a5a']].forEach(([z,fc])=>{const W=.04,xr=.73,xf=.59,y=.047+W,TT=new THREE.TorusGeometry(W,.0055,5,16);\n"
      "            [xr,xf].forEach(x=>{M.put('#26282c',TT.clone().translate(x,y,z));M.put('#b8bcc2',rodG([x,y,z-.006],[x,y,z+.006],.006,6))});\n"
      "            const bb=[.68,y-.004,z],st=[.695,y+.06,z],hd=[.608,y+.065,z],sd=[.7,y+.075,z];\n"
      "            [[[xr,y,z],bb],[bb,st],[[xr,y,z],st],[bb,hd],[st,hd]].forEach(([a,b])=>M.put(fc,rodG(a,b,.0042)));M.put(fc,rodG([xf,y,z],hd,.0042));\n"
      "            M.put(fc,rodG(st,sd,.003));M.put('#2b2d31',new THREE.BoxGeometry(.028,.008,.014).translate(sd[0],sd[1]+.004,z));\n"
      "            M.put(fc,rodG([hd[0]+.004,hd[1]+.012,z-.026],[hd[0]+.004,hd[1]+.012,z+.026],.0025));M.put(fc,rodG(hd,[hd[0]+.004,hd[1]+.012,z],.003));\n"
      "            M.put('#a9aeb4',new THREE.BoxGeometry(.034,.026,.04).translate(hd[0]-.026,hd[1]+.002,z))});M.done()}")

V5_BENCH = ("        " + SIT + "\n"
      "        /* 本の背表紙ベンチ: in place of the book sculpture and the two benches, one bench of giant upright books, spines to the street, each with two gilt bands and a page edge on top\n"
      "           (after the BookBenches of London's 'Books about Town' and the giant spines of Kansas City's Community Bookshelf); a reader sits on it */\n"
      "        {const M=MP(),BX=.44,BZ=.3,D2=.11,L=[[.056,.062,'#2f6fb8'],[.07,.055,'#c9473a'],[.05,.068,'#e0b23c'],[.064,.058,'#3e7a5a'],[.058,.064,'#f1e6cf'],[.068,.056,'#7a4a8c'],[.054,.061,'#d97a2b']];\n"
      "          let x=BX-L.reduce((s,b)=>s+b[0]+.004,0)/2;const tops=[];L.forEach(([w,h,c])=>{const cx=x+w/2,band=c==='#f1e6cf'?'#b8893a':'#f3d27a';M.put(c,new THREE.BoxGeometry(w,h,D2).translate(cx,.047+h/2,BZ));\n"
      "            [.016,h-.014].forEach(y=>M.put(band,new THREE.BoxGeometry(w-.008,.006,.004).translate(cx,.047+y,BZ+D2/2+.002)));M.put('#fbf6e8',new THREE.BoxGeometry(w-.01,.004,D2-.012).translate(cx,.047+h+.002,BZ-.002));tops.push([cx,h]);x+=w+.004});\n"
      "          M.done();const [sx,sh]=tops[4];sitOn(sx,.047+sh+.004,BZ+D2/2-.02,'#e2683c',0)}\n")

# ---------------------------------------------------------------------------------------------------------------------------
# shared builders added to the app's bed library (bedT): they draw only from their own seeded generator, never from the town's
H_ANCHOR = "    const f=(w,d,shape='box',h=.055)=>WINTER?bedWinter(w,d,shape,h):Math.min(w,d)<.2?bedTimber(w,d,shape,h):bedT2L(w,d,shape,h);f.cascade=bedCascade;return f})();"
BUILDERS = {
 'tiered': r"""/* 二段の枕木プランター (tiered sleeper raised bed): the app's sleeper box, the outer half (x<0) one course higher with upright flowers on stems, the inner half low with flowers
   spilling over its three open sides; spring marguerites over pink calibrachoa, summer dwarf sunflowers over white bacopa, autumn cosmos over orange calibrachoa;
   winter dwarf conifers over variegated ivy (the snow shader caps the sleepers, the soil and the conifers) */
const bedTiered=mk('tiered',({w,d,h,r,P,season})=>{const winter=season==='冬';
  const kh=Math.max(h,.05)+.006,t=Math.min(.018,Math.min(w,d)*.22),cH=kh/2,xm=0;
  /* coach-screw heads 2.8 mm proud of the sleeper face (never sharing its plane) */
  const screw=(P,alongX,x,y,z)=>{const g=new THREE.CylinderGeometry(.0028,.0028,.004,6);g.rotateZ(Math.PI/2);if(alongX)g.rotateY(Math.PI/2);g.translate(x,y,z);P.put('#4a4440',g)};
  for(let c=0;c<2;c++){const xf=c%2===0;[-1,1].forEach(e=>{beam(P,r,t,cH,xf?w:w-2*t,true,0,c*cH,e*(d/2-t/2));beam(P,r,t,cH,xf?d-2*t:d,false,e*(w/2-t/2),c*cH,0)});
    [-1,1].forEach(e=>[-1,1].forEach(q=>xf?screw(P,true,e*(w/2-t/2),c*cH+cH/2,q*(d/2+.0008)):screw(P,false,e*(w/2+.0008),c*cH+cH/2,q*(d/2-t/2))))}
  for(let c=0;c<3;c++)beam(P,r,t,cH,d-2*t,false,xm,c*cH,0);
  {const L=xm+t/2+w/2;[-1,1].forEach(e=>{beam(P,r,t,cH,L,true,-w/2+L/2,2*cH,e*(d/2-t/2));screw(P,true,-w/2+t/2,2*cH+cH/2,e*(d/2+.0008))});beam(P,r,t,cH,d-2*t,false,-w/2+t/2,2*cH,0)}
  const b=d/2-t,hx0=-w/2+t,hx1=xm-t/2,lx0=xm+t/2,lx1=w/2-t,hy=3*cH-.014,ly=2*cH-.014;
  soil(P,hx0,hx1,b,hy);soil(P,lx0,lx1,b,ly);
  const fh=domeF(hx0,hx1,b,hy,.012),fl=domeF(lx0,lx1,b,ly,.014),G=winter?['#3f6b37','#4a7a3f']:['#4f9a3e','#5aa844'];
  carpet(P,r,hx0,hx1,b,fh,G,.021,.0105,.6);carpet(P,r,lx0,lx1,b,fl,G,.021,.0105,.6);
  const lc=(lx0+lx1)/2,pc=perim(rrP(lx1-lx0,2*b,.004)),pr2={L:pc.L,at:s=>{const p=pc.at(s);return Object.assign(p,{x:p.x+lc})}};
  const ok=p=>p.x>lx0+.006&&p.z>-b+.008&&!(p.x>lx1-.008&&Math.abs(p.z)>b-.008);
  const TC=SEA(season,{春:['#ef5a9c','#ffd0e2'],夏:['#fffaf2','#f6f0ff'],秋:['#f2802a','#ffc83a']});
  if(!winter)hexPts(r,(lx1-lx0)/2,b,.02,(x,z)=>inside('box',x,z,(lx1-lx0)/2-.007,b-.007),.15).forEach(([x,z])=>bloom(P,TC[Math.floor(r()*TC.length)],'#ffe27a',5,.0088,x+lc,fl(x+lc,z)+.008,z,tilt(r,.6),.55,.0026));
  if(winter)trail(P,r,pr2,ok,2*cH,t,{cols:['#3f7a34','#cfd9a6'],leaf:['#3f7a34','#4a8a3c'],len:4,step:.016,R:.0072,eye:null,inner:.75,bloomP:.9});
  else trail(P,r,pr2,ok,2*cH,t,{cols:TC,leaf:['#5aa844','#4f9a3e'],len:4,step:.014,R:.0086,eye:'#ffe27a',bloomP:.8,skip:.06});
  const sp=season==='夏'?.03:.024,nz=Math.max(1,Math.round(2*(b-.006)/(sp*.87))),nx=Math.max(1,Math.round((hx1-hx0-.008)/sp)),dx=(hx1-hx0-.008)/nx,pts=[];
  for(let j=0;j<nz;j++){const z=nz>1?-(b-.006)+(j+.5)*2*(b-.006)/nz:0,off=j%2?.5:0;for(let i=0;i<nx-(off?1:0);i++)pts.push([hx0+.004+(i+.5+off)*dx,z])}
  pts.forEach(([x,z])=>{const y0=fh(x,z);
    if(winter){const H=.05+r()*.012,R=.0125;P.put('#2f6b3a',new THREE.ConeGeometry(R,H,7).translate(x,y0+H/2-.002,z));return}
    const S=SEA(season,{春:{H:.028,c:['#fffaf2'],eye:'#ffc21a',n:12,R:.0105,inner:.32,eR:.0036},夏:{H:.042,c:['#ffc81a','#ffd43a'],eye:'#6b3a1c',n:14,R:.0142,inner:.4,eR:.0062},秋:{H:.046,c:['#f06aa6','#fff4f7','#d9346f'],eye:'#ffc21a',n:8,R:.0118,inner:.28,eR:.0026}}),H=S.H*(.85+r()*.3);
    P.put('#4f8f3a',new THREE.CylinderGeometry(.0013,.0017,H,4).translate(x,y0+H/2,z));if(season==='秋')P.put('#7cc25a',puff(ICO0,.0065,1.3,x,y0+H*.45,z,r()*6));
    else P.put('#4a8a3c',puff(ICO1,.0072,.6,x,y0+H*.3,z,r()*6));
    bloom(P,S.c[Math.floor(r()*S.c.length)],S.eye,S.n,S.R*(.9+r()*.2),x,y0+H,z,new THREE.Vector3(.25+(r()-.5)*.3,1,.35+(r()-.5)*.3).normalize(),S.inner,S.eR)});
});
""",
 'azalea': r"""/* 建物ぎわのツツジ (the ground-level strip along a public building's front, as at most Japanese town halls and libraries): clipped Hirado azaleas / satsuki as one
   continuous rounded mass in a low granite edging; spring in full bloom (magenta, pink, white), early summer a few late satsuki flowers, autumn green with red-tinged leaves,
   winter dark green (the snow shader lays the snow on it) */
const bedAzalea=mk('azalea',({w,d,h,r,P,season})=>{
  const et=.014,eh=.012,A=w/2-et,Bz=d/2-et;P.put('#d9d5cd',ex(ringS('box',w,d,et,0),eh,0));P.put('#5d4431',ex(shp(rrP(2*A+.002,2*Bz+.002,0)),.004,.002));
  const hm=Math.max(.035,Math.min(.06,h)),Hf=(x,z)=>{const e=Math.min(1,Math.max(0,edgeD('box',x,z,A,Bz))/.035);return .006+hm*(.5+.5*Math.sqrt(e))};
  const LF=SEA(season,{春:['#4f8a3a','#5a9a42','#467f35'],夏:['#3f7d34','#4a8b3b','#386f2f'],秋:['#46793a','#557f38','#3f7034'],冬:['#2f5f30','#3a6b35','#335f31']});
  hexPts(r,A-.006,Bz-.006,.02,()=>true,.15).forEach(([x,z])=>{const rr=.017+r()*.004,y=Hf(x,z);P.put(LF[Math.floor(r()*LF.length)],puff(ICO1,rr,.75,x,y-rr*.72,z,r()*6))});
  if(season==='秋')hexPts(r,A-.01,Bz-.01,.03,()=>r()<.35,.3).forEach(([x,z])=>P.put(r()<.5?'#b8452e':'#c9632f',puff(ICO1,.008,.6,x,Hf(x,z)-.001,z,r()*6)));
  const dens=season==='春'?.92:season==='夏'?.14:0,C=SEA(season,{春:['#e8458f','#e8458f','#f47fb3','#fff7f4'],夏:['#ef5d8c','#fff7f4']});if(!dens)return;
  hexPts(r,A-.003,Bz-.003,.0145,()=>r()<dens,.25).forEach(([x,z])=>{const ex2=A-Math.abs(x),ez=Bz-Math.abs(z),e=Math.min(1,Math.min(ex2,ez)/.035),k=(1-e)*.9,
    dir=ex2<ez?new THREE.Vector3(Math.sign(x)*k,1,0).normalize():new THREE.Vector3(0,1,Math.sign(z)*k).normalize(),col=C[Math.floor(r()*C.length)];
    bloom(P,col,col==='#fff7f4'?'#f6c6d8':'#a8255f',5,.0082*(.9+r()*.2),x,Hf(x,z)+.0045,z,dir,.45,.0022)});
});
""",
}
BUILDER_EXPORT = {'tiered': 'f.tiered=bedTiered;', 'azalea': 'f.azalea=bedAzalea;'}

def helper_edit(names):
    if not names: return []
    defs = ''.join(BUILDERS[n] for n in names)
    exp = ''.join(BUILDER_EXPORT[n] for n in names)
    return [(H_ANCHOR, defs + H_ANCHOR.replace("f.cascade=bedCascade;", "f.cascade=bedCascade;" + exp))]

VARIANTS = {
 0: {'lib': [], 'builders': []},
 1: {'lib': [(A_PLANT, V1), (A_BENCHDEF, ''), (A_LAMP, "glamp(.26,.5);"),
             (A_TREES, "ptree(.77,.62,.4,.16);ptree(-.87,-.3,.44,.13);ptree(.86,-.56,.4,.12);")], 'builders': []},
 2: {'lib': [(A_PLANT, V2), (A_BENCH, "bench(-.34,.42);"), (A_LAMP, "glamp(-.52,.6);")], 'builders': ['tiered']},
 3: {'lib': [(A_PLANT, V3), (A_BENCH, "bench(-.34,.42);"), (A_LAMP, "glamp(-.52,.6);"),
], 'builders': ['azalea']},
 4: {'lib': [(A_PLANT, V4), (A_BENCH, "bench(-.34,.42);"), (A_LAMP, "glamp(-.52,.6);"),
             (A_TREES, "ptree(-.75,.52,.42,.17);/* the front-right tree gave way to the bicycle stand; in winter the trees drawn after it keep their turn of the bare-tree styles */if(winter)WT.yc++;ptree(-.87,-.3,.44,.13);ptree(.86,-.56,.4,.12);")], 'builders': []},
 5: {'lib': [(A_BOOK, ''), (A_PLANT, "tulips(-.4,FZ+.05,.4,.07);tulips(.38,FZ+.05,.24,.07);\n        " + MERGE), (A_BENCHDEF, V5_BENCH), (A_LAMP, "glamp(-.52,.6);")], 'builders': []},
}

CARDS = [
 {'v': 0, 't': '現在', 'd': '前庭に2対1の枕木花壇が3つ（いまは垂れ咲きペチュニア、冬はビオラ）、ベンチ2つ、灯り2本、本の彫刻', 'x': '', 'r': ''},
 {'v': 1, 't': '木陰の丸ベンチ', 'd': '花壇3つの代わりに、ケヤキを1本。木のまわりを丸いベンチで囲み、外で本を読む人がひとり。春は新緑、秋は黄葉、冬は雪の枝',
  'x': '枕木花壇3つ・ベンチ2つ・灯り1本・左手前の丸い木', 'r': '市立図書館の前庭に多いシンボルツリーと「ツリーサークルベンチ」（樹木を囲むベンチ）'},
 {'v': 2, 't': '入口わきの二段プランター', 'd': '前に「良い」と言ってもらった二段の枕木プランターを、入口の階段の左に1つだけ。建物に合わせて大きめ、低い段は入口側で花がこぼれる',
  'x': '枕木花壇3つ・チューリップの箱2つ・ベンチ1つ・灯り1本', 'r': '英国の段々の枕木レイズドベッド（tiered sleeper raised bed）を、図書館の玄関わきの花壇の位置に'},
 {'v': 3, 't': '建物ぎわの植え込み＋広場', 'd': 'ガラスの足もとに地面の高さの植え込み（刈り込んだツツジ）。前庭には本の彫刻とベンチ1つだけを残して、ひらけた広場にする',
  'x': '枕木花壇3つ・チューリップの箱2つ・ベンチ1つ・灯り1本', 'r': '日本の公共建築で定番の「建物ぎわの植栽帯」（ヒラドツツジ・サツキの刈り込み）。春は満開、初夏に少し、冬は雪'},
 {'v': 4, 't': '返却ポストと駐輪場', 'd': '入口の右に青い返却ポスト、右の生け垣ぞいに屋根つきの駐輪場（前かごの自転車3台）。いちばん「町の図書館」らしい道具',
  'x': '枕木花壇3つ・右のチューリップの箱・ベンチ1つ・灯り1本・右手前の丸い木', 'r': '日本の市立図書館の入口の「図書返却ポスト」と、利用者用の屋根つき駐輪場'},
 {'v': 5, 't': '本の背表紙ベンチ', 'd': '本の彫刻とベンチ2つを、大きな本を立てて並べたベンチ1つにまとめる。背表紙が通りを向き、座って読む人がひとり',
  'x': '枕木花壇3つ・本の彫刻・ベンチ2つ・灯り1本', 'r': 'ロンドンの「Books about Town」の本のベンチ（2014年）、カンザスシティ公共図書館の巨大な背表紙「Community Bookshelf」'},
]
# camera presets in the library's own frame (front = +z): target t, azimuth from +z, elevation, distance (library units; the plot is about 2 across)
CAMS = {
 'front': {'t': [0, .17, .1], 'az': .22, 'el': .42, 'd': 2.95},
 'near': {'t': [.04, .1, .3], 'az': .45, 'el': .52, 'd': 2.5},
 'side': {'t': [.05, .14, .15], 'az': -.75, 'el': .5, 'd': 3.4},
}

# ---------------------------------------------------------------------------------------------------------------------------
def _lib(src):
    a = src.index(LIB_START); b = src.index(LIB_END, a)
    assert src.count(LIB_START) == 1 and src.count(LIB_END) == 1
    return a, b

def anchors(src, n):
    """[(anchor, count in the whole source)] for variant n"""
    out = [(o, src.count(o)) for o, _ in VARIANTS[n]['lib']]
    out += [(o, src.count(o)) for o, _ in helper_edit(VARIANTS[n]['builders'])]
    return out

def branch(src, n):
    """the library branch of src with variant n applied"""
    a, b = _lib(src); br = src[a:b]
    for o, nw in VARIANTS[n]['lib']:
        assert br.count(o) == 1 and src.count(o) == 1, ('anchor', n, o[:80])
        br = br.replace(o, nw, 1)
    return br

def helpers_all():
    names = []
    for n in sorted(VARIANTS):
        for b in VARIANTS[n]['builders']:
            if b not in names: names.append(b)
    return helper_edit(names)

def apply(src, n):
    a, b = _lib(src)
    out = src[:a] + branch(src, n) + src[b:]
    for o, nw in helper_edit(VARIANTS[n]['builders']):
        assert out.count(o) == 1, ('helper anchor', o[:80])
        out = out.replace(o, nw, 1)
    return out

def main():
    a = sys.argv[1:]
    check = '--check' in a
    n = None; out = None; rest = []
    i = 0
    while i < len(a):
        if a[i] == '--check': pass
        elif a[i] == '--variant': n = int(a[i + 1]); i += 1
        elif a[i] == '-o': out = a[i + 1]; i += 1
        else: rest.append(a[i])
        i += 1
    src_path = rest[0] if rest else MAIN
    src = open(src_path, encoding='utf-8').read()
    try:
        _lib(src)
    except Exception:
        print('library branch markers not found exactly once in', src_path); sys.exit(1)
    if check:
        bad = 0; tot = 0
        for v in sorted(VARIANTS):
            for o, c in anchors(src, v):
                tot += 1
                if c != 1: print(f'v{v}: anchor found {c} times (need 1): {o[:90]!r}'); bad += 1
        if bad: sys.exit(1)
        print(f'OK: {tot} anchors over {len(VARIANTS)} variants, each found exactly once in {src_path}')
        return
    if n is None or out is None or n not in VARIANTS:
        print(__doc__); sys.exit(2)
    bad = [o for o, c in anchors(src, n) if c != 1]
    if bad:
        for o in bad: print('anchor not found exactly once:', o[:90])
        sys.exit(1)
    open(out, 'w', encoding='utf-8').write(apply(src, n))
    print(f'wrote variant {n} to {out}')

if __name__ == '__main__':
    main()
