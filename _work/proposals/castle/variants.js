        /* ===== [castle] proposal variants (window.__CV 1..5), after a reference picture of a white fairy-tale castle: four round corner towers with crenellated tops under tall pink cones and pennants,
           a taller square keep with its own cone and flag, a smaller turret behind, white walls with chunky merlons, dark-blue arched windows, an arched gate with a dark wooden door in the front gatehouse
           under a pink cone, pink banners either side of the gate (one with a chevron), round shrubs hugging the base, a couple of round trees, a pale path from the street to the gate, two visitors.
           The gate faces +z (the street side, as the app's own castle). Uses landmark2's helpers: g, add, B, CY, rod, mat, person, tree, hedgeM, anim, lit, winLit, emis, winter, T. ===== */
        const CV=window.__CV|0;
        const P0={stone:'#f7f3ed',band:'#ece5d9',roof:'#f27aa8',win:'#2b4170',wood:'#5e3d27',wood2:'#4a2f1e',ban:'#ef6f9f',crest:'#ffe2a6',flag:'#ff7fb0',gold:'#e0b866',pave:'#ece3d0',
          W:.6,wallH:.32,wallT:.08,tR:.15,tH:[.5,.5],drumH:.08,cR:.19,cH:[.5,.5],roofK:'cone',crenK:'box',merl:[.062,.065],
          kw:.32,kz:-.24,keepH:1.0,kCR:.21,kCH:.56,hall:[.84,.46,.34,-.22],turrets:[[.3,-.47,.075,.86,.1,.32]],
          gate:{W:.4,H:.5,D:.22,z:.6,sw:.32,sh:.44,gw:.15,gh:.25,dR:.07,cR:.12,cH:.34},banS:[.058,.17],
          winK:'arch',ww:.04,wh:.075,tWin:2,wallWin:true,bart:false,bands:false,flagS:1,bush:[.08,.09],trees:[[-.8,-.3,.4],[.8,-.36,.36]]};
        const PV={1:{},
          /* refined: slimmer towers, taller and slimmer cones, the back towers taller than the front ones, a tall keep with little corner bartizans, string courses */
          2:{tR:.128,tH:[.54,.74],cR:.15,cH:[.66,.84],kw:.28,keepH:1.3,kCR:.17,kCH:.86,merl:[.05,.06],drumH:.07,
            turrets:[[.3,-.47,.066,1.06,.085,.46],[-.29,-.45,.056,.84,.074,.38]],gate:{W:.4,H:.54,D:.22,z:.6,sw:.32,sh:.47,gw:.14,gh:.26,dR:.062,cR:.088,cH:.46},bart:true,bands:true,ww:.034,wh:.075},
          /* cute: fat short towers with rounded bell roofs, round merlons, big round windows, a wide low keep, fewer and bigger details */
          3:{tR:.2,tH:[.4,.4],cR:.25,cH:[.42,.42],roofK:'bulb',crenK:'round',wallH:.26,kw:.42,kz:-.22,keepH:.76,kCR:.29,kCH:.5,hall:[.86,.38,.34,-.2],turrets:[],
            gate:{W:.46,H:.44,D:.24,z:.6,sw:.38,sh:.4,gw:.2,gh:.27,dR:.08,cR:.15,cH:.3},banS:[.07,.18],winK:'round',ww:.075,wh:.075,tWin:1,wallWin:false,flagS:1.45,bush:[.11,.12],drumH:.06,merl:[.07,.07]},
          /* colour: pale blush stone, rose roofs */
          4:{stone:'#fbefea',band:'#f3e0da',roof:'#de6f88',win:'#33507a',ban:'#d9657f',flag:'#ea7491',crest:'#fff1d6'},
          /* colour: white stone, blue-grey slate roofs, pink accents kept on the banners and pennants */
          5:{stone:'#f6f4ef',band:'#e6e4de',roof:'#7f95ab',win:'#2c405f',ban:'#e9799f',flag:'#f08cb0'}};
        const Pv=Object.assign({},P0,PV[CV]||{});if(PV[CV]&&PV[CV].gate)Pv.gate=Object.assign({},P0.gate,PV[CV].gate);
        const {W,wallH,wallT,tR,gate:G0}=Pv,GY=.03;
        window.__castleAt.h=Math.max(Pv.keepH+Pv.kCH,Pv.tH[1]+Pv.cH[1]);
        /* ---- stone: a soft white with a faint block pattern (canvas texture, one image, repeats per size) ---- */
        const stoneImg=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const t=c.getContext('2d'),q=rng(0x5ca57e);t.fillStyle='#ffffff';t.fillRect(0,0,128,128);
          for(let r=0;r<8;r++)for(let k=-1;k<4;k++){const x=k*32+(r%2?16:0),v=246+Math.floor(q()*9);t.fillStyle=`rgb(${v},${v-1},${v-3})`;t.fillRect(x+1,r*16+1,30,14)}
          t.fillStyle='rgba(150,135,118,.16)';for(let r=0;r<=8;r++)t.fillRect(0,r*16-1,128,2);for(let r=0;r<8;r++)for(let k=0;k<=4;k++)t.fillRect(k*32+(r%2?16:0)-1,r*16,2,16);return c})();
        const SM=new Map(),stoneMat=(ru,rv)=>{ru=Math.max(.5,Math.round(ru*2)/2);rv=Math.max(.5,Math.round(rv*2)/2);const key=ru+'|'+rv;let m=SM.get(key);
          if(!m){const tx=new THREE.CanvasTexture(stoneImg);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(ru,rv);tx.anisotropy=4;
            m=new THREE.MeshStandardMaterial({color:Pv.stone,map:tx,roughness:.92,flatShading:true});SM.set(key,m)}return m};
        const TS=.4;/* one texture tile = .4 x .4 (8 rows of blocks .05 tall) */
        const SB=(w,h,d,px,py,pz)=>add(new THREE.BoxGeometry(w,h,d),stoneMat(Math.max(w,d)/TS,h/TS),px,py+h/2,pz);
        const SC=(rt,rb,h,n,px,py,pz)=>add(new THREE.CylinderGeometry(rt,rb,h,n),stoneMat(Math.PI*2*rb/TS,h/TS),px,py+h/2,pz);
        /* ---- batches: small repeated parts (merlons, windows) are merged into one mesh per material ---- */
        const BAT=new Map(),put=(key,mt,geo,x,y,z,ry=0)=>{let b=BAT.get(key);if(!b){b={mt,a:[]};BAT.set(key,b)}if(ry)geo.rotateY(ry);geo.translate(x,y,z);if(geo.attributes.uv)geo.deleteAttribute('uv');b.a.push(geo)};
        const flushBat=()=>BAT.forEach(({mt,a})=>{if(a.some(q=>!q.index))a=a.map(q=>q.index?q.toNonIndexed():q);const m=new THREE.Mesh(BGU.mergeGeometries(a),mt);m.castShadow=true;m.receiveShadow=true;g.add(m)});
        const stoneP=mat(Pv.stone),bandM=mat(Pv.band),roofM=mat(Pv.roof,{roughness:.7}),
          winM=lit?mat(winLit,emis):mat(Pv.win,{roughness:.1,metalness:.15})/* glossy glass (<.12): snow never settles on it */;
        /* a merlon: a chunky block, or a rounded stub for the cute castle; its bottom at y */
        const merlon=(x,y,z,ry,dep)=>{const [l,h]=Pv.merl;if(Pv.crenK==='round'){const r=l*.5;put('st',stoneP,new THREE.LatheGeometry([[0,0],[r,0],[r,h*.55],[r*.87,h*.55+r*.5],[r*.5,h*.55+r*.87],[0,h*.55+r]].map(([a,b])=>new THREE.Vector2(a,b)),8),x,y,z)}
          else put('st',stoneP,new THREE.BoxGeometry(l,h,dep),x,y+h/2,z,ry)};
        const crenel=(x0,z0,x1,z1,y,dep,skip)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.max(1,Math.round(L/(Pv.merl[0]*1.85))),ry=Math.atan2(-(z1-z0),x1-x0);for(let q=0;q<n;q++){const f=(q+.5)/n;if(skip&&skip(x0+(x1-x0)*f))continue;merlon(x0+(x1-x0)*f,y,z0+(z1-z0)*f,ry,dep)}};
        const ring=(cx,cz,r,y)=>{const n=Math.max(6,Math.round(Math.PI*2*r/(Pv.merl[0]*1.9)));for(let q=0;q<n;q++){const a=q/n*Math.PI*2;merlon(cx+Math.sin(a)*r,y,cz+Math.cos(a)*r,a,.045)}};
        /* a window: arched (or round), flat, standing .003 proud of the face it is put on; ry turns its front (+z) to the face's outward normal */
        const WG=new Map(),winGeo=(w,h)=>{const k=w+'|'+h+Pv.winK;let geo=WG.get(k);if(!geo){const s=new THREE.Shape();if(Pv.winK==='round')s.absarc(0,h/2,w/2,0,Math.PI*2,false);else{s.moveTo(-w/2,0);s.lineTo(w/2,0);s.lineTo(w/2,h-w/2);s.absarc(0,h-w/2,w/2,0,Math.PI,false);s.lineTo(-w/2,0)}
          geo=new THREE.ShapeGeometry(s,Pv.winK==='round'?12:5);geo.translate(0,0,.0015);WG.set(k,geo)}return geo};/* flat, .0015 proud of the face */
        const win=(x,y,z,ry,w=Pv.ww,h=Pv.wh)=>{put('win',winM,winGeo(w,h).clone(),x,y,z,ry);/* a pale sill under each */if(Pv.winK!=='round')put('band',bandM,new THREE.BoxGeometry(w+.014,.008,.012),x,y-.004,z,ry)};
        const twin=(cx,cz,r,a,y)=>win(cx+Math.sin(a)*r,y,cz+Math.cos(a)*r,a);/* r: the shaft's radius at that height */
        /* a roof: a cone, or a soft bell (lathe) for the cute castle; base at y */
        const roof=(x,y,z,r,h,n=20)=>{let geo;if(Pv.roofK==='bulb'){const pts=[[.9,0],[1,.06],[.98,.2],[.86,.36],[.66,.55],[.42,.73],[.2,.88],[.05,.98],[0,1]].map(([a,b])=>new THREE.Vector2(a*r,b*h));geo=new THREE.LatheGeometry(pts,n);
            add(new THREE.CircleGeometry(r*.9,n).rotateX(Math.PI/2),roofM,x,y,z)}else geo=new THREE.ConeGeometry(r,h,n).translate(0,h/2,0);
          add(geo,roofM,x,y,z);return y+h};
        /* a pennant on a pole standing on a roof tip: the pole starts inside the tip, the flag's edge is on the pole */
        const FG=new Map(),pennant=(x,ytip,z,s=1)=>{s*=Pv.flagS;const ph=.14*s,pb=ytip-.018;CY(.0045*s,.0045*s,ph,5,'#6b6258',x,pb,z);add(new THREE.SphereGeometry(.008*s,8,6),Pv.gold,x,pb+ph+.006*s,z);
          const k=s.toFixed(2);let geo=FG.get(k);if(!geo){const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(.11*s,-.028*s);sh.lineTo(0,-.056*s);geo=new THREE.ShapeGeometry(sh);FG.set(k,geo)}
          const fl=new THREE.Mesh(geo,mat(Pv.flag,{side:THREE.DoubleSide,roughness:.6}));fl.position.set(x,pb+ph-.004*s,z);fl.castShadow=true;g.add(fl);const p0=x*3+z*5;anim.push(t=>{fl.rotation.y=Math.sin(t*.002+p0)*.35+.5})};
        /* a round tower: a stone shaft, a corbelled parapet ring with merlons, a drum and a roof with a pennant */
        const tower=(cx,cz,r,h,cr,ch,o={})=>{const yT=GY+h;SC(r,r*1.04,h-.006,18,cx,GY,cz);CY(r+.024,r,.05,18,bandM,cx,yT-.05,cz);ring(cx,cz,r+.002,yT);
          const dr=Math.min(r*.78,cr*.62);CY(dr,dr,Pv.drumH,16,stoneP,cx,yT,cz);const tip=roof(cx,yT+Pv.drumH,cz,cr,ch);pennant(cx,tip,cz,o.fs||1);
          if(Pv.bands)CY(r*1.04+.008,r*1.04+.008,.018,18,bandM,cx,GY+h*.42,cz);return yT};
        /* ---------------- the lot ---------------- */
        const grassC=winter?'#eef2f6':GR[T.season];B(1.92,.03,1.92,grassC,0,0,0,{},false);
        const GZ=G0.z+G0.D/2,PZ0=GZ+.045;/* the gate's front face, and the portal slab's front */
        B(.24,.012,.955-GZ-.004,Pv.pave,0,GY,(GZ+.004+.955)/2,{},false);/* the pale path from the street to the gate (top .042) */
        /* curtain wall: back, sides, and the front either side of the gatehouse */
        const wz=W;SB(2*W,wallH,wallT,0,GY,-wz);[-1,1].forEach(e=>{SB(wallT,wallH,2*W-.1,e*W,GY,0);const x0=G0.W/2-.01,x1=W;SB(x1-x0,wallH,wallT,e*(x0+x1)/2,GY,wz)});
        const wy=GY+wallH,dep=wallT+.012;crenel(-W+tR,-wz,W-tR,-wz,wy,dep);[-1,1].forEach(e=>{crenel(e*W,-W+tR,e*W,W-tR,wy,dep);crenel(e*(W-tR),wz,e*(G0.W/2+.01),wz,wy,dep)});
        if(Pv.wallWin){[-1,1].forEach(e=>{win(e*(W-.21),GY+.12,wz+wallT/2,0);[-.22,.22].forEach(zz=>win(e*(W+wallT/2),GY+.12,zz,e*Math.PI/2))})}
        /* four round corner towers (front pair, back pair) */
        [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{const cx=a*W,cz=b*W,h=Pv.tH[b>0?0:1],ch=Pv.cH[b>0?0:1];tower(cx,cz,tR,h,Pv.cR,ch);
          const dirs=[Math.atan2(a,0),Math.atan2(0,b),Math.atan2(a,b)],lv=Pv.tWin===1?[.5]:[.34,.66];lv.forEach(f=>dirs.forEach(d=>twin(cx,cz,tR*(1.04-.04*f),d,GY+h*f-Pv.wh/2)))});
        /* the hall behind the courtyard, with the square keep rising from it */
        {const [hw,hh,hd,hz]=Pv.hall,top=GY+hh;SB(hw,hh-.006,hd,0,GY,hz);B(hw+.03,.04,hd+.03,bandM,0,top-.04,hz);
          const kx=x=>Math.abs(x)<Pv.kw/2+.04;crenel(-hw/2,hz+hd/2-.01,hw/2,hz+hd/2-.01,top,.05,kx);crenel(-hw/2,hz-hd/2+.01,hw/2,hz-hd/2+.01,top,.05,kx);
          const xs=Pv.winK==='round'?[-.3,.3]:[-.33,-.23,.23,.33],rows=Pv.winK==='round'?[.12]:[.1,.26];rows.forEach(y=>xs.forEach(x=>win(x,GY+y,hz+hd/2,0)))}
        {const kw=Pv.kw,kz=Pv.kz,yK=GY+Pv.keepH;SB(kw,Pv.keepH-.006,kw,0,GY,kz);B(kw+.04,.045,kw+.04,bandM,0,yK-.045,kz);
          const e2=kw/2-.005;crenel(-e2,kz+e2,e2,kz+e2,yK,.05);crenel(-e2,kz-e2,e2,kz-e2,yK,.05);crenel(-e2,kz-e2+.06,-e2,kz+e2-.06,yK,.05);crenel(e2,kz-e2+.06,e2,kz+e2-.06,yK,.05);
          const dr=Math.min(kw*.36,Pv.kCR*.6);CY(dr,dr,Pv.drumH+.02,18,stoneP,0,yK,kz);const tip=roof(0,yK+Pv.drumH+.02,kz,Pv.kCR,Pv.kCH,22);pennant(0,tip,kz,1.3);
          const hTop=GY+Pv.hall[1],ys=[];for(let y=hTop+.08;y<yK-.12;y+=.16)ys.push(y);
          ys.forEach((y,i)=>{(Pv.winK==='round'||i%2?[0]:[-kw*.22,kw*.22]).forEach(x=>win(x,y,kz+kw/2,0));[-1,1].forEach(e=>win(e*kw/2,y,kz,e*Math.PI/2))});
          /* bartizans: little corbelled turrets on the keep's front corners */
          if(Pv.bart)[-1,1].forEach(e=>{const bx=e*(kw/2+.006),bz=kz+kw/2+.006,b0=yK-.2;add(new THREE.ConeGeometry(.042,.07,12).rotateX(Math.PI),bandM,bx,b0-.035+.001,bz);
            CY(.042,.042,.24,12,stoneP,bx,b0,bz);const t2=roof(bx,b0+.24,bz,.052,.2,12);pennant(bx,t2,bz,.7)})}
        /* the smaller turret(s) behind */
        Pv.turrets.forEach(([x,z,r,h,cr,ch])=>{SC(r,r*1.05,h,14,x,GY,z);CY(r+.016,r,.035,14,bandM,x,GY+h-.035+.001,z);const tip=roof(x,GY+h+.001,z,cr,ch,16);pennant(x,tip,z,.85);twin(x,z,r*(1.05-.05*.66),Math.sign(x)*Math.PI/2,GY+h*.66)});
        /* the gatehouse: a block astride the front wall, a stone portal with an arched opening onto a dark wooden door, merlons, a drum and a pink cone */
        {const {W:gw0,H:gh0,D:gd,z:gz,sw,sh,gw,gh}=G0,top=GY+gh0;SB(gw0,gh0-.006,gd,0,GY,gz);B(gw0+.03,.04,gd+.03,bandM,0,top-.04,gz);
          const e2=gw0/2-.01,f2=gd/2-.01;crenel(-e2,gz+f2,e2,gz+f2,top,.05);crenel(-e2,gz-f2,e2,gz-f2,top,.05);[-1,1].forEach(e=>crenel(e*e2,gz-f2+.05,e*e2,gz+f2-.05,top,.05));
          const s=new THREE.Shape();s.moveTo(-sw/2,0);s.lineTo(sw/2,0);s.lineTo(sw/2,sh);s.lineTo(-sw/2,sh);s.lineTo(-sw/2,0);
          const hole=new THREE.Path();hole.moveTo(-gw/2,0);hole.lineTo(-gw/2,gh-gw/2);hole.absarc(0,gh-gw/2,gw/2,Math.PI,0,true);hole.lineTo(gw/2,0);hole.lineTo(-gw/2,0);s.holes.push(hole);
          const pg=new THREE.ExtrudeGeometry(s,{depth:.045,bevelEnabled:false,curveSegments:10});add(pg,stoneMat(1/TS,1/TS),0,GY,GZ);
          /* the door: dark planks set back in the opening, a few darker seams and an iron ring */
          const dg=new THREE.Shape();dg.moveTo(-gw/2-.004,0);dg.lineTo(gw/2+.004,0);dg.lineTo(gw/2+.004,gh-gw/2);dg.absarc(0,gh-gw/2,gw/2+.004,0,Math.PI,false);dg.lineTo(-gw/2-.004,0);
          add(new THREE.ExtrudeGeometry(dg,{depth:.01,bevelEnabled:false,curveSegments:10}),Pv.wood,0,GY,GZ-.006,{},false);
          [-1,0,1].forEach(q=>B(.005,gh-gw*.62+(q?0:gw*.4),.004,Pv.wood2,q*gw*.27,GY,GZ+.0055,{},false));
          [-1,1].forEach(e=>add(new THREE.TorusGeometry(.011,.0025,5,10),'#3d3a36',e*.022,GY+gh*.42,GZ+.006,{},false));
          /* banners hang flush on the portal either side of the gate, from a gilt rod; the left one carries a gilt chevron */
          const [bw,bh]=Pv.banS,bx=(gw/2+sw/2)/2,by=GY+sh-.045,bz=PZ0;
          const bs=new THREE.Shape();bs.moveTo(-bw/2,0);bs.lineTo(bw/2,0);bs.lineTo(bw/2,-bh);bs.lineTo(0,-bh+bw*.45);bs.lineTo(-bw/2,-bh);bs.lineTo(-bw/2,0);const bg=new THREE.ExtrudeGeometry(bs,{depth:.004,bevelEnabled:false});
          [-1,1].forEach(e=>{add(bg,mat(Pv.ban,{roughness:.8}),e*bx,by,bz+.0003,{},false);rod(e*bx-bw/2-.008,by+.004,bz+.004,e*bx+bw/2+.008,by+.004,bz+.004,.0035,Pv.gold)});
          {const c=new THREE.Shape(),u=bw*.36;c.moveTo(-u,0);c.lineTo(0,-u*.9);c.lineTo(u,0);c.lineTo(u,-u*.5);c.lineTo(0,-u*1.4);c.lineTo(-u,-u*.5);c.lineTo(-u,0);
            add(new THREE.ExtrudeGeometry(c,{depth:.002,bevelEnabled:false}),Pv.crest,-bx,by-bh*.32,bz+.0042,{},false);
            add(new THREE.CircleGeometry(bw*.24,14),Pv.crest,bx,by-bh*.4,bz+.0044,{},false)}
          if(Pv.winK!=='round')win(0,GY+gh+.07,PZ0,0,Pv.ww*.9,Pv.wh*.8);
          const dR=G0.dR;CY(dR,dR,Pv.drumH,16,stoneP,0,top,gz);const tip=roof(0,top+Pv.drumH,gz,G0.cR,G0.cH,18);pennant(0,tip,gz,.9)}
        flushBat();
        /* round shrubs hugging the base of the walls and towers (clear of the path) */
        {const [bh,bd]=Pv.bush,hx=(x0,x1,z)=>{if(x1-x0<.08)return;const m=hedgeM(x1-x0,bh,bd,false,'round');m.position.set((x0+x1)/2,GY,z);g.add(m)},
            hz=(z0,z1,x)=>{if(z1-z0<.08)return;const m=hedgeM(z1-z0,bh,bd,false,'round');m.position.set(x,GY,(z0+z1)/2);m.rotation.y=Math.PI/2;g.add(m)};
          const off=wallT/2+bd*.62,gx=G0.W/2+.02,e0=W-tR*1.04-.02;
          [-1,1].forEach(e=>{if(e<0)hx(-e0,-gx,wz+off);else hx(gx,e0,wz+off);hz(-.08,e0,e*(W+off))});
          [[-1,1],[1,1],[-1,-1],[1,-1]].forEach(([a,b])=>{const an=Math.atan2(a,b),m=hedgeM(bh*1.3,bh,bd,false,'round'),rr=tR*1.04+bd*.55;m.position.set(a*W+Math.sin(an)*rr,GY,b*W+Math.cos(an)*rr);m.rotation.y=an+Math.PI/2;g.add(m)})}
        Pv.trees.forEach(([x,z,h])=>tree(x,z,h,T.season==='秋'?'#e08a3a':winter?'#e9eef2':'#5fae5a'));
        /* two visitors on the path before the gate: the soles (.028 above a figure's origin) on the paving (.042) */
        [[-.045,PZ0+.1,'#e86f9a'],[.05,PZ0+.14,'#4f86b8']].forEach(([x,z,c])=>{const p=person(x,z,c,.85);p.position.y=GY+.012-.028;p.rotation.y=Math.PI})
