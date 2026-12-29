        /* ==== [heart2] inside the walk: the inner heart, drawn one of five ways (hv 1-5), with benches, lamps and people on the walk and the two cherry trees moved
           out onto the grass beyond the kerb (in the app they stand in the hedge band). Shape coords (x, y up) as HS; local z = OZ - y. Everything on the walk stands on the flagstone top (Z.top). ==== */
        const HV=window.__HV|0,sea=T.season,Z=window.__HZ,HL=Z.L,Y0=Z.top,REG=[],BL=[];g.userData.heart={HV,REG,BL,OZ,sur:new Set(g.children)};/* sur: the surround's meshes, made above from the app's code */
        if(winter)SURW(g.userData.heart.sur);
        const KB=.7,bedSd=Z.sdS(KB),walkSd=(x,y)=>Math.min(Z.walk(x,y),-bedSd(x,y));/* the bed's outer edge is the app's heart at .7 (the app's bed is .62): a little larger, so it reads from the overview */
        const hp=d=>HL.poly(d,KB),V2=p=>new THREE.Vector2(p[0],p[1]),loc=(x,y)=>[x,OZ-y];
        const shp=(P,hole)=>{const s=new THREE.Shape(P.map(V2));if(hole)s.holes.push(new THREE.Path(hole.map(V2)));return s};
        /* extrude a plan shape from y0 up to y0+h; with a bevel (t: height, s: width) the outline is given pre-shrunk by s, so the footprint is exact */
        const exS=(sh,y0,h,m,nm,bv)=>{const geo=new THREE.ExtrudeGeometry(sh,bv?{depth:h-2*bv.t,bevelEnabled:true,bevelThickness:bv.t,bevelSize:bv.s,bevelSegments:3,curveSegments:1}:{depth:h,bevelEnabled:false,curveSegments:1}).rotateX(-Math.PI/2);
          const o=add(geo,m,0,y0+(bv?bv.t:0),OZ,{},false);o.name=nm;return o};
        const bedZ=(o,nm)=>REG.push({name:nm,kind:"bed",obj:o,lo:-1e-4,hi:9,sdF:bedSd,y0:Y0});
        /* planting textures (canvas): small five-petalled blossoms packed over a ground already tinted with the flower colour, leaves peeking between,
           so that seen from afar the bed keeps the flower's own colour (a green ground would average with red into brown); wrapping; one material per look.
           In winter the bedding is ornamental kale (葉ボタン, Japan's winter bedding plant): frilled rosettes, dusted with snow painted in, so the pattern still shows
           (these meshes are kept out of the app's snow cover, which would whiten them flat) */
        const TXC=new Map(),ptex=(leaf,cols,dens,rep,seed,petal=1,edge=false)=>{const kale=winter&&cols.length&&petal>=.8;const key=[leaf,cols,dens,rep,petal,edge].join();if(TXC.has(key))return TXC.get(key);const S=256,cv=document.createElement('canvas');cv.width=cv.height=S;const x=cv.getContext('2d'),q=rng(seed);
          x.fillStyle=cols.length?mix(cols[0],leaf,.4):leaf;x.fillRect(0,0,S,S);const wrap=(px,py,f)=>{for(const ox of [-S,0,S])for(const oy of [-S,0,S])f(px+ox,py+oy)};
          for(let i=0;i<(cols.length?260:520);i++){const px=q()*S,py=q()*S,r=2+q()*3.2,a=q()*3.14,c=mix(leaf,q()<.5?'#173d12':'#d8f0b8',.12+q()*.22);x.fillStyle=c;wrap(px,py,(u,v)=>{x.beginPath();x.ellipse(u,v,r,r*.55,a,0,6.2832);x.fill()})}
          const n=Math.round(150*dens);for(let i=0;i<n;i++){const px=q()*S,py=q()*S,r=(4.2+q()*2.4)*petal,c=cols[Math.floor(q()*cols.length)],rot=q()*6.28,sh=mix(c,'#000000',.16);
            if(kale){const k2=r*1.5;wrap(px,py,(u,v)=>{x.fillStyle=mix(c,'#cfe0c8',edge?.22:.42);for(let k=0;k<9;k++){const a=rot+k*.698;x.beginPath();x.arc(u+Math.cos(a)*k2*.72,v+Math.sin(a)*k2*.72,k2*.42,0,6.2832);x.fill()}
              x.fillStyle=c;x.beginPath();x.arc(u,v,k2*.62,0,6.2832);x.fill();x.fillStyle=mix(c,'#ffffff',.35);x.beginPath();x.arc(u,v,k2*.28,0,6.2832);x.fill();
              if(edge){/* a little snow caught on the frilled rim, on the side the snow came from */x.strokeStyle='rgba(246,249,252,.95)';x.lineWidth=2.2;x.beginPath();x.arc(u,v,k2*1.02,3.6,5.3);x.stroke()}});continue}
            wrap(px,py,(u,v)=>{x.fillStyle=sh;x.beginPath();x.arc(u+1,v+1.4,r*1.02,0,6.2832);x.fill();x.fillStyle=c;for(let k=0;k<5;k++){const a=rot+k*1.2566;x.beginPath();x.arc(u+Math.cos(a)*r*.52,v+Math.sin(a)*r*.52,r*.5,0,6.2832);x.fill()}
              x.fillStyle=mix(c,'#fff3c4',.55);x.beginPath();x.arc(u,v,r*.26,0,6.2832);x.fill()})}
          if(kale&&!edge)for(let i=0;i<34;i++){const px=q()*S,py=q()*S,r=4+q()*9;x.fillStyle='rgba(244,247,250,.9)';wrap(px,py,(u,v)=>{x.beginPath();x.ellipse(u,v,r,r*.7,q()*3,0,6.2832);x.fill()})}
          const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep,rep);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;
          const m=new THREE.MeshStandardMaterial({map:t,color:'#ffffff',roughness:.9});m.userData.kale=kale;TXC.set(key,m);return m};
        const BOX=ptex(winter?'#4a7444':'#3f7a33',[],0,7,0xb0c5);/* clipped boxwood: small leaves only */
        const stoneM=mat('#ece6dc',{flatShading:false,roughness:.8});
        /* per-season flower colours (real bedding plants for the season) */
        const SC=(c)=>c[{'春':0,'夏':1,'秋':2,'冬':3}[sea]];
        /* ---- the inner heart ---- */
        if(HV===1){/* 毛氈花壇: a low clipped boxwood rim; inside, nested flat hearts, each a step higher toward the middle — white band, pink band, red heart, a small white heart at the centre.
             The nested hearts are the bed's heart scaled about a point a little below its middle, so each band is about as wide at the cleft and the point as at the sides.
             Winter has three looks (HW, the page's 冬A/B/C), in the same winter surround (green hedges with snow caps, the walk trodden clear); in all three the box rim stays green with a snow cap:
             A 葉ボタンの毛氈: the nested hearts in ornamental kale — deep red-purple, pink, red, white in the middle — snow caught only on the rosettes' rims;
             B 雪のパルテール: low clipped box lines (green, snow-capped) draw the nested hearts: snow in the outer band, red kale in the next, snow in the middle heart;
             C 冬の灯り: A with strings of warm-white and pink bulbs at the foot of each step; they glow at night */
          const HW=winter?Math.max(1,window.__HW|0):0,hsc=f=>HL.P0.map(p=>[p[0]*KB*f,(p[1]+.15)*KB*f-.15*KB]),P=[hp(.036),hsc(.72),hsc(.51),hsc(.22)];
          /* hsc(f) offset inward by d (the same heart, scaled by KB*f about the point that hsc scales about) */
          const hso=(f,d)=>HL.poly(d,KB*f,-.15*KB*(1-f)/(1-KB*f)),SNM=mat(SNW,{flatShading:false,roughness:.95});
          /* a snow cap along the top of a box line: a narrower band set .005 into it, its top .006-.008 above */
          const cap=(sh,top,nm)=>{const m=exS(sh,top-.005,.012,SNM,nm,{t:.003,s:.003});m.userData.nosnow=1;REG.push({name:nm,kind:'bed',obj:m,lo:-1e-4,hi:9,sdF:bedSd,y0:top-.005})};
          const rim=exS(shp(hp(.004),hp(.04)),Y0,.06,BOX,'rim',{t:.01,s:.004});bedZ(rim,'rim');if(HW){rim.userData.nosnow=1;cap(shp(hp(.013),hp(.031)),Y0+.06,'rimcap')}
          if(HW===2){/* every part stands on the bed: snow in the outer band, a box line, red kale, a box line, snow in the middle heart */
            const W=.028,line=(f,nm)=>{const r=exS(shp(hso(f,.003),hso(f,W-.003)),Y0,.06,BOX,nm,{t:.006,s:.003});r.userData.nosnow=1;bedZ(r,nm);cap(shp(hso(f,.009),hso(f,W-.009)),Y0+.06,nm+'cap')};
            const snow=(sh,h,nm)=>{const m=exS(sh,Y0,h,SNM,nm);m.userData.nosnow=1;bedZ(m,nm)};
            snow(shp(hp(.036),hsc(.72)),.028,'snow0');line(.72,'line0');line(.45,'line1');snow(shp(hso(.45,W)),.03,'snow1');
            bedZ(exS(shp(hso(.72,W),hsc(.45)),Y0,.045,ptex('#6f8f68',['#8e1a3e','#8e1a3e','#a8355a'],1.25,3.6,0x63,1.7,true),'kale'),'kale')}
          else{const C=HW?['#6e1f4a','#d0679b','#8e1a3e','#efe9d8']:SC([['#fff8f0','#f7a1bb','#dc3150'],['#fffaf2','#ff86a8','#d8263f'],['#fff0c4','#f39a3a','#c8283a'],['#f3efe4','#e8a9bd','#c45a72']]),LF='#4f8f3e',top=i=>Y0+.04+.006*i;
            P.forEach((Q,i)=>{const c=C[HW?i:i===3?0:i];bedZ(exS(shp(Q),Y0,top(i)-Y0,HW?ptex('#6f8f68',[c,c,mix(c,'#ffffff',.2)],1.25,3.6,0x61+i,1.7,true):ptex(LF,[c,c,c,mix(c,'#ffffff',.3)],3.4,6,0x51+i),'band'+i),'band'+i)});
            if(HW===3){/* the light strings: small bulbs on each band right along the foot of the next step (and inside the rim), warm white and pink in turn; they glow at night */
              /* points just outside an inner heart's outline, every st along it */
              const ring=(Q,off,st)=>{const out=[];let a=0;for(let k=0;k<Q.length;k++){const p0=Q[k],p1=Q[(k+1)%Q.length];a+=Math.hypot(p1[0]-p0[0],p1[1]-p0[1])}const iv=Math.max(3,Math.round(a/st));
                HL.along(Q,a/iv).pts.forEach(p=>{let nx=p.ty,ny=-p.tx;const inn=(x,y)=>{let c=false;for(let s2=0,t2=Q.length-1;s2<Q.length;t2=s2++){const A=Q[s2],B2=Q[t2];if((A[1]>y)!==(B2[1]>y)&&x<(B2[0]-A[0])*(y-A[1])/(B2[1]-A[1])+A[0])c=!c}return c};
                  if(inn(p.x+nx*off,p.y+ny*off)){nx=-nx;ny=-ny}out.push([p.x+nx*off,p.y+ny*off])});return out};
              const BR=.0065;[[hp(.044),0,'#fff1cf'],[P[1],0,'#ff9ec0'],[P[2],1,'#fff1cf'],[P[3],2,'#ff9ec0']].forEach(([Q,lo,c],j)=>{const gs=[];
                (j?ring(Q,BR+.004,.024):HL.along(HL.poly(.044+BR+.004,KB),.024).pts.map(p=>[p.x,p.y])).forEach(([x,y])=>{const [lx,lz]=loc(x,y),gm=SPH(BR,8,6);gm.translate(lx,top(lo)+BR,lz);gs.push(gm);
                  if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(lx,top(lo)+BR,lz);sp.scale.setScalar(.05);g.add(sp)}});
                const m=add(BGU.mergeGeometries(gs),mat(c,{emissive:c,emissiveIntensity:lit?1.8:.35,flatShading:false}),0,0,0,{},false);m.name='bulbs'+j;REG.push({name:'bulbs'+j,kind:'bed',obj:m,lo:-1e-4,hi:9,sdF:bedSd,y0:top(lo)})})}}
        }
        else if(HV===2){/* a crisp clipped boxwood heart outline, flat-topped, filled with one colour of low flowers mounded slightly toward the middle */
          const rim=exS(shp(hp(.004),hp(.054)),Y0,.1,BOX,'rim',{t:.006,s:.004});bedZ(rim,'rim');
          const c=SC(['#f0638f','#dc2f48','#d8452c','#c45a72']),LF=winter?'#5d8a55':'#4c8b3a';
          const f=exS(shp(hp(.07)),Y0,.07,ptex(LF,[c,c,mix(c,'#ffffff',.3),mix(c,'#000000',.08)],winter?1.3:2.3,6,0x77),'fill',{t:.022,s:.016});bedZ(f,'fill')}
        else if(HV===3){/* roses planted in rows that follow the heart: deep red outside, rose, pale pink in the middle; bark mulch, a low boxwood rim. Winter: pruned canes */
          const rim=exS(shp(hp(.004),hp(.032)),Y0,.044,BOX,'rim',{t:.008,s:.004});bedZ(rim,'rim');
          const mul=exS(shp(hp(.032)),Y0,.016,ptex('#6a4630',['#5a3a26','#7d5a40'],1.6,6,0x3a,.5),'mulch');bedZ(mul,'mulch');const MT=Y0+.016;
          const GB=new Map(),acc=(c,gm)=>{if(!GB.has(c))GB.set(c,[]);GB.get(c).push(gm.index?gm.toNonIndexed():gm)},q=rng(T.seed^0x705e);
          const rows=[[.074,.082,'#b3122e'],[.158,.08,'#e04a6a'],[.24,.078,'#f6b3c6']];const pts=[];
          const LV=sea==='夏'?'#3f7d34':sea==='秋'?'#4a7a33':'#47853a',R=.03,room=(x,y)=>pts.every(p=>Math.hypot(p[0]-x,p[1]-y)>=2*R+.006);
          /* along each row, a bush only where it keeps clear of every bush already planted (rows close in at the point and the cleft) */
          rows.forEach(([d,st,c])=>HL.along(hp(d),st).pts.forEach(p=>{if(room(p.x,p.y))pts.push([p.x,p.y,c])}));if(room(0,-.02))pts.push([0,-.02,'#f6b3c6']);
          pts.forEach(([x,y,c])=>{const [lx,lz]=loc(x,y);BL.push({x,y,r:R,grp:'rose'});
            if(winter){/* pruned to knee height: four or five canes from the crown */for(let k=0;k<5;k++){const a=q()*6.28,lean=.12+q()*.15,h=.05+q()*.03,gm=new THREE.CylinderGeometry(.0028,.004,h,5);gm.translate(0,h/2,0);gm.rotateZ(Math.cos(a)*lean);gm.rotateX(Math.sin(a)*lean);gm.translate(lx,MT,lz);acc('#6b4a35',gm)}return}
            const gm=SPH(R,9,7);gm.scale(1,.82,1);gm.translate(lx,MT+R*.82-.004,lz);acc(q()<.5?LV:mix(LV,'#6aa84f',.25),gm);
            const nb=sea==='夏'?4:sea==='秋'?6:9;for(let k=0;k<nb;k++){const a=q()*6.28,e=.35+q()*.9,rr=.0105+q()*.003,bx=lx+Math.cos(a)*Math.cos(e)*R*.95,bz=lz+Math.sin(a)*Math.cos(e)*R*.95,by=MT+R*.82-.004+Math.sin(e)*R*.82;
              const b=SPH(rr,8,6);b.scale(1,.75,1);b.translate(bx,by,bz);acc(c,b);const ce=SPH(rr*.55,8,6);ce.scale(1,.7,1);ce.translate(bx,by+rr*.42,bz);acc(mix(c,'#000000',.18),ce)}});
          GB.forEach((gs,c)=>{const m=add(BGU.mergeGeometries(gs),c,0,0,0,{flatShading:false,roughness:.75},true);m.name='roses'})}
        else if(HV===4){/* a mown lawn heart (stripes) raised a little, a border of flower clumps in two alternating colours on dark soil, a pale stone edging */
          const ed=exS(shp(hp(0),hp(.022)),Y0,.03,stoneM,'edging');bedZ(ed,'edging');
          const soil=exS(shp(hp(.022),hp(.1)),Y0,.012,mat(winter?'#6d5a4a':'#5e4231',{flatShading:false,roughness:.95}),'soil');bedZ(soil,'soil');
          const LW=(()=>{const S=256,cv=document.createElement('canvas');cv.width=cv.height=S;const x=cv.getContext('2d'),q=rng(0x1a3);const a=winter?'#9fbf86':'#86c15a',b=winter?'#93b47b':'#74ae4b';
            for(let i=0;i<8;i++){x.fillStyle=i%2?a:b;x.fillRect(0,i*32,S,32)}for(let i=0;i<2600;i++){x.fillStyle=mix(q()<.5?a:b,q()<.5?'#2f5a1f':'#e4f5c8',.18);x.fillRect(q()*S,q()*S,1.4,3)}
            const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2.2,2.2);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return new THREE.MeshStandardMaterial({map:t,roughness:.95})})();
          const lawn=exS(shp(hp(.1)),Y0,.026,LW,'lawn',{t:.006,s:.006});bedZ(lawn,'lawn');
          const C=SC([['#e8456b','#f7a1bb'],['#d8263f','#ff86a8'],['#f08a24','#ffd23f'],['#c45a72','#efe6da']]),ST=Y0+.012,R=.026;
          const cl=[];HL.along(hp(.061),.057).pts.forEach(p=>{if(cl.every(q=>Math.hypot(q.x-p.x,q.y-p.y)>=2*R+.004))cl.push(p)});
          cl.forEach((p,i)=>{const [lx,lz]=loc(p.x,p.y),c=C[i%2],gm=SPH(R,14,10);gm.scale(1,.62,1);gm.translate(lx,ST+R*.62-.003,lz);
            const m=add(gm,ptex(winter?'#6f9a62':'#4f8f3e',[c,c,mix(c,'#ffffff',.3)],2.4,3.2,0x99+i%2,.8),0,0,0,{},true);m.name='clump';BL.push({x:p.x,y:p.y,r:R,grp:'border'})})}
        else if(HV===5){/* a mosaic of real flower clumps set close in a hexagonal grid on soil (like the begonia flower carpet): a red frame two clumps wide, a pale field, a pink heart with a red heart in it at the middle */
          const ed=exS(shp(hp(0),hp(.018)),Y0,.024,stoneM,'edging');bedZ(ed,'edging');const soil=exS(shp(hp(.018)),Y0,.01,mat('#5e4231',{flatShading:false,roughness:.95}),'soil');bedZ(soil,'soil');
          const C=SC([['#fff8f0','#e0314f','#f59bb6'],['#fffaf2','#d8263f','#ff86a8'],['#fff0c4','#c8283a','#f39a3a'],['#f3efe4','#c45a72','#e8a9bd']]),ST=Y0+.01,SP=.046,R=.0225,mid=Z.sdS(.36),core=Z.sdS(.17);
          const GB=new Map();let n=0;for(let r=-12;r<=12;r++)for(let k=-10;k<=10;k++){const x=k*SP+(r&1?SP/2:0),y=-.05+r*SP*.866,d=bedSd(x,y);if(d<.018+R+.004)continue;
            const c=d<.11?C[1]:core(x,y+.02)>0?C[1]:mid(x,y+.03)>0?C[2]:C[0];BL.push({x,y,r:R,grp:'mosaic'});const [lx,lz]=loc(x,y),gm=SPH(R,12,8);gm.scale(1,.6,1);gm.rotateY(n++*1.7);gm.translate(lx,ST+R*.6-.003,lz);if(!GB.has(c))GB.set(c,[]);GB.get(c).push(gm)}
          GB.forEach((gs,c)=>{const m=add(BGU.mergeGeometries(gs),ptex(winter?'#6f9a62':'#4f8f3e',[c,c,mix(c,'#ffffff',.3)],2.6,3.4,0x5c,.8),0,0,0,{},true);m.name='clumps'})}
        g.children.forEach(o=>{if(o.material&&!Array.isArray(o.material)&&o.material.userData.kale)o.userData.nosnow=1});
        /* ---- on the walk ---- */
        const onW=(o,nm,kind)=>REG.push({name:nm,kind,obj:o,lo:.01,hi:9,sdF:walkSd,y0:Y0});
        const PG=HV===3||HV===4;/* the pergola (with its own bench) stands beside the left lobe, on the far side from the close-up view, on the rose and lawn hearts only */
        /* globe lamps standing on a small foot on the paving */
        (PG?[[-.3,.39],[.3,.39]]:[[-.45,-.45],[-.3,.39],[.3,.39]]).forEach(([px,pz],i)=>{const o=new THREE.Group();o.position.set(px,Y0,pz);g.add(o);const P=(geo,c,y,ox={})=>{const m=new THREE.Mesh(geo,c.isMaterial?c:mat(c,ox));m.position.y=y;m.castShadow=true;o.add(m);return m};
          P(new THREE.CylinderGeometry(.024,.028,.014,10),'#3b404b',.007);P(new THREE.CylinderGeometry(.012,.016,.4,6),'#3b404b',.214);P(SPH(.03,12,8),lit?winLit:'#eef1f5',.43,lit?emis:{});
          if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,Y0+.43,pz);sp.scale.setScalar(.5);g.add(sp)}onW(o,'lamp'+i,'lamp')});
        /* benches on the walk with people seated on them (feet on the paving) */
        (PG?[[.525,-.25,-1]]:[[-.525,-.25,1],[.525,-.25,-1]]).forEach(([px,pz,ry],n)=>{const b=new THREE.Group();b.position.set(px,Y0,pz);b.rotation.y=ry;g.add(b);
          const s1=new THREE.Mesh(new THREE.BoxGeometry(.26,.018,.065),mat('#a8733f'));s1.position.y=.085;const s2=new THREE.Mesh(new THREE.BoxGeometry(.26,.065,.014),mat('#a8733f'));s2.position.set(0,.13,-.034);
          [-1,1].forEach(e=>{const l=new THREE.Mesh(new THREE.BoxGeometry(.018,.076,.055),mat('#5a4a3c'));l.position.set(e*.11,.038,0);b.add(l)});s1.castShadow=s2.castShadow=true;b.add(s1,s2);
          (n?[-1,1]:[1]).forEach(e=>{const sc=.85,p=sitter(0,.094+.012*sc,0,e<0?'#d9534f':'#3d78b0',sc,0);b.add(p);p.position.set(e*.055,.094,-.008)});onW(b,'bench'+n,'bench')});
        /* the pergola over a bench beside the left lobe: vines (as now) on the lawn heart, climbing roses on the rose heart; the other three have none, so the heart reads alone */
        if(PG){const pg=new THREE.Group();pg.position.set(-.5,Y0,-.25);pg.rotation.y=1;g.add(pg);const W2='#a8733f',P=(geo,c,x,y,z,o)=>{const m=new THREE.Mesh(geo,mat(c,o||{}));m.position.set(x,y,z);m.castShadow=true;pg.add(m);return m};
          [[-.16,-.075],[.16,-.075],[-.16,.075],[.16,.075]].forEach(([x,z])=>P(new THREE.BoxGeometry(.028,.34,.028),W2,x,.17,z));[-1,1].forEach(e=>P(new THREE.BoxGeometry(.38,.026,.026),W2,0,.353,e*.075));for(let r=0;r<6;r++)P(new THREE.BoxGeometry(.018,.018,.2),W2,-.167+r*.0668,.375,0);
          if(!winter){const vq=rng(T.seed^0x7e1),fl=HV===3&&sea!=='夏'?(sea==='秋'?'#e04a6a':'#f27a98'):null;for(let n=0;n<32;n++)P(SPH(.02,8,6).scale(1.4,.55,1),fl&&n%4===0?fl:n%3?'#6fae4f':'#8cc96a',-.16+vq()*.32,.395,(vq()-.5)*.15,{flatShading:false});
            [[-.16,.075],[.16,.075],[.16,-.075]].forEach(([x,z])=>{for(let n=0;n<7;n++)P(SPH(.017,8,6),fl&&n%3===1?fl:'#6fae4f',x+(vq()-.5)*.03,.04+n*.045,z+(vq()-.5)*.026,{flatShading:false})})}
          P(new THREE.BoxGeometry(.26,.018,.065),'#a8733f',0,.085,-.02);[-1,1].forEach(e=>P(new THREE.BoxGeometry(.018,.076,.055),'#5a4a3c',e*.11,.038,-.02));P(new THREE.BoxGeometry(.26,.065,.014),'#a8733f',0,.13,-.052);onW(pg,'pergola','pergola')}
        /* people strolling on the walk: feet on the flagstones */
        {const up=new THREE.Group();up.position.y=Y0-.028;g.add(up);
          [[-.64,.08,'#9fc3e8',.72],[-.58,.15,'#ffb3c7',.68],[.62,.15,'#d8b4e8',.74],[.02,.6,'#7fb3e8',.74],[-.24,-.46,'#f2a65a',.74],...(PG?[]:[[.26,-.47,'#e86f9a',.74]])].forEach(([px,pz,c,sc],i)=>{const p=person(px,pz,c,sc,up);onW(p,'walker'+i,'person')})}
        /* the two cherry trees on the grass outside the kerb, in the corners either side of the way in */
        {const t0=g.children.length;tree(-.76,.76,.46);tree(.76,.76,.44);g.children.slice(t0).forEach((o,i)=>{o.position.y=.03;/* on the grass, not in the slab */REG.push({name:'tree'+i,kind:'tree',obj:o,lo:.0,hi:9,sdF:Z.out,y0:.03})})}
