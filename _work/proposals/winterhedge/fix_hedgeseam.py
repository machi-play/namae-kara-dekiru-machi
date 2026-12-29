#!/usr/bin/env python3
"""hedgeseam: 「継ぎ目をなくしたい」 -- the block hedges as continuous clipped hedges, one body per run (on top of main with winterhedge v1).

Where the seams are (main, md5 99561884...): the hedges built box by box. In winter (winterhedge v1, hedgeB) every box is its own green block with its
own snow cushion, so the runs read as stacked cubes with lines between them in the leaves and in the snow; spring to autumn they are plain boxes in two
or three greens with 2 mm gaps (the park's ring: two tiers of 8.8 cm blocks; the library's: 10 cm blocks of two heights).
  - the park: the ring of two-tier blocks (one U, open at the front for the way in) and the 3 x 2 clipped bushes in each of its three flower boxes
  - the library: an L of blocks on each side of the forecourt (along the side and round the front corner) and a low hedge each side of the path
  - the stadium plaza: four kerbed hedges (each one box already; they get the same body and snow roll so they match)
The shared hedges (hedgeM: the heart plaza, zoo, hall, temple, new district) are not touched.

The fix: hedgeR(runs) builds each run as one swept body (a rounded profile along its centre line, mitred at the corners, its ends rounded and closed,
the surface swaying a few mm like clipped tsuge) and, in winter, one soft snow roll along its top. Gaps stay only where the layout has openings: the
park's way in, the library's path and the space between its low hedges and the tall ones on the left. The library's tall blocks (10 or 12 cm) become
12 cm runs; its right low hedge, which stopped 6 mm short of the tall one, now runs into it (7 cm deep instead of 8, so its back stays 5 mm clear of
the tall one's). hedgeB is gone (nothing else used it). Every random draw is from the hedge's own seeded stream: the town's random streams are untouched.

  --summer     also spring to autumn: the same runs, no snow, in each place's own greens (instead of the plain boxes). A separate choice: in main
               these seasons show the seams too, by design ("square clipped blocks in two greens").
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into the main app's folder)

usage: python3 fix_hedgeseam.py --src SRC -o DST [--summer]   |   python3 fix_hedgeseam.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'

OLD_HEDGEB = """  /* the block hedges in winter: L lists the boxes [x,y(base),z,w,h,d,tone] in the parent's frame. A block is a top when no block stands on it; a side is free unless a block of the same
     height range lies within 12 mm beside it. Roughness .8 (not a leafy .85/.9): like the plain blocks it replaces, it is not one of the plants the reveal grows */
  const hedgeB=L=>{const A=hwA(rng(L.reduce((s,b)=>s+Math.round(b[0]*1e3+b[2]*700+b[4]*3e3),7)>>>0)),G=HWX.G,[k0,k1,j]=HWX.k,
      bs=L.map(([x,y,z,w,h,d,t],q)=>({x,y,z,w,h,d,t,q,R:0})),
      nb=(b,ax,s)=>bs.some(o=>o!==b&&o.y<b.y+b.h&&b.y<o.y+o.h&&(ax?Math.abs(o.z-b.z)<(o.d+b.d)/2-.001&&Math.abs(s*(o.x-b.x)-(o.w+b.w)/2)<.012:Math.abs(o.x-b.x)<(o.w+b.w)/2-.001&&Math.abs(s*(o.z-b.z)-(o.d+b.d)/2)<.012));
    bs.forEach(b=>{b.top=!bs.some(o=>o.y>b.y&&Math.abs(o.x-b.x)<.005&&Math.abs(o.z-b.z)<.005);b.f=[!nb(b,1,-1),!nb(b,1,1),!nb(b,0,-1),!nb(b,0,1)]});
    bs.forEach(b=>{A.paint(new THREE.BoxGeometry(b.w,b.h,b.d).translate(b.x,b.y+b.h/2,b.z),G[b.t%G.length],b.y,b.y+b.h,k0,k1,j);HWX.box(A,b)});
    const geo=BGU.mergeGeometries(A.parts);geo.computeVertexNormals();const m=new THREE.Mesh(geo,mat('#ffffff',{vertexColors:true,flatShading:true,roughness:.8}));m.castShadow=m.receiveShadow=true;return m};
