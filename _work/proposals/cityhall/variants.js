          /* ===== [cityhall] proposal variants (window.__HV 1..4) and lettering (window.__SG 0..4). Uses the hall branch's own helpers: g, add, B, sign, car, tree, path, hedgeM, treeM, mat ===== */
          const HV=window.__HV|0,SG=window.__SG|0;
          const CY=(rt,rb,h,n,c,px,py,pz,o,sh)=>add(new THREE.CylinderGeometry(rt,rb,h,n),c,px,py+h/2,pz,o,sh);/* as landmark2's CY */
          /* a standing figure, its feet at py (landmark2's person, with the legs starting at the origin so it stands on whatever it is put on) */
          const person=(px,pz,col,sc=.8,ry=0,py=.02)=>{const p=new THREE.Group();p.userData.person=1;p.position.set(px,py,pz);p.rotation.y=ry;const lg=mat(mix(col,'#2b2e36',.55));
            [-1,1].forEach(e=>{const l=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6),lg);l.position.set(e*.014*sc,.025*sc,0);l.castShadow=true;p.add(l)});
            const b=new THREE.Mesh(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col));b.position.y=.085*sc;const h=new THREE.Mesh(SPH(.032*sc,10,8),mat('#f1c9a5'));h.position.y=.168*sc;b.castShadow=h.castShadow=true;p.add(b,h);g.add(p);return p};
          const wall='#f7f7f4',trim='#ebece8',cor='#e4e1d8',pave='#e9e6df',kerb='#f2f0eb',stoneW='#efede7',
            winC=lit?winLit:'#6fb3e2',winO=lit?emis:{roughness:.1,metalness:.1}/* glass: glossy (<.12), so the snow never settles on it */,
            grass=winter?'#eef2f6':(T.season==='秋'?'#9cbf5a':'#8cc463'),crown=T.season==='秋'?'#d9883a':'#5fae5a';
          /* ---------- building parts ---------- */
          /* a row of windows on one face. f: {ax:'z'|'x', at, s:+1|-1}; a0..a1 the span along the face */
          const winRow=(f,a0,a1,yb,fh,o={})=>{const ww=o.ww||.085,wh=o.wh||fh*.56,pitch=o.pitch||.13,n=Math.max(1,Math.round((a1-a0)/pitch)),sp=(a1-a0)/n,y=yb+(o.sill??fh*.24);
            for(let i=0;i<n;i++){const c=a0+(i+.5)*sp;if(o.skip&&o.skip(c))continue;
              if(f.ax==='z'){B(ww,wh,.012,winC,c,y,f.at+f.s*.003,winO,false);B(ww+.018,.012,.026,trim,c,y-.012,f.at+f.s*.008,{},false);if(o.mull)B(.006,wh-.004,.004,'#ffffff',c,y+.002,f.at+f.s*.0105,{},false)}
              else{B(.012,wh,ww,winC,f.at+f.s*.003,y,c,winO,false);B(.026,.012,ww+.018,trim,f.at+f.s*.008,y-.012,c,{},false);if(o.mull)B(.004,wh-.004,.006,'#ffffff',f.at+f.s*.0105,y+.002,c,{},false)}}};
          /* a white block of nf storeys with rows of windows on all four sides; skipF(f,face,c) leaves a window out */
          const block=(x0,x1,z0,z1,y0,nf,fh,o={})=>{const H=nf*fh;B(x1-x0,H,z1-z0,o.wall||wall,(x0+x1)/2,y0,(z0+z1)/2);
            if(o.cornice!==false)B(x1-x0+.04,.035,z1-z0+.04,o.cor||cor,(x0+x1)/2,y0+H,(z0+z1)/2);
            for(let f=0;f<nf;f++){const yb=y0+f*fh,sk=(face)=>c=>o.skip?o.skip(f,face,c):false,wo=Object.assign({},o.win||{},{skip:null});
              if(!(o.noFace||[]).includes('f'))winRow({ax:'z',at:z1,s:1},x0+.03,x1-.03,yb,fh,Object.assign({},wo,{skip:sk('f')}));
              if(!(o.noFace||[]).includes('b'))winRow({ax:'z',at:z0,s:-1},x0+.03,x1-.03,yb,fh,Object.assign({},wo,{skip:sk('b')}));
              if(!(o.noFace||[]).includes('l'))winRow({ax:'x',at:x0,s:-1},z0+.05,z1-.05,yb,fh,Object.assign({},wo,{skip:sk('l')}));
              if(!(o.noFace||[]).includes('r'))winRow({ax:'x',at:x1,s:1},z0+.05,z1-.05,yb,fh,Object.assign({},wo,{skip:sk('r')}));
              if(f&&o.ledge!==false)B(x1-x0+.012,.014,.022,trim,(x0+x1)/2,yb-.007,z1+.004,{},false)}
            return y0+H+(o.cornice!==false?.035:0)};
          /* rooftop plant room: a box with a louvre band */
          const penthouse=(px,pz,w,d,y0,h=.11)=>{B(w,h,d,'#eceeef',px,y0,pz);B(w+.02,.016,d+.02,cor,px,y0+h,pz);for(let i=0;i<4;i++)B(w*.6,.006,.006,'#c9ccd0',px,y0+h*.35+i*.016,pz+d/2+.003,{},false)};
          /* glass entrance doors in a frame */
          const doors=(cx,zf,w,h)=>{B(w,h-.004,.012,winC,cx,.035,zf+.003,winO,false);const n=Math.round(w/.08);for(let u=0;u<=n;u++)B(.01,h,.018,'#f4f4f2',cx-w/2+u*w/n,.035,zf+.0075,{},false);B(w+.02,.018,.024,'#f4f4f2',cx,.035+h,zf+.0075,{},false)};
          /* flag on a pole: the national flag (red disc both faces) or a plain prefecture / city flag */
          const flag=(fx,fz,fy,L=.5,kind=0)=>{add(new THREE.CylinderGeometry(.006,.009,L,6),'#c8ccd1',fx,fy+L/2,fz);add(new THREE.SphereGeometry(.011,8,6),'#d6b24a',fx,fy+L+.005,fz);
            const col=kind===0?'#ffffff':kind===1?'#2e6db0':'#f6f4ee',fl=B(.15,.1,.004,col,fx+.08,fy+L-.115,fz,{},false);fl.userData.nosnow=1;
            const mc=kind===0?'#d23b3b':kind===1?'#ffffff':'#2a8a5a';[.0035,-.0035].forEach(o=>{const d=new THREE.Mesh(kind===2?new THREE.RingGeometry(.016,.026,20):new THREE.CircleGeometry(kind===1?.022:.028,24),mat(mc,{side:THREE.DoubleSide}));d.position.set(0,0,o);fl.add(d)});
            const ph=fx*7;anim.push(t=>{fl.rotation.y=Math.sin(t*.003+ph)*.12})};
          /* ---------- forecourt parts ---------- */
          const planterHedge=(x0,x1,pz,d=.09,ax='x')=>{const L=x1-x0;if(ax==='x'){B(L,.05,d,kerb,(x0+x1)/2,.02,pz);const m=hedgeM(L-.012,.065,d-.014);m.position.set((x0+x1)/2,.07,pz);g.add(m)}
            else{B(d,.05,L,kerb,pz,.02,(x0+x1)/2);const m=hedgeM(L-.012,.065,d-.014);m.rotation.y=Math.PI/2;m.position.set(pz,.07,(x0+x1)/2);g.add(m)}};
          const ptree=(px,pz,h=.42,sq=.2)=>{B(sq,.04,sq,kerb,px,.02,pz);B(sq-.04,.042,sq-.04,grass,px,.02,pz,{},false);const tm=treeM(crown,hash('hall'+px+pz)%997,h);if(tm){tm.position.set(px,.062,pz);g.add(tm)}};
          const ltree=(px,pz,h=.42)=>{const tm=treeM(crown,hash('hl'+px+pz)%997,h);if(tm){tm.position.set(px,.034,pz);g.add(tm)}};/* on a lawn (top .034) */
          const lawn=(x0,x1,z0,z1)=>{B(x1-x0,.014,z1-z0,grass,(x0+x1)/2,.02,(z0+z1)/2,{},false)};
          const bench=(px,pz,ry,py=.02)=>{const b=new THREE.Group();b.position.set(px,py,pz);b.rotation.y=ry;g.add(b);const M=(w,h,d,c,x2,y2,z2)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(c));m.position.set(x2,y2+h/2,z2);m.castShadow=true;m.receiveShadow=true;b.add(m)};
            M(.2,.014,.055,'#c58f55',0,.035,0);[-1,1].forEach(e=>M(.012,.035,.045,'#4b5057',e*.08,0,0))};
          const glamp=(px,pz,py=.02)=>{CY(.016,.018,.012,8,'#24272d',px,py,pz);CY(.008,.01,.34,8,'#24272d',px,py+.012,pz);add(new THREE.SphereGeometry(.03,14,10),lit?winLit:'#f6f6f3',px,py+.38,pz,lit?emis:{flatShading:false});
            if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,py+.38,pz);sp.scale.setScalar(.4);g.add(sp)}};
          const bollard=(px,pz)=>{CY(.012,.012,.07,8,'#2d3036',px,.02,pz);add(new THREE.CylinderGeometry(.0125,.0125,.014,8),lit?winLit:'#d8dadc',px,.097,pz,lit?emis:{});if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,.097,pz);sp.scale.setScalar(.14);g.add(sp)}};
          const fountain=(fx,fz,R=.14)=>{[[0,R],[0,-R],[R,0],[-R,0]].forEach(([a,b])=>B(a?.03:2*R+.03,.06,a?2*R+.03:.03,'#e2dfd8',fx+a,.02,fz+b));
            B(2*R-.03,.037,2*R-.03,lit?'#3d6a86':'#7fc4e6',fx,.02,fz,{roughness:.1},false);B(.05,.05,.05,'#e2dfd8',fx,.02,fz);/* still water (<.12): no snow on it */
            const jm=new THREE.MeshStandardMaterial({color:'#e6f6ff',transparent:true,opacity:.6,roughness:.1}),jt=new THREE.Mesh(new THREE.ConeGeometry(.02,.15,10,1,true),jm);jt.position.set(fx,.145,fz);g.add(jt);
            anim.push(t=>{const u=.85+Math.sin(t*.004)*.15;jt.scale.set(1,u,1);jt.position.y=.07+.075*u})};
          /* asphalt (top .024) with white bay lines; cars stand on it */
          const asph=(x0,x1,z0,z1,c='#8d9096')=>B(x1-x0,.004,z1-z0,c,(x0+x1)/2,.02,(z0+z1)/2,{roughness:.9},false);
          const bays=(x0,x1,z0,z1,n,cols)=>{const w=(x1-x0)/n;for(let u=0;u<=n;u++)B(.008,.0015,(z1-z0)*.9,'#f4f4f4',x0+u*w,.024,z0+(z1-z0)*.45,{},false);B(x1-x0,.0015,.008,'#f4f4f4',(x0+x1)/2,.024,z0+.004,{},false);
            cols.forEach((c2,u)=>{if(c2)car(x0+w*(u+.5),z0+(z1-z0)*.5,Math.PI,c2)})};
          /* ---------- lettering ---------- */
          const FS={sans:'600 $px "Noto Sans JP","Hiragino Sans","Yu Gothic","IPAGothic",sans-serif',serif:'600 $px "Noto Serif JP","Hiragino Mincho ProN","Yu Mincho","IPAMincho",serif'};
          /* a character as solid geometry: the glyph is drawn to a small canvas and every row of ink becomes a box (rows that match are merged), extruded to the given depth -
             real raised letters with sides and a shadow, not a printed board */
          const GLY=window.__GLY||(window.__GLY=new Map());
          const glyphGeo=(ch,font,h,dep,res=80)=>{const key=[ch,font,res].join('|');let R=GLY.get(key);
            if(!R){const c=document.createElement('canvas');c.width=c.height=res;const t=c.getContext('2d');t.fillStyle='#fff';t.textAlign='center';t.textBaseline='middle';t.font=font.replace('$',Math.round(res*.9));t.fillText(ch,res/2,res/2+res*.05);
              const d=t.getImageData(0,0,res,res).data,on=(i,j)=>d[(j*res+i)*4+3]>120,rects=[];let open=new Map();
              for(let j=0;j<res;j++){const nx=new Map();let s=-1;for(let i=0;i<=res;i++){const v=i<res&&on(i,j);if(v&&s<0)s=i;if(!v&&s>=0){const k2=s+','+i,r=open.get(k2);if(r){r.j1=j+1;nx.set(k2,r)}else{const r2={a:s,b:i,j0:j,j1:j+1};rects.push(r2);nx.set(k2,r2)}s=-1}}open=nx}
              R={rects,res};GLY.set(key,R)}
            const gs=R.rects.map(r=>new THREE.BoxGeometry((r.b-r.a)/R.res*h,(r.j1-r.j0)/R.res*h,dep).translate(((r.a+r.b)/2/R.res-.5)*h,(.5-(r.j0+r.j1)/2/R.res)*h,dep/2));
            return gs.length?BGU.mergeGeometries(gs):null};
          /* a word of raised letters; vertical: top to bottom. Returns a group, letters' backs on z=0 */
          const word=(txt,font,h,dep,col,o={})=>{const grp=new THREE.Group(),ch=[...txt],step=h*(1+(o.track??.2)),m=mat(col,Object.assign({flatShading:true,roughness:.45,metalness:.25},o.mo||{}));
            ch.forEach((c,i)=>{const geo=glyphGeo(c,font,h,dep);if(!geo)return;const me=new THREE.Mesh(geo,m);me.castShadow=true;me.receiveShadow=true;const off=(i-(ch.length-1)/2)*step;if(o.vertical)me.position.y=-off;else me.position.x=off;grp.add(me)});return grp};
          /* a canvas with the word drawn soft (for the halo light behind the letters at night, and the thin shadow by day) */
          const softTex=(txt,font,w,h,lh,track,blur,col,vertical)=>{const s=600/Math.max(w,h),c=document.createElement('canvas');c.width=Math.round(w*s);c.height=Math.round(h*s);const t=c.getContext('2d');t.filter=`blur(${blur}px)`;t.fillStyle=col;t.textAlign='center';t.textBaseline='middle';t.font=font.replace('$',Math.round(lh*s*.9));
            const ch=[...txt],step=lh*s*(1+track);ch.forEach((q,i)=>{const off=(i-(ch.length-1)/2)*step;if(vertical)t.fillText(q,c.width/2,c.height/2+off+lh*s*.05);else t.fillText(q,c.width/2+off,c.height/2+lh*s*.05)});const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;return tx};
          /* channel letters on a fascia (front face at fz, centre fx,fy): standing .004 off the face, with a thin soft shadow by day and a warm halo on the wall behind them at night */
          const fasciaLetters=(fx,fy,fz,lh,col,font=FS.sans,track=.28)=>{const w=word('市役所',font,lh,.007,col,{track});w.userData.mount=1;w.position.set(fx,fy,fz+.004);g.add(w);const W=lh*(3+2*track)+lh*.8,H=lh*1.8;
            if(lit){const m=new THREE.Mesh(new THREE.PlaneGeometry(W,H),new THREE.MeshBasicMaterial({map:softTex('市役所',font,W,H,lh,track,7,'#ffd9a0'),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.95}));m.position.set(fx,fy,fz+.0015);g.add(m)}
            else{const m=new THREE.Mesh(new THREE.PlaneGeometry(W,H),new THREE.MeshBasicMaterial({map:softTex('市役所',font,W,H,lh,track,3,'rgba(40,30,20,.32)'),transparent:true,depthWrite:false}));m.position.set(fx+lh*.04,fy-lh*.06,fz+.0012);g.add(m)}
            return w};
          /* granite with the name cut into it: speckled stone, the letters sunk (a lit lower-right edge, a shaded upper-left edge, dark ink in the cut).
             returns {map, emap}: emap is the same face washed by a light from the ground (for night) */
          const carved=(w,h,txt,o)=>{const s=1400,c=document.createElement('canvas');c.width=Math.max(32,Math.round(w*s));c.height=Math.max(32,Math.round(h*s));const t=c.getContext('2d'),r=rng(hash(txt+w+h+o.base));
            t.fillStyle=o.base;t.fillRect(0,0,c.width,c.height);for(let i=0;i<c.width*c.height/14;i++){t.fillStyle=r()<.5?o.sp1:o.sp2;t.globalAlpha=.25+r()*.35;const q=.6+r()*1.6;t.fillRect(r()*c.width,r()*c.height,q,q)}t.globalAlpha=1;
            const ch=[...txt],lh=o.lh*s,step=lh*(1+o.track),fnt=o.font.replace('$',Math.round(lh*.92));t.font=fnt;t.textAlign='center';t.textBaseline='middle';
            const at=i=>{const off=(i-(ch.length-1)/2)*step+(o.shift||0)*s;return o.vertical?[c.width/2,c.height/2+off]:[c.width/2+off,c.height/2]},e=Math.max(1,lh*.035);
            ch.forEach((q,i)=>{const [px,py]=at(i);t.fillStyle=o.hi;t.fillText(q,px+e,py+e);t.fillStyle=o.lo;t.fillText(q,px-e*.7,py-e*.7);t.fillStyle=o.ink;t.fillText(q,px,py)});
            const map=new THREE.CanvasTexture(c);map.colorSpace=THREE.SRGBColorSpace;
            const c2=document.createElement('canvas');c2.width=c.width;c2.height=c.height;const t2=c2.getContext('2d');t2.drawImage(c,0,0);t2.globalCompositeOperation='multiply';const gr=t2.createLinearGradient(0,c.height,0,0);gr.addColorStop(0,'#ffffff');gr.addColorStop(.55,'#8a8a8a');gr.addColorStop(1,'#3a3a3a');t2.fillStyle=gr;t2.fillRect(0,0,c.width,c.height);
            const emap=new THREE.CanvasTexture(c2);emap.colorSpace=THREE.SRGBColorSpace;return {map,emap}};
          /* a stone block whose front and back faces carry the carving (one box, so no board is laid over it) */
          const stone=(w,h,d,px,py,pz,txt,o,ry=0)=>{const {map,emap}=carved(w,h,txt,o),side=mat(o.base,{roughness:.75}),face=new THREE.MeshStandardMaterial(Object.assign({map,roughness:.6,flatShading:true},lit?{emissive:'#ffe2b8',emissiveMap:emap,emissiveIntensity:.5}:{}));
            const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[side,side,side,side,face,o.back?face:side]);m.position.set(px,py+h/2,pz);m.rotation.y=ry;m.castShadow=m.receiveShadow=true;g.add(m);return m};
          const uplight=(px,pz,py=.02)=>{B(.024,.008,.016,'#2d3036',px,py,pz,{},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,py+.03,pz);sp.scale.setScalar(.18);g.add(sp)}};
          const GRAN={base:'#b4b3ad',sp1:'#8e8d88',sp2:'#dddcd6',hi:'#d9d8d2',lo:'#6e6d69',ink:'#2c2b29'},GRAND={base:'#4a4c51',sp1:'#2f3034',sp2:'#6f7178',hi:'#8a8c92',lo:'#1d1e21',ink:'#e9e2cf'};
          /* the lettering set chosen with ?sg. ctx: fascia {x,y,z,w,h}, drive {x,z} (by the drive, facing the street), plate {x,z} (a gate pillar's spot), the colours of the building */
          const letters=(ctx)=>{const F=ctx.fascia,D=ctx.drive;
            if(SG===0){/* today's: a printed board on the fascia, and the white pillar with the name printed in blue */
              {const sg=sign('市役所','#ffffff','#1f4fa0',F.w*.62,F.h*.8);sg.position.set(F.x,F.y,F.z+.002)}
              if(D){const px=D.x,pz=D.z;B(.08,.38,.06,'#f4f4f1',px,.02,pz);const c=document.createElement('canvas');c.width=64;c.height=192;const t=c.getContext('2d');t.fillStyle='#ffffff';t.fillRect(0,0,64,192);t.fillStyle='#2f6fbf';t.font='bold 46px sans-serif';t.textAlign='center';t.textBaseline='middle';['市','役','所'].forEach((ch,i)=>t.fillText(ch,32,34+i*62));const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;
                [1,-1].forEach(sd=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(.06,.18),new THREE.MeshStandardMaterial({map:tx,roughness:.6}));m.position.set(px,.27,pz+sd*.0305);if(sd<0)m.rotation.y=Math.PI;g.add(m)})}
              return}
            if(SG===1||SG===4)fasciaLetters(F.x,F.y,F.z,F.h*.56,'#4a3828');
            if(SG===2&&D){/* a low dark granite plinth across the corner of the drive, the name cut into its face (filled pale), lit from the ground */
              B(.4,.025,.13,'#d8d5cd',D.x,.02,D.z);stone(.36,.11,.08,D.x,.045,D.z,'市役所',Object.assign({},GRAND,{lh:.062,track:.32,font:FS.serif}));[-.1,.1].forEach(u=>uplight(D.x+u,D.z+.054,.045))}
            if(SG===3&&ctx.plate){/* 門標: a stone gate pillar at the drive with a slim cast-bronze plate, the name top to bottom in raised polished letters; a small lamp above */
              const P=ctx.plate;B(.13,.025,.13,'#d8d5cd',P.x,.02,P.z);B(.1,.34,.1,'#c9c6bd',P.x,.045,P.z);B(.12,.02,.12,'#bdbab1',P.x,.385,P.z);
              B(.056,.22,.008,'#5a4330',P.x,.12,P.z+.05,{roughness:.5,metalness:.25});B(.046,.21,.003,'#6e5440',P.x,.125,P.z+.054,{roughness:.5,metalness:.25},false);
              const w=word('市役所',FS.serif,.044,.003,'#c7a56a',{vertical:true,track:.42,mo:{roughness:.35,metalness:.3}});w.userData.mount=1;w.position.set(P.x,.23,P.z+.0555);g.add(w);
              B(.044,.01,.026,'#2d3036',P.x,.35,P.z+.063,{},false);/* a small hood light over the plate */
              if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(P.x,.34,P.z+.07);sp.scale.setScalar(.2);g.add(sp)}}
            if(SG===4&&D){/* a tall pale granite stele, the name cut top to bottom on both faces, on a low base, lit from the ground */
              B(.16,.025,.17,'#d8d5cd',D.x,.02,D.z+.02);stone(.1,.44,.07,D.x,.045,D.z,'市役所',Object.assign({},GRAN,{lh:.07,track:.42,vertical:true,font:FS.serif,shift:.0,back:true}));uplight(D.x-.03,D.z+.07,.045);uplight(D.x+.03,D.z+.07,.045)}};
          /* ---------- the variants ---------- */
          B(1.98,.02,1.98,pave,0,0,0,{roughness:.95},false);for(let u=-8;u<=8;u++){if(u*.11>.29)continue;/* joints in the paving (not under the car park) */B(.004,.001,1.96,'#dcd8cf',u*.11,.02,0,{},false);B(Math.min(1.96,1.27),.001,.004,'#dcd8cf',-.98+.635,.02,u*.11,{},false)}
          const FH=.2,big=HV===2,green=HV===3,tall=HV===4;
          const X0=-.92,X1=.2,Z0=-.9,Z1=-.34,EX=tall?-.36:-.08,EW=big?.3:.26,W0=X1,W1=.92,WZ0=-.86,WZ1=-.4;
          /* ---- main block ---- */
          let top,crownY;
          if(!tall){top=block(X0,X1,Z0,Z1,.02,3,FH,{skip:(f,fc,c)=>(fc==='f'&&f===0&&Math.abs(c-EX)<EW/2+.07)||(fc==='f'&&big&&Math.abs(c-EX)<EW/2+.07)||(fc==='r'&&f<2),win:{mull:true}});
            penthouse(-.46,-.64,.36,.24,top);crownY=top+.13}
          else{/* a three-storey base, two floors set back behind a terrace, and a central tower over the entrance: three steps up */
            const t1=block(X0,X1,Z0,Z1,.02,3,FH,{skip:(f,fc,c)=>(fc==='f'&&f===0&&Math.abs(c-EX)<EW/2+.07)||(fc==='r'&&f<2),win:{mull:true}});
            const a0=X0+.1,a1=X1-.1,b0=Z0+.07,b1=Z1-.12,t2=block(a0,a1,b0,b1,t1,2,FH,{cor:'#e9e6de',ledge:false,win:{mull:true,pitch:.12}});
            /* pilasters up the set-back floors */for(let u=0;u<=8;u++)B(.016,2*FH-.002,.018,'#ffffff',a0+.012+u*(a1-a0-.024)/8,t1,b1+.009,{},false);
            /* planters along the terrace edge */planterHedgeAt(a0,EX-.2,Z1-.04,t1);planterHedgeAt(EX+.2,a1,Z1-.04,t1);
            const c0=EX-.2,c1=EX+.2,d0=-.8,d1=b1-.06,t3=block(c0,c1,d0,d1,t2,1,FH,{cor:'#e6e3da',ledge:false,win:{pitch:.1,ww:.06,mull:true}});
            for(let u=0;u<=4;u++)B(.014,FH*.9-.002,.016,'#ffffff',c0+.01+u*(c1-c0-.02)/4,t2,d1+.008,{},false);
            B(.2,.08,.12,'#eceeef',EX,t3,(d0+d1)/2-.02);B(.22,.014,.14,cor,EX,t3+.08,(d0+d1)/2-.02);top=t1;crownY=t3+.1;
            if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(EX,t3+.04,d1+.02);sp.scale.setScalar(.45);g.add(sp)}}
          window.__hallAt.h=crownY;
          /* the right end above the wing: windows on the top floor only */if(!tall)winRow({ax:'x',at:X1,s:1},Z0+.05,Z1-.05,.02+2*FH,FH,{mull:true});else winRow({ax:'x',at:X1,s:1},Z0+.05,Z1-.05,.02+2*FH,FH,{mull:true});
          /* ---- wing (council chamber): two storeys of tall windows; the national flag on its roof ---- */
          const wTop=block(W0,W1,WZ0,WZ1,.02,2,FH,{noFace:['l'],win:{ww:.07,wh:FH*.7,sill:FH*.15,pitch:.115}});
          if(green){/* a planted roof: sedum, a low hedge along the edge, two small trees */
            B(W1-W0-.04,.01,WZ1-WZ0-.04,grass,(W0+W1)/2,wTop,(WZ0+WZ1)/2,{},false);planterHedgeAt(W0+.04,W1-.24,WZ1-.07,wTop+.01);
            ltreeAt(W0+.14,(WZ0+WZ1)/2-.04,wTop+.01,.3);ltreeAt(W1-.12,WZ0+.12,wTop+.01,.26)}
          flag(.66,-.7,wTop,.48,0);
          /* ---- entrance ---- */
          const CW=big?.66:.46,CD=big?.6:.38,CH=big?.44:.3,CZ0=big?Z1+.05:Z1;
          if(big){/* a full-height glass entrance hall standing out of the block, under a tall canopy on four round columns that reaches over the drive; stone-faced fascia; steps and a ramp */
            const AW=EW+.14;B(AW,3*FH+.02,.05,'#f4f4f2',EX,.02,Z1+.025);B(AW-.05,3*FH-.04,.012,winC,EX,.04,Z1+.05+.003,winO,false);
            for(let u=0;u<=4;u++)B(.012,3*FH-.02,.016,'#f8f8f6',EX-(AW-.05)/2+u*(AW-.05)/4,.03,Z1+.06,{},false);for(let f=1;f<3;f++)B(AW-.06,.012,.0155,'#f8f8f6',EX,.02+f*FH,Z1+.06,{},false);
            B(AW+.03,.03,.08,cor,EX,.02+3*FH+.02,Z1+.03);
            /* three broad steps up to the doors */[0,1,2].forEach(i=>B(CW-.06-i*.04,.012,.12-i*.035,'#e4e1da',EX,.02+i*.012,CZ0+.06+.1-i*.0175));
            B(CW,.035,CD,'#f6f6f3',EX,CH,CZ0+CD/2);B(CW+.016,.1,.035,'#ddd6c9',EX,CH-.045,CZ0+CD-.01,{roughness:.7});
            [-1,1].forEach(e=>[CZ0+.2,CZ0+CD-.06].forEach(cz=>CY(.02,.02,CH-.045-.02,14,'#f9f9f7',EX+e*(CW/2-.06),.02,cz)));
            if(lit)[-1,1].forEach(e=>{const sp=new THREE.Sprite(glowMat);sp.position.set(EX+e*.16,CH-.02,CZ0+CD*.5);sp.scale.setScalar(.32);g.add(sp)});
            doors(EX,Z1+.05,EW,.2)}
          else{/* porte-cochère: a canopy on two square columns over the glass doors, the name on its fascia */
            B(CW+.04,.015,.22,'#ecebe6',EX,.02,Z1+.11);B(CW,.035,CD,'#f6f6f3',EX,CH,Z1+CD/2);B(CW+.012,.1,.03,'#fbfbf9',EX,CH-.045,Z1+CD-.008);
            [-1,1].forEach(e=>B(.05,CH-.065,.05,'#f9f9f7',EX+e*(CW/2-.045),.02,Z1+CD-.05));
            if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(EX,CH-.03,Z1+CD*.5);sp.scale.setScalar(.3);g.add(sp)}
            doors(EX,Z1,EW,.2)}
          const fasZ=CZ0+CD+(big?.0075:.007),fasY=CH+(big?.005:.005);
          /* ---- drive and car park ---- */
          const DX0=EX-.16,DX1=EX+.16,PX0=.32,PX1=.95,PZ0=-.31;
          B(DX1-DX0,.003,.99-(CZ0+.22),'#d2ccc1',EX,.02,(CZ0+.22+.99)/2,{roughness:.9},false);/* the drive: granite setts from the street to the canopy */
          for(let q=CZ0+.26;q<.98;q+=.08)B(DX1-DX0-.01,.0008,.004,'#c3bcb0',EX,.023,q,{},false);
          asph(PX0,PX1,PZ0,.99);
          bays(PX0+.02,PX1-.02,PZ0+.01,PZ0+.37,4,green?['#e0453c','','#3a78d6','']:tall?['#e0453c','#3a78d6','','#f4f4f4']:['#e0453c','#3a78d6','#f4f4f4','']);
          planterHedge(PX0-.02,PX1-.01,WZ1+.055,.08);
          /* the strip between the drive and the car park */
          {const sx0=DX1+.02,sx1=PX0-.02,cx=(sx0+sx1)/2;B(sx1-sx0,.03,.5,kerb,cx,.02,.36);B(sx1-sx0-.03,.004,.47,grass,cx,.05,.36,{},false);/* a raised bed: kerb, then the grass on top */
            if(sx1-sx0>.3){ltreeAt(cx,.48,.054,.36);bench(cx,.18,Math.PI,.054)}else{const m=hedgeM(.1,.05,.06);m.position.set(cx,.054,.22);g.add(m)}}
          /* ---- forecourt ---- */
          const signCtx={fascia:{x:EX,y:fasY,z:fasZ,w:CW,h:.1},drive:{x:(DX1+PX0)/2,z:.82},plate:{x:(DX1+PX0)/2,z:.82}};
          if(!green){
            const L0=-.95,L1=DX0-.03;/* the plaza left of the drive */
            const fx=tall?-.78:-.6;fountain(fx,.3,tall?.1:.14);
            if(!big)ptree(-.84,-.15);ptree(-.84,.7);
            planterHedge(-.92,-.56,.9);planterHedge(-.935,Math.min(DX0-.04,EX-(EW+.14)/2-.03),Z1+.07);if(tall)planterHedge(DX1+.03,PX0-.03,Z1+.07);
            bench(fx,.6,Math.PI);if(!tall)bench(-.58,-.08,0);glamp(L1-.02,.36);glamp(L1-.02,.78);glamp(-.93,.32);glamp(.95,.62);
            if(big){/* three flags in a row at the side of the entrance (national, prefecture, city) and a pair of bollard lights along the walk */
              B(.36,.012,.08,'#d9d6ce',-.74,.02,-.14);[-.86,-.74,-.62].forEach((fx2,i)=>flag(fx2,-.14,.032,.66,[1,0,2][i]));
              [.2,.44,.68].forEach(q=>{bollard(DX0-.02,q)})}}
          else{/* more green: lawns with trees round the edge, a pergola with a bench, the walks kept paved, street trees in front of the car park */
            const L1=DX0-.03;
            lawn(-.95,-.72,-.28,.96);lawn(-.72,L1,.56,.96);lawn(-.72,L1-.02,-.28,-.06);
            fountain(-.5,.25,.12);
            [[-.8,-.16],[-.8,.2],[-.8,.52],[-.78,.8],[-.54,.76]].forEach(([a,b],i)=>ltree(a,b,i%2?.4:.46));
            planterHedge(-.72,L1-.02,.52,.06);planterHedge(-.7,L1-.04,-.03,.06);
            {/* pergola with climbing green over a bench */const px=-.36,pz=-.17;[-1,1].forEach(a=>[-1,1].forEach(b=>B(.016,.24,.016,'#8a6a4a',px+a*.1,.034,pz+b*.06)));
              for(let i=0;i<5;i++)B(.014,.012,.17,'#8a6a4a',px-.09+i*.045,.274,pz);[-1,1].forEach(b=>B(.24,.012,.014,'#8a6a4a',px,.286,pz+b*.06));
              if(!winter){const m=hedgeM(.22,.028,.15);m.position.set(px,.298,pz);g.add(m)}}
            bench(-.5,.46,Math.PI);glamp(L1-.02,.12);glamp(L1-.02,.62);glamp(.95,.62);
            [.44,.63,.8].forEach(a=>{B(.11,.03,.11,kerb,a,.024,.84);B(.08,.03,.08,grass,a,.026,.84,{},false);ltreeAt(a,.84,.056,.32)});
            /* green veil: planter troughs along the main block's floor ledges */
            for(let f=1;f<3;f++){const yb=.02+f*FH;[[X0+.02,EX-EW/2-.08],[EX+EW/2+.08,X1-.02]].forEach(([a,b])=>{B(b-a,.026,.034,'#e9e7e1',(a+b)/2,yb-.002,Z1+.024,{},false);if(!winter){const m=hedgeM(b-a-.01,.026,.028);m.position.set((a+b)/2,yb+.024,Z1+.024);g.add(m)}})}}
          letters(signCtx);
          /* ---- people ---- */
          person(EX-.04,.42,'#e07a5f',.8,Math.PI,.023);person(green?-.5:-.4,green?.4:.68,'#3d78b0',.8,.4);person(EX+.06,CZ0+.28,'#d9a14a',.78,Math.PI,.023);person(.5,.5,'#7a8a9a',.78,-.6,.024);
          function planterHedgeAt(a,b,pz,py){B(b-a,.04,.07,kerb,(a+b)/2,py,pz);const m=hedgeM(b-a-.012,.05,.056);m.position.set((a+b)/2,py+.04,pz);g.add(m)}
          function ltreeAt(px,pz,py,h){if(!h)return;const tm=treeM(crown,hash('ha'+px+pz)%997,h);if(tm){tm.position.set(px,py,pz);g.add(tm)}}
          path('#e3dfd6',.5);
