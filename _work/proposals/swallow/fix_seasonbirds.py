#!/usr/bin/env python3
"""The birds of 「空をわたる鳥」 follow the season inland. Before this, December–March (and a winter named by a character) gave "sparrows" that were the
swallow model in brown, on the same long swept wings and the same soaring circles, so they still read as swallows all year.
Now: April–September swallows (as before), October–November the ムクドリ flock (as before), December–March a bird of its own:
  --variant 1  スズメ: a party of five tree sparrows, round bodies on short rounded wings, flitting low over the roofs in bounding flight
  --variant 2  コハクチョウ: a skein of seven swans in a V, necks out, slow deep beats, passing high over the town (they winter in Japan and fly north in March)
Gulls by the sea stay all year. The swans keep under the clouds (CH, the clouds' height, is now shared with the clouds).
Applies to main as it is now (fix_swallow.py is merged): python3 fix_seasonbirds.py --variant N -o out.html"""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
COMMON=[
 ("/* inland: swallows (glossy navy back, white belly, red throat, long forked tail) from April to September, when they are in Japan; the rest of the year sparrows (brown back, pale belly, black bib, short tail) on the same small swept wings */",
  "/* inland: swallows (glossy navy back, white belly, red throat, long forked tail) from April to September, when they are in Japan; autumn and winter have their own birds (below) */"),
 ("/* [autumnbirds] an inland autumn without swallows has its own autumn birds (below) instead of the sparrows */const aut=T.season==='秋'&&!swal&&!L.all.some(c=>c.t==='sea');",
  "const sea=L.all.some(c=>c.t==='sea'),/* [autumnbirds] an inland autumn without swallows has its own autumn birds (below) */aut=T.season==='秋'&&!swal&&!sea,/* [winterbirds] and so has the rest of the year inland */win=!swal&&!aut&&!sea;"),
 ("const navy=M(swal?(night?'#3a466e':'#1f2a48'):(night?'#5e5468':'#7a5638'),DS),belly=M(swal?(night?'#d8dcef':'#f7f5ee'):(night?'#c9c6d6':'#e3d8c4')),throat=M(swal?'#c4432c':'#2a2420')",
  "const navy=M(night?'#3a466e':'#1f2a48',DS),belly=M(night?'#d8dcef':'#f7f5ee'),throat=M('#c4432c')"),
 ("swTail=swal?tri(","swTail=tri("),
 ("]):tri([-.07,0,.02, -.07,0,-.02, -.13,0,-.026, -.07,0,.02, -.13,0,-.026, -.13,0,.026]);","]);"),
 ("    yield;if(T.fx.has('birds')){const a0=anim.length",
  "    yield;/* the clouds' height (above the mountain's summit): the high birds keep under it */const CH=Math.max(L.maxE*STEP+3.4,mtTop+1.3);if(T.fx.has('birds')){const a0=anim.length"),
 ("const ch=Math.max(L.maxE*STEP+3.4,mtTop+1.3)/* above the mountain's summit */","const ch=CH"),
 ("/* gulls circle over the sea; swallows (or sparrows) flit low over inland towns */","/* gulls circle over the sea; swallows flit low over inland towns */"),
 ("nS=seaC.length||aut?0:5;/* one kind of bird per town: gulls by the sea, swallows or sparrows inland */",
  "nS=seaC.length||!swal?0:5;/* one kind of bird per town: gulls by the sea, inland the bird of the season (swallows here, the autumn and winter birds below) */"),
 ("autumn inland (October–November, or an autumn named by a character), in place of the brown sparrows: a wheeling flock of ムクドリ,",
  "autumn inland (October–November, or an autumn named by a character), once the swallows have left: a wheeling flock of ムクドリ,"),
 # the helpers the autumn flock had to itself are shared with the winter birds
 ("""      if(aut){const am=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.7,metalness:0},o)),
          pt=(g,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);return o},D2={side:THREE.DoubleSide};""",
  """      const am=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.7,metalness:0},o)),
          pt=(g,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);return o},D2={side:THREE.DoubleSide},
          /* a fan of triangles from point c round the outline r (a rounded wing or tail in one piece) */fan=(c,r)=>tri(r.slice(0,-1).flatMap((v,i)=>[...c,...v,...r[i+1]])),
          /* the mountain's height under a point, from above (a cone over its foot is never lower than its concave slopes) */
          pk=world.userData.peak,mtH=(x,z,m=0)=>mtTop&&pk?mtTop*Math.max(0,1-(Math.hypot(x-pk[0],z-pk[2])-m)/(N*.5)):0,
          /* how high a flock must fly whose centre goes round the closed path P(a), a from 0 to 2π: from h0 up to dc over anything tall within m of it,
             and dm over the mountain and the ground below */
          flyH=(h0,P,m,dc,dm)=>{let fh=h0;for(let s=0;s<72;s++){const [px,pz]=P(s/72*6.2832),g=L.C[Math.floor(px+N/2)]?.[Math.floor(pz+N/2)];
            COL.forEach(c=>{if(px>c[0]-m&&px<c[3]+m&&pz>c[2]-m&&pz<c[5]+m)fh=Math.max(fh,c[4]+dc)});fh=Math.max(fh,mtH(px,pz,m)+dm,g?topY(g)+dm:0)}return fh};
      if(aut){"""),
 ("""        /* the mountain's height under a point, from above (a cone over its foot is never lower than its concave slopes) */
        const pk=world.userData.peak,mtH=(x,z,m=0)=>mtTop&&pk?mtTop*Math.max(0,1-(Math.hypot(x-pk[0],z-pk[2])-m)/(N*.5)):0;
""",""),
 ("""        let fh=top-.3;for(let s=0;s<72;s++){const a=s/72*6.2832,px=Math.cos(a)*R,pz=Math.sin(a)*R;COL.forEach(c=>{if(px>c[0]-1.6&&px<c[3]+1.6&&pz>c[2]-1.6&&pz<c[5]+1.6)fh=Math.max(fh,c[4]+.75)});
          fh=Math.max(fh,mtH(px,pz,1.6)+.9)}""",
  """        const fh=flyH(top-.3,a=>[Math.cos(a)*R,Math.sin(a)*R],1.6,.75,.9);"""),
]
ANCHOR="      if(reduce.matches)anim.push(()=>{});/* the birds keep flying"
V1="""      /* [winterbirds] winter and early spring inland (December–March, or a winter named by a character), while the swallows are away: a party of
         スズメ, the tree sparrow of Japanese towns (chestnut cap, white cheek with a black spot, small black bib, brown back, buff-grey belly, short square tail),
         round little birds on short rounded wings, flitting low over the roofs in the sparrow's bounding flight: a burst of quick beats, then wings shut and a dip */
      if(win){const mB=am('#7a5236'),mE=am('#d8d0c0'),mC=am('#7e4528'),mW=am('#f2eee6'),mI=am('#1c1916'),m1=am('#86593a',D2),m2=am('#5b3c27',D2);
        /* wings: an inner panel and a rounded outer one hinged on its edge; the tail a short square fan */
        const gI=tri([.04,0,0, -.035,0,0, -.03,0,.07, .04,0,0, -.03,0,.07, .035,0,.07]),
          gO=fan([.0025,0,0],[[.035,0,0],[.034,0,.035],[.018,0,.065],[-.008,0,.08],[-.035,0,.072],[-.05,0,.045],[-.045,0,.02],[-.03,0,0]]),
          gT=fan([-.045,.006,0],[[-.045,.006,.016],[-.1,.012,.021],[-.104,.012,0],[-.1,.012,-.021],[-.045,.006,-.016]]);
        const mkS=()=>{const b=new THREE.Group(),roll=new THREE.Group();b.add(roll);
          roll.add(pt(SPH(.04,12,10),mB,0,0,0,1.45,1.05,1.05),pt(SPH(.037,12,10),mE,.006,-.013,0,1.3,.85,.95),pt(SPH(.03,12,10),mC,.058,.024,0),
            pt(SPH(.011,8,6),mI,.08,0,0,.7,1,1.25),pt(new THREE.ConeGeometry(.0075,.018,6).rotateZ(-Math.PI/2),mI,.094,.02,0),new THREE.Mesh(gT,m2));
          [-1,1].forEach(sd=>{roll.add(pt(SPH(.014,10,8),mW,.062,.016,sd*.026,1.1,.85,.5),pt(SPH(.0045,8,6),mI,.062,.014,sd*.0325,1,1,.6));
            const e=new THREE.Mesh(eyeG,eyeM),d=new THREE.Vector3(.45,.32,sd*.84).normalize();e.position.set(.058+d.x*.03,.024+d.y*.03,d.z*.03);e.lookAt(e.position.clone().add(d));e.scale.set(.75,1,.45);roll.add(e)});
          const wings=[-1,1].map(sd=>{const sh=new THREE.Group();sh.position.set(0,.014,sd*.02);sh.scale.z=sd;sh.add(new THREE.Mesh(gI,m1));
            const el=new THREE.Group();el.position.z=.07;el.add(new THREE.Mesh(gO,m2));sh.add(el);roll.add(sh);return [sh,el,sd]});
          b.traverse(m=>{if(m.isMesh)m.castShadow=true});b.scale.setScalar(1.7);b.userData.bird=1;return [b,roll,wings]};
        /* five round a wavering loop over the middle of the town, just clear of the roofs */
        const R=N*.13,q=rng(hash('suzu|'+T.key)),K=5,P=a=>{const r=R*(1+.3*Math.sin(2*a+1.3));return [Math.cos(a)*r,Math.sin(a)*r]},
          off=[...Array(K)].map(()=>[(q()-.5)*1.4,(q()-.5)*.3,(q()-.5)*1.1,q()]),fh=flyH(0,P,1,.4,1.2);
        for(let k=0;k<K;k++){const [b,roll,wings]=mkS(),o=off[k];world.add(b);
          anim.push(t=>{const a=t*.00042+o[3]*.05,[cx,cz]=P(a),[nx,nz]=P(a+.01),hl=Math.hypot(nx-cx,nz-cz),hx=(nx-cx)/hl,hz=(nz-cz)/hl,
              /* a bound every .8 s: three quick beats rising, then the wings close in to the body (w) and it dips */
              cyc=(t*.00125+o[3])%1,beat=cyc<.55,f=beat?Math.sin(cyc/.55*Math.PI*6):0,u=(cyc-.55)/.45,w=beat?1:Math.max(.12,1-Math.min(u,1-u)*8),sx=o[0]+Math.sin(t*.0009+o[3]*6)*.25,sz=o[2]+Math.cos(t*.0011+o[3]*6)*.2;
            b.position.set(cx+hx*sx-hz*sz,fh+R3.birdUp()+o[1]+Math.sin(cyc*6.2832)*.07,cz+hz*sx+hx*sz);b.rotation.y=-Math.atan2(hz,hx);roll.rotation.set(-.18,0,beat?.08:-.05);
            wings.forEach(([sh,el,sd])=>{sh.rotation.x=-sd*f*.7;sh.scale.set(w,1,sd*w);el.rotation.x=-f*.35})})}}
"""
V2="""      /* [winterbirds] winter and early spring inland (December–March, or a winter named by a character), while the swallows are away: a skein of
         コハクチョウ (Bewick's swans, which winter on Japan's lakes and rice fields and fly north again in March) passing high over the town in a V,
         necks stretched out, all white but for the black bill with its yellow base, on long wings with slow, deep beats */
      if(win){const mW=am('#fbfbf7',D2),mG=am('#e6e8ea',D2),mI=am('#161517'),mB=am('#ffffff',{vertexColors:true});
        /* wings: a long inner panel and a rounded outer one hinged on its edge; the tail a short rounded fan */
        const gI=tri([.075,0,0, -.075,0,0, -.055,0,.24, .075,0,0, -.055,0,.24, .06,0,.24]),
          gO=fan([.0025,0,0],[[.06,0,0],[.045,0,.09],[.02,0,.16],[-.02,0,.23],[-.06,0,.22],[-.075,0,.13],[-.055,0,0]]),
          gT=fan([-.095,0,0],[[-.095,0,.022],[-.15,0,.018],[-.165,0,0],[-.15,0,-.018],[-.095,0,-.022]]),
          gN=new THREE.CylinderGeometry(.013,.022,.17,10).rotateZ(-Math.PI/2),gH=SPH(.026,12,10),gE=SPH(.0045,8,6),
          /* the bill: one flat, straight piece running on from the forehead slope, broad at the face and narrowing to a blunt, rounded tip, as long as the head.
             Its colours are on its own surface: a コハクチョウ's yellow covers the base, top and sides, from the eye forward to about a third of the bill,
             with a rounded front edge (an オオハクチョウ's reaches past half in a point); the rest, and the lower edge back to the face, are black */
          gB=(()=>{const Y=new THREE.Color('#f2c230'),K=new THREE.Color('#161517'),NT=40,NA=10,NB=36,pos=[],col=[],ix=[],sp=(a,e)=>Math.sign(a)*Math.abs(a)**e,
              /* how far along the bill (0 at the face, 1 at the tip) the yellow reaches at height y on its side (1 the top, -1 the underside): over the top and down
                 the side to the lower quarter, with a rounded front edge; the lower part is black back to the face */
              ub=y=>.38*Math.max(0,1-Math.abs((y-.25)/.8)**3)**(1/3),
              /* the point at u along the bill and angle a round it: a flat rounded section, narrowing and thinning to the tip, closing in a quarter circle past .8
                 (and drawn in at the base, so that it stays inside the head there) */
              at=(u,a)=>{const k=u>.8?Math.sqrt(1-((u-.8)/.2)**2):1,w=(.021-.0105*u-.0035*Math.max(0,1-u/.15)**2)*k,t=.028-.02*u,b=.002-.002*u,m=(t+b)/2,h=(t-b)/2*k;
                return [.277+.062*u,m+h*sp(Math.sin(a),.6),w*sp(Math.cos(a),.6)]};
            /* each line along the bill is split where its yellow ends, so the edge is sharp: NA+1 yellow points from the face to there, then NB black ones on to the tip;
               then a point at the tip and one closing the base (inside the head) */
            for(let r=0;r<=NA+NB;r++)for(let j=0;j<NT;j++){const a=j/NT*6.2832,e=ub(sp(Math.sin(a),.6));pos.push(...at(r<=NA?e*r/NA:e+(1-e)*Math.sin((r-NA-1)/NB*Math.PI/2),a));col.push(...(r<=NA?Y:K).toArray())}
            pos.push(...at(1,0),.277,.015,0);col.push(...K.toArray(),...Y.toArray());const R=NA+NB+1,tip=R*NT;
            for(let r=0;r<R;r++)for(let j=0;j<NT;j++){const a=r*NT+j,b=r*NT+(j+1)%NT;if(r<R-1)ix.push(a,a+NT,b+NT,a,b+NT,b);else ix.push(a,tip,b);if(!r)ix.push(a,b,tip+1)}
            const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(ix);g.computeVertexNormals();return g})();
        const mkH=()=>{const b=new THREE.Group(),roll=new THREE.Group();b.add(roll);
          roll.add(pt(SPH(.055,12,10),mW,0,0,0,2.1,.85,.95),pt(gN,mW,.165,.012,0),pt(gH,mW,.26,.018,0,1.35,.85,.9),new THREE.Mesh(gB,mB),new THREE.Mesh(gT,mW));
          [-1,1].forEach(sd=>roll.add(pt(gE,mI,.275,.023,sd*.02)));
          const wings=[-1,1].map(sd=>{const sh=new THREE.Group();sh.position.set(0,.015,sd*.035);sh.scale.z=sd;sh.add(new THREE.Mesh(gI,mW));
            const el=new THREE.Group();el.position.z=.24;el.add(new THREE.Mesh(gO,mG));sh.add(el);roll.add(sh);return [sh,el,sd]});
          b.traverse(m=>{if(m.isMesh)m.castShadow=true});b.scale.setScalar(1.5);b.userData.bird=1;b.userData.swan=1;return [b,roll,wings]};
        /* seven in a V, the leader in front and three to each side, going round a wide circle high over the island, always under the clouds: where something
           tall or the mountain would lift them into the clouds the circle is drawn in, and only then moved off the middle, until it passes clear (a raised wing reaches .65 above the body, a cloud .4 below CH; a lowered one .5 below it). */
        const K=7,O=[];[[0,0],[1,1],[-1,1],[1,-1],[-1,-1],[2,0],[-2,0],[0,2],[0,-2],[2,2],[-2,2],[2,-2],[-2,-2]].forEach(([u,v])=>[.4,.34,.28,.22,.16].forEach(r=>{const R=N*r,x=u*N*.12,z=v*N*.12;O.push({R,x,z,h:flyH(top-.4,a=>[x+Math.cos(a)*R,z+Math.sin(a)*R],2.5,.7,1.1)})}));
        const {R,x:ox,z:oz,h:fh}=O.find(o=>o.h<=CH-1.05)||O.reduce((m,o)=>o.h<m.h?o:m);
        for(let k=0;k<K;k++){const [b,roll,wings]=mkH(),rk=Math.ceil(k/2),sx=-rk*1.05,sz=(k%2?1:-1)*rk*.8;world.add(b);
          anim.push(t=>{const a=t*.00014,cx=ox+Math.cos(a)*R,cz=oz+Math.sin(a)*R,hx=-Math.sin(a),hz=Math.cos(a),f=Math.sin(t*.0055-k*.5),
              wx=sx+Math.sin(t*.0007+k)*.08,wz=sz+Math.cos(t*.0006+k*2)*.08;
            b.position.set(cx+hx*wx-hz*wz,fh+Math.sin(t*.0009+k)*.06-f*.03,cz+hz*wx+hx*wz);b.rotation.y=-Math.atan2(hz,hx);roll.rotation.x=-.1;
            wings.forEach(([sh,el,sd])=>{sh.rotation.x=-sd*f*.55;el.rotation.x=-f*.35})})}}
"""
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true');ap.add_argument('--variant',type=int,choices=[1,2],default=1);a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
for o,n in COMMON+[(ANCHOR,(V1 if a.variant==1 else V2)+ANCHOR)]:
  c=s.count(o)
  if c!=1:sys.exit(f'anchor count {c}: {o[:70]}')
  s=s.replace(o,n)
if a.variant==2:
  # コハクチョウ: a tap shows the card but the skein keeps its V (no scatter)
  o="B.forEach((b,k)=>{const p=rxWP(b)";n="B.forEach((b,k)=>{if(b.userData.swan)return;const p=rxWP(b)"
  if s.count(o)!=1:sys.exit('anchor count %d: rxBirds'%s.count(o))
  s=s.replace(o,n)
for w in ("'#7a5638'",'brown sparrow','sparrows inland'):
  if w in s[s.find('/* ---- birds ---- */'):s.find('/* ---- clouds')]:sys.exit('left over: '+w)
if a.check:print('check ok (variant %d)'%a.variant);sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