"""

# hedgeR; @@SIG@@ / @@GK@@ / @@SN0@@ / @@SN1@@ / @@GEO@@ differ between winter only and --summer
HEDGER = r"""  /* the block hedges as continuous clipped hedges (案 hedgeseam). runs: [{p:[[x,z],...] the centre line (an L or a U turns at mitred corners), y its base, w its width, h its height}] in the
     parent's frame. Each run is a rounded profile (straight sides, shoulders of radius R, a flat top) swept along the line at every 2 cm or less, its ends rounded by R in plan and elevation and
     closed, the surface swaying a few mm (a low wave along the run: clipped tsuge, not stacked boxes; less on low hedges); no underside (it stands on its ledge, kerb or soil).@@DOC@@
     Its own random sequence; roughness .8 (not a leafy .85/.9): like the plain blocks it replaces, not one of the plants the reveal grows */
  const hedgeR=@@SIG@@=>{const r=rng(RUNS.reduce((s,u)=>s+Math.round(u.p[0][0]*1e3+u.p[0][1]*700+u.h*3e3),7)>>>0),@@GK@@,T=.017,
      hs=(x,y,z)=>{const v=Math.sin(x*91.7+y*47.3+z*13.1)*43758.5453;return v-Math.floor(v)-.5},c=new THREE.Color(),BD={p:[],c:[],i:[]}@@SN0@@;
    /* rings of points [x,y,z,r,g,b], all of one length: quads between neighbours, a fan closing each end (the first ring's fan faces back along the run) */
    const sweep=(M,rings,c0,c1)=>{const n=rings[0].length,o=M.p.length/3,put=q=>{M.p.push(q[0],q[1],q[2]);M.c.push(q[3],q[4],q[5])};rings.forEach(R=>R.forEach(put));
      for(let a=0;a+1<rings.length;a++)for(let b=0;b+1<n;b++){const A=o+a*n+b,B=A+1,C=B+n,D=A+n;M.i.push(A,B,C,A,C,D)}
      [[0,c0,1],[rings.length-1,c1,-1]].forEach(([a,cen,sg])=>{const ci=M.p.length/3;put(cen);for(let b=0;b<n;b++){const A=o+a*n+b,B=o+a*n+(b+1)%n;M.i.push(...(sg>0?[ci,B,A]:[ci,A,B]))}})};
    RUNS.forEach(u=>{const P=u.p,hw=u.w/2,R=Math.min(.016,u.h*.25,hw*.5),am=Math.min(1,u.h/.1),ph=[r()*6.283,r()*6.283,r()*6.283,r()*6.283],sv=[0];
      for(let a=1;a<P.length;a++)sv.push(sv[a-1]+Math.hypot(P[a][0]-P[a-1][0],P[a][1]-P[a-1][1]));
      const L=sv[sv.length-1],V=sv.slice(1,-1),S=[0,.134*R,.5*R,R,L-R,L-.5*R,L-.134*R,L,...V];
      /* the stations: each end's rounding (R(1-sin φ) for φ 90°, 60°, 30°, 0°), the corners, and every 2 cm or less between, none within the half width of a corner (the inner side would fold) */
      for(let a=0;a+1<P.length;a++){const k=Math.ceil((sv[a+1]-sv[a])/.02);for(let q=1;q<k;q++){const s=sv[a]+(sv[a+1]-sv[a])*q/k;if(s>R+.004&&s<L-R-.004&&!V.some(v=>Math.abs(s-v)<hw+.004))S.push(s)}}
      S.sort((a,b)=>a-b);
      /* the centre and the sideways unit at s (at a corner the mitre, lengthened so the sides stay parallel) */
      const nrm=a=>{const dx=P[a+1][0]-P[a][0],dz=P[a+1][1]-P[a][1],l=Math.hypot(dx,dz);return [-dz/l,dx/l]},
        at=s=>{const v=V.findIndex(v=>Math.abs(v-s)<1e-9);if(v>=0){const n1=nrm(v),n2=nrm(v+1),mx=n1[0]+n2[0],mz=n1[1]+n2[1],k=(mx*mx+mz*mz)/(mx*n1[0]+mz*n1[1])/Math.hypot(mx,mz);return [P[v+1][0],P[v+1][1],mx/Math.hypot(mx,mz)*k,mz/Math.hypot(mx,mz)*k]}
          let a=0;while(a<P.length-2&&s>sv[a+1])a++;const t=(s-sv[a])/(sv[a+1]-sv[a]),n=nrm(a);return [P[a][0]+(P[a+1][0]-P[a][0])*t,P[a][1]+(P[a+1][1]-P[a][1])*t,n[0],n[1]]},
        dl=s=>{const e=Math.max(0,R-s,s-(L-R));return R-Math.sqrt(Math.max(0,R*R-e*e))},
        /* the profile drawn in by d (an end's rounding): [side, normal] from the left foot over the top to the right foot */
        prof=d=>{const w=hw-d,H=u.h-d,rr=Math.max(0,R-d),Q=[[-w,0,-1,0],[-w,(H-rr)/3,-1,0],[-w,(H-rr)*2/3,-1,0]];
          for(let q=0;q<4;q++){const t=Math.PI-q*Math.PI/6;Q.push([-w+rr+rr*Math.cos(t),H-rr+rr*Math.sin(t),Math.cos(t),Math.sin(t)])}
          for(let q=1;q<4;q++)Q.push([-(w-rr)+(w-rr)*q/2,H,0,1]);
          for(let q=0;q<4;q++){const t=Math.PI/2-q*Math.PI/6;Q.push([w-rr+rr*Math.cos(t),H-rr+rr*Math.sin(t),Math.cos(t),Math.sin(t)])}
          Q.push([w,(H-rr)*2/3,1,0],[w,(H-rr)/3,1,0],[w,0,1,0]);return Q},
        /* the sway along the normal: a low wave along the run, a little leafy roughness; on the shoulders only as much as is left of them (drawn in to an edge at the ends, they do not sway: the end stays flat) */
        sw=(s,q,d)=>((q>2&&q<7)||(q>9&&q<14)?Math.max(0,R-d)/R:1)*am*(.0016*Math.sin(s*23+ph[0]+q*.15)+.001*Math.sin(s*57+ph[1]-q*.3)+.0005*Math.sin(s*131+ph[2]+q*.6)+.0009*hs(s*7,q,u.h)),
        pt=(f,X,Y,col)=>[f[0]+f[2]*X,u.y+Y,f[1]+f[3]*X,col.r,col.g,col.b],
        leaf=(s,q,Y)=>{c.copy(G[0]).lerp(G[1%G.length],.5+.5*Math.sin(s*7+ph[3])).lerp(G[2%G.length],.25+.25*Math.sin(s*13+q*.4+ph[2]));
          return c.multiplyScalar(Math.min(1.2,(k0+(k1-k0)*Math.max(0,Math.min(1,Y/u.h)))*(1+2*Math.max(j,.06)*hs(s*3.1,q*.53,Y*2.9))))};
      sweep(BD,S.map(s=>{const f=at(s),d=dl(s);return prof(d).map(([x,y,ex,ey],q)=>{const e=sw(s,q,d),Y=y+ey*e;return pt(f,x+ex*e,Y,leaf(s,q,Y))})}),
        pt(at(0),0,(u.h-R)*.45,leaf(0,7,(u.h-R)*.45)),pt(at(L),0,(u.h-R)*.45,leaf(L,7,(u.h-R)*.45)));@@SN1@@});
    const geo=M=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(M.p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(M.c,3));g.setIndex(M.i);g.computeVertexNormals();return g};
    const m=new THREE.Mesh(@@GEO@@,mat('#ffffff',{vertexColors:true,flatShading:false,roughness:.8}));m.castShadow=m.receiveShadow=true;return m};
"""

SNOW_DOC = """
     The snow: one soft roll along the top, thickest over the middle, down over the shoulders to 4 mm past the sides, its lip turned back 6 mm into the hedge; at each end it is drawn in with the
     hedge's rounding and sinks into it (its closing fan lies inside the hedge, 0.25 R in from the end)."""

SNOW_JS = r"""
      /* the snow roll: from the hedge's top points (the same sway) out by its thickness; f thins it (the drawn-in rings at the ends) */
      const sr=(s,d,f)=>{const F=at(s),Q=prof(d),w=hw-d,rr=Math.max(0,R-d),H=u.h-d,
          sc=(X,Y)=>{c.copy(SC).multiplyScalar(.8+.2*Math.max(0,Math.min(1,(Y-u.h+.01)/(T+.01))));const Wp=pt(F,X,Y,c);if(hs(Wp[0]*1.7,Wp[1]*.3,Wp[2]*2.3)>.32){c.setRGB(Wp[3],Wp[4],Wp[5]).lerp(SH,.6);Wp[3]=c.r;Wp[4]=c.g;Wp[5]=c.b}return Wp},
          o=[sc(-(w-.006),H-rr-.011),sc(-(w+sw(s,3,d)+.004),H-rr-.005)];
        for(let q=3;q<=13;q++){const [x,y,ex,ey]=Q[q],v=Math.min(1,Math.abs(x)/w),t=sw(s,q,d)+f*(.004+(T-.004)*(1-v**4)+.0008*hs(s*11,q,3.1));o.push(sc(x+ex*t,y+ey*t))}
        o.push(sc(w+sw(s,13,d)+.004,H-rr-.005),sc(w-.006,H-rr-.011));return o};
      sweep(SN,[sr(.25*R,R,.2),...S.filter(s=>s>.5*R-1e-9&&s<L-.5*R+1e-9).map(s=>sr(s,dl(s),1)),sr(L-.25*R,R,.2)],
        pt(at(.25*R),0,u.h-R-.008,SC),pt(at(L-.25*R),0,u.h-R-.008,SC));"""

WINTER = {
    '@@SIG@@': 'RUNS',
    '@@GK@@': 'G=HWX.G.map(c=>new THREE.Color(c)),[k0,k1,j]=HWX.k,SC=new THREE.Color(SNW),SH=new THREE.Color(HWX.show)',
    '@@SN0@@': ',SN={p:[],c:[],i:[]}',
    '@@SN1@@': SNOW_JS,
    '@@GEO@@': 'BGU.mergeGeometries([geo(BD),geo(SN)])',
    '@@DOC@@': SNOW_DOC,
}
SUMMER = {
    '@@SIG@@': '(RUNS,GS)',
    '@@GK@@': "sn=!GS,G=(GS||HWX.G).map(c=>new THREE.Color(c)),[k0,k1,j]=sn?HWX.k:[.9,1.04,.03],SC=new THREE.Color(SNW),SH=new THREE.Color(HWX.show)",
    '@@SN0@@': ',SN={p:[],c:[],i:[]}',
    '@@SN1@@': SNOW_JS.replace('\n      const sr=', '\n      if(sn){const sr=', 1).rstrip(';') + ';}',
    '@@GEO@@': 'sn?BGU.mergeGeometries([geo(BD),geo(SN)]):geo(BD)',
    '@@DOC@@': ' GS: spring to autumn, the greens to use (no snow); without it winter: HWX\'s greens and the snow.' + SNOW_DOC,
}


def hedger(summer):
    t = HEDGER
    for k, v in (SUMMER if summer else WINTER).items():
        t = t.replace(k, v)
    return t


# the park's ring: one U along the blocks' centre line (.1 wide, the two tiers' full .134), open at the front between x -.451 and .091 as before
PARK_RUN = "[{p:[[-.451,.86],[-.86,.86],[-.86,-.86],[.86,-.86],[.86,.86],[.091,.86]],y:GP,w:.1,h:.134}]"
# the library: an L each side (the column of blocks and the two across the front), the low hedges either side of the path
LIB_RUNS = ("[{p:[[-.86,-.07],[-.86,.86],[-.7,.86]],y:.04,w:.1,h:.12},{p:[[.86,-.07],[.86,.86],[.7,.86]],y:.04,w:.1,h:.12},"
            "{p:[[-.52,.87],[-.16,.87]],y:.04,w:.08,h:.05},{p:[[.242,.87],[.74,.87]],y:.04,w:.07,h:.05}]")

OLD_PARK = """{const bl=[],blk=(x,y,z,w,h,d,t)=>bl.push([x,y,z,w,h,d,t]);
          /* a raised white ledge under the hedge (four strips, the front one split at the gap), out to the park's edge and level with the paving */
          const ledge=(x0,x1,z0,z1)=>B(x1-x0,GP-.03,z1-z0,PC.kerb,(x0+x1)/2,.03,(z0+z1)/2,{},false);
          ledge(-.97,.97,-.97,-.79);ledge(-.97,-.79,-.79,.79);ledge(.79,.97,-.79,.79);ledge(-.97,-.45,.79,.97);ledge(.09,.97,.79,.97);
          const HP=.09,HW=.088,HT=.068,y0=GP,col=(x,z,i,ax)=>{for(let tier=0;tier<2;tier++)blk(x,y0+tier*HT,z,ax?HW:.1,HT-.002,ax?.1:HW,(i+tier*2)%3)};
          for(let i=0;i<20;i++){const u=-.855+i*HP;col(u,-.86,i,1);if(u<-.45||u>.09)col(u,.86,i+1,1)}
          for(let j=0;j<18;j++){const u=-.765+j*HP;col(-.86,u,j,0);col(.86,u,j+2,0)}
          if(winter)g.add(hedgeB(bl));else{const tones=[[],[],[]];bl.forEach(([x,y,z,w,h,d,t])=>tones[t].push(new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z)));[PC.hedge,PC.hedge2,PC.hedge3].forEach((c,t)=>add(BGU.mergeGeometries(tones[t]),c,0,0,0))}}"""
PARK_LEDGE = """{/* a raised white ledge under the hedge (four strips, the front one split at the gap), out to the park's edge and level with the paving */
          const ledge=(x0,x1,z0,z1)=>B(x1-x0,GP-.03,z1-z0,PC.kerb,(x0+x1)/2,.03,(z0+z1)/2,{},false);
          ledge(-.97,.97,-.97,-.79);ledge(-.97,-.79,-.79,.79);ledge(.79,.97,-.79,.79);ledge(-.97,-.45,.79,.97);ledge(.09,.97,.79,.97);
"""
NEW_PARK_W = PARK_LEDGE + """          /* the hedge: in winter one continuous clipped U (hedgeR); spring to autumn square clipped blocks in three greens */
          if(winter)g.add(hedgeR(""" + PARK_RUN + """));else{const tones=[[],[],[]],blk=(x,y,z,w,h,d,t)=>tones[t].push(new THREE.BoxGeometry(w,h,d).translate(x,y+h/2,z));
          const HP=.09,HW=.088,HT=.068,y0=GP,col=(x,z,i,ax)=>{for(let tier=0;tier<2;tier++)blk(x,y0+tier*HT,z,ax?HW:.1,HT-.002,ax?.1:HW,(i+tier*2)%3)};
          for(let i=0;i<20;i++){const u=-.855+i*HP;col(u,-.86,i,1);if(u<-.45||u>.09)col(u,.86,i+1,1)}
          for(let j=0;j<18;j++){const u=-.765+j*HP;col(-.86,u,j,0);col(.86,u,j+2,0)}
          [PC.hedge,PC.hedge2,PC.hedge3].forEach((c,t)=>add(BGU.mergeGeometries(tones[t]),c,0,0,0))}}"""
NEW_PARK_S = PARK_LEDGE + """          /* the hedge: one continuous clipped U (hedgeR), open at the front for the way in */
          g.add(hedgeR(""" + PARK_RUN + """,winter?null:[PC.hedge,PC.hedge2,PC.hedge3]))}"""

OLD_FBOX = """const fb=[],fbox=(x,z,nx,nz)=>{const w=nx*.058+.03,d=nz*.058+.03;B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,winter?'#eef2f5':'#7a5a3e',x,GL+.036,z,{},false);let q=0;
          for(let i=0;i<nx;i++)for(let j=0;j<nz;j++,q++){const px=x-(nx-1)*.029+i*.058,pz=z-(nz-1)*.029+j*.058;if(winter)fb.push([px,GL+.039,pz,.05,.037,.05,q]);else B(.05,.04,.05,PC.bush,px,GL+.036,pz,{},false);
            if(!winter)add(new THREE.IcosahedronGeometry(.02,0),[PC.fl1,PC.fl2,PC.fl3][(q+i)%3],px,GL+.076+.015,pz,{flatShading:true},false)}};
        fbox(-.685,.12,3,2);fbox(.155,.52,3,2);fbox(.62,.28,3,2);if(winter)g.add(hedgeB(fb));"""
# a box's clipped bushes as one mass along its longer side, out to where the outer bushes reached (based 3 mm down in the soil, its top where the bushes' was)
FB_RUN = "{const ex=(nx-1)*.029+.025,ez=(nz-1)*.029+.025;fb.push(ex>=ez?{p:[[x-ex,z],[x+ex,z]],y:GL+.039,w:2*ez,h:.037}:{p:[[x,z-ez],[x,z+ez]],y:GL+.039,w:2*ex,h:.037})}"
NEW_FBOX_W = """const fb=[],fbox=(x,z,nx,nz)=>{const w=nx*.058+.03,d=nz*.058+.03;B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,winter?'#eef2f5':'#7a5a3e',x,GL+.036,z,{},false);let q=0;
          if(winter)""" + FB_RUN + """else for(let i=0;i<nx;i++)for(let j=0;j<nz;j++,q++){const px=x-(nx-1)*.029+i*.058,pz=z-(nz-1)*.029+j*.058;B(.05,.04,.05,PC.bush,px,GL+.036,pz,{},false);
            add(new THREE.IcosahedronGeometry(.02,0),[PC.fl1,PC.fl2,PC.fl3][(q+i)%3],px,GL+.076+.015,pz,{flatShading:true},false)}};
        fbox(-.685,.12,3,2);fbox(.155,.52,3,2);fbox(.62,.28,3,2);if(winter)g.add(hedgeR(fb));"""
NEW_FBOX_S = """const fb=[],fbox=(x,z,nx,nz)=>{const w=nx*.058+.03,d=nz*.058+.03;B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,winter?'#eef2f5':'#7a5a3e',x,GL+.036,z,{},false);let q=0;
          """ + FB_RUN + """;
          if(!winter)for(let i=0;i<nx;i++)for(let j=0;j<nz;j++,q++){const px=x-(nx-1)*.029+i*.058,pz=z-(nz-1)*.029+j*.058;add(new THREE.IcosahedronGeometry(.02,0),[PC.fl1,PC.fl2,PC.fl3][(q+i)%3],px,GL+.076+.015,pz,{flatShading:true},false)}};
        fbox(-.685,.12,3,2);fbox(.155,.52,3,2);fbox(.62,.28,3,2);g.add(hedgeR(fb,winter?null:[PC.bush]));"""

OLD_LIB = """        const hl=[],hb=(x,z,w,h,d,i)=>winter?hl.push([x,.04,z,w,h,d,i]):B(w,h,d,i%2?hedge:hedge2,x,.04,z);
        for(let q=0;q<8;q++){const u=-.02+q*.106;hb(-.86,u,.1,q%3==1?.1:.12,.1,q);hb(.86,u,.1,q%3==2?.1:.12,.1,q+1)}
        for(let q=0;q<2;q++){hb(-.86+q*.11,.86,.1,.12,.1,q);hb(.86-q*.11,.86,.1,.12,.1,q+1)}
        hb(-.34,.87,.36,.05,.08,1);hb(.468,.87,.452,.05,.08,1);if(winter)g.add(hedgeB(hl));"""
NEW_LIB_W = """        if(winter)g.add(hedgeR(""" + LIB_RUNS + """))/* in winter continuous clipped hedges (hedgeR) */
        else{const hb=(x,z,w,h,d,i)=>B(w,h,d,i%2?hedge:hedge2,x,.04,z);
        for(let q=0;q<8;q++){const u=-.02+q*.106;hb(-.86,u,.1,q%3==1?.1:.12,.1,q);hb(.86,u,.1,q%3==2?.1:.12,.1,q+1)}
        for(let q=0;q<2;q++){hb(-.86+q*.11,.86,.1,.12,.1,q);hb(.86-q*.11,.86,.1,.12,.1,q+1)}
        B(.36,.05,.08,hedge,-.34,.04,.87);B(.452,.05,.08,hedge,.468,.04,.87)}"""
NEW_LIB_S = """        g.add(hedgeR(""" + LIB_RUNS + """,winter?null:[hedge,hedge2]));/* continuous clipped hedges (hedgeR) */"""

OLD_STAD = "if(winter)g.add(hedgeB([[px,Y0+.016,pz,w-.012,.05,d-.012,0]]));else B(w-.012,.05,d-.012,SC.hedge,px,Y0+.016,pz)"
ST_RUN = "[w>=d?{p:[[px-w/2+.006,pz],[px+w/2-.006,pz]],y:Y0+.016,w:d-.012,h:.05}:{p:[[px,pz-d/2+.006],[px,pz+d/2-.006]],y:Y0+.016,w:w-.012,h:.05}]"
NEW_STAD_W = "if(winter)g.add(hedgeR(" + ST_RUN + "));else B(w-.012,.05,d-.012,SC.hedge,px,Y0+.016,pz)"
NEW_STAD_S = "g.add(hedgeR(" + ST_RUN + ",winter?null:[SC.hedge]))"

OLD_DOC = "the library's, the stadium plaza's: hedgeB)"
NEW_DOC = "the library's, the stadium plaza's: hedgeR, each run one continuous body)"


def reps(summer):
    s = summer
    return [
        (OLD_HEDGEB, hedger(s)),
        (OLD_DOC, NEW_DOC),
        (OLD_PARK, NEW_PARK_S if s else NEW_PARK_W),
        (OLD_FBOX, NEW_FBOX_S if s else NEW_FBOX_W),
        (OLD_LIB, NEW_LIB_S if s else NEW_LIB_W),
        (OLD_STAD, NEW_STAD_S if s else NEW_STAD_W),
    ]


def main(a):
    src = dst = None
    check = summer = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--summer': summer = True; i += 1
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    t = open(src, encoding='utf-8').read()
    rs = reps(summer)
    bad = []
    for o, n in rs:
        c = t.count(o)
        if c != 1:
            bad.append((c, o))
            continue
        t = t.replace(o, n)
    if bad:
        for c, o in bad:
            print('anchor x%d: %s' % (c, o[:90]))
        sys.exit(1)
    if 'hedgeB' in t:
        sys.exit('hedgeB is still referenced')
    if check:
        print('check ok: %d anchors, each exactly once' % len(rs))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    md = os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, '(spring to autumn too)' if summer else '(winter)')


if __name__ == '__main__':
    main(sys.argv[1:])
