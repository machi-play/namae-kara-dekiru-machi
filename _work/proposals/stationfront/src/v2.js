/* [stationfront 2] 木造駅舎: plaster walls over dark weatherboards (下見板) between exposed posts; four wooden sliding doors (引き戸) with a transom; a deep tiled hisashi on wooden arms and braces;
   a wooden name board in a brush hand hung under the eaves, two small lamps over it and a lamp under the hisashi; wooden sash windows; a round clock */
          {const EV=sfHouse('#f4efe2','#9a958c','#4b5058'),WD='#5b3d28',WD2='#47301f',PL=EV-FL;
            /* weatherboards: a dark backing to the height of the waist beam, with the shadow lines of the laps; on the front either side of the doors, and down both side walls */
            const BH=.13;[-1,1].forEach(s=>{sB('boards',.213,BH+.003,.004,WD,s*.2785,FL-.003,FZ+.002,{},false);for(let k=1;k<5;k++)sB('boards',.213,.004,.004,WD2,s*.2785,FL+k*.026,FZ+.006,{},false);
              sB('boards',.004,BH+.003,.354,WD,s*(W/2+.002),FL-.003,SZ-.003,{},false);for(let k=1;k<5;k++)sB('boards',.004,.004,.344,WD2,s*(W/2+.006),FL+k*.026,SZ-.008,{},false)});
            /* posts: the corners and both sides of the doors, from the stone plinth to the eaves; the waist beam across */
            [-1,1].forEach(s=>{sB('post',.024,PL,.024,WD,s*.385,FL,FZ-.002);sB('post',.014,PL,.012,WD,s*.165,FL,FZ+.006)});
            [-1,1].forEach(s=>sB('beam',.199,.009,.006,WD,s*.2705,FL+BH,FZ+.006,{},false));
            /* the doors: four glazed wooden sliding doors on two tracks (引き違い), a sill, a head beam, a transom with upright bars */
            const DO=.158,DT=.27;sB('sill',DO*2,.004,.016,WD,0,FL,FZ+.008,{},false);sfLobby('door glass',DO*2,DT-FL-.004,0,(FL+.004+DT)/2,FZ+.0025);
            const leaf=(a,b,zc)=>{const h=DT-FL-.004,y0=FL+.004,d=.006;[a+.0035,b-.0035].forEach(px=>sB('door',.007,h,d,WD,px,y0,zc));const iw=b-a-.014,cx=(a+b)/2;sB('door',iw,.045,d,WD,cx,y0,zc);sB('door',iw,.008,d,WD,cx,y0+h-.008,zc);sB('door',iw,.004,d,WD,cx,y0+.125,zc)};
            leaf(-DO,-DO+.083,FZ+.0115);leaf(DO-.083,DO,FZ+.0115);leaf(-.079,0,FZ+.0045);leaf(0,.079,FZ+.0045);
            sB('beam',DO*2,.014,.014,WD,0,DT,FZ+.007,{},false);sfPane('transom',DO*2,.026,0,DT+.014+.013,FZ+.002);for(let q=1;q<8;q++)sB('transom bars',.004,.026,.006,WD,-DO+q*DO*2/8,DT+.014,FZ+.0073,{},false);sB('beam',DO*2,.008,.012,WD,0,DT+.04,FZ+.006,{},false);
            /* the hisashi: a tiled slab falling toward the front, eave tiles along its edge, carried on two wooden arms with braces; a lamp hangs under it */
            const HA=Math.atan2(.025,.16),HL=Math.hypot(.16,.025),HT=.012,HY=DT+.048+.015,top=z=>HY-(z-FZ)*.15625,tile=sfTex(.5,HL,(x,Wd,Hd)=>{x.fillStyle=winter?'#eef2f5':'#555b63';x.fillRect(0,0,Wd,Hd);if(winter)return;
              for(let q=0;q<22;q++){const px=(q+.5)*Wd/22,gr=x.createLinearGradient(px-Wd/44,0,px+Wd/44,0);gr.addColorStop(0,'#3a3f46');gr.addColorStop(.35,'#6a7078');gr.addColorStop(.6,'#5a6068');gr.addColorStop(1,'#33383f');x.fillStyle=gr;x.fillRect(px-Wd/44,0,Wd/22,Hd)}
              for(let r=0;r<5;r++){const y0=r*Hd/5,gr=x.createLinearGradient(0,y0,0,y0+Hd/5);gr.addColorStop(0,'rgba(255,255,255,.10)');gr.addColorStop(.8,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(15,17,20,.35)');x.fillStyle=gr;x.fillRect(0,y0,Wd,Hd/5)}},900);
            {const m=new THREE.Mesh(new THREE.BoxGeometry(.5,HT,HL),new THREE.MeshStandardMaterial({map:tile,roughness:.7}));m.rotation.x=HA;m.position.set(0,top(FZ+.08)-HT/2*Math.cos(HA),FZ+.08-HT/2*Math.sin(HA));m.castShadow=m.receiveShadow=true;g.add(m);sfTag(m,'hisashi');
              const e=sAdd('hisashi',new THREE.CylinderGeometry(.0065,.0065,.506,8).rotateZ(Math.PI/2),winter?'#eef2f5':'#3e434a',0,top(FZ+.16)+.0015,FZ+.16-.002,{flatShading:false});
              [-1,1].forEach(s=>{const az=FZ+.074,arm=sAdd('bracket',new THREE.BoxGeometry(.008,.012,.148),WD,s*.165,top(az)-HT/Math.cos(HA)-.006,az);arm.rotation.x=HA;
                const bz=FZ+.11;sRod('bracket',s*.165,FL+.15,FZ+.004,s*.165,top(bz)-HT/Math.cos(HA)-.011,bz,.0045,WD).geometry.rotateY(Math.PI/6)});
              const pz=FZ+.11,py=top(pz)-HT/Math.cos(HA);sRod('lamp',0,py,pz,0,py-.03,pz,.0015,'#2b2e36');sAdd('lamp',new THREE.CylinderGeometry(.004,.014,.01,12),'#2b2e36',0,py-.034,pz,{},false);
              sAdd('lamp',SPH(.008,10,8),lit?'#fff1cf':'#f3efe6',0,py-.043,pz,lit?Object.assign({},emis,{name:'lamp',emissiveIntensity:night?1.5:1.0}):{},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(0,py-.043,pz);sp.scale.setScalar(night?.2:.13);g.add(sp);sfPool(0,FZ+.13,.16,.042)}}
            /* the name board: a wooden board hung under the eaves on two short irons, the name in a brush hand, cut into the board's pale face; two lamps on the eaves light it at dusk and night */
            const NW=.3,NH=.054,NY=top(FZ+.003)+.0015,N=SFNAME;sB('name board',NW,NH,.012,'#5a3a22',0,NY,FZ+.009);[-1,1].forEach(s=>sRod('name board',s*.12,NY+NH,FZ+.009,s*.12,EV,FZ+.009,.0014,'#2b2e36'));
            const btx=sfTex(NW-.008,NH-.008,(x,Wd,Hd)=>{const gr=x.createLinearGradient(0,0,0,Hd);gr.addColorStop(0,'#dcb784');gr.addColorStop(1,'#c99d64');x.fillStyle=gr;x.fillRect(0,0,Wd,Hd);x.strokeStyle='rgba(110,70,35,.22)';x.lineWidth=Math.max(1,Hd*.012);
                for(let i=0;i<11;i++){x.beginPath();const yy=Hd*(.06+i*.09);x.moveTo(0,yy);for(let q=0;q<=16;q++)x.lineTo(Wd*q/16,yy+Math.sin(q*1.3+i*2.1)*Hd*.018);x.stroke()}
                x.strokeStyle='#4a2f1b';x.lineWidth=Hd*.05;x.strokeRect(Hd*.05,Hd*.05,Wd-Hd*.1,Hd-Hd*.1);const ch=[...N.full],sp=ch.length<=2?.9:ch.length<=3?.5:ch.length<=4?.25:.08;
                sfT(x,'2 brush',N.full,Wd/2,Hd*.54,Hd*.74,Wd*.86,'#1f140b',SFBR,'400','center',sp)},4096,SFBR);
            sfFace('name face',btx,NW-.008,NH-.008,0,NY+NH/2,FZ+.015+.0025,0,sfLit('lamp')*2.2,true);
            [-1,1].forEach(s=>{const lx=s*.2,lz=FZ+.05;sRod('lamp',lx,EV,lz,lx,EV-.016,lz,.0015,'#2b2e36');const sh=sAdd('lamp',new THREE.CylinderGeometry(.005,.013,.011,12),'#2b2e36',lx,EV-.0215,lz,{},false);sh.rotation.x=-.5;
              sAdd('lamp',SPH(.006,10,8),lit?'#fff1cf':'#d9d4ca',lx,EV-.026,lz+.003,lit?Object.assign({},emis,{name:'lamp',emissiveIntensity:night?1.4:.9}):{},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(lx,EV-.028,lz+.004);sp.scale.setScalar(night?.12:.08);g.add(sp)}});
            /* wooden sash windows above the boards: a frame, a cross of glazing bars, the pane */
            [-1,1].forEach(s=>{const wx=s*.29,wy=FL+BH+.015,ww=.1,wh=.085;sfPane('window',ww,wh,wx,wy+wh/2,FZ+.002,'#6f8494');sfFrame('window frame',wx,wy,ww,wh,FZ,.006,.009,WD);sB('window frame',.004,wh,.006,WD,wx,wy,FZ+.0073,{},false);
              [-1,1].forEach(e=>sB('window frame',(ww-.004)/2,.004,.006,WD,wx+e*(ww+.004)/4,wy+wh/2-.002,FZ+.0073,{},false))});
            sfClock('clock',-.29,FL+BH+.015+.085+.006+.033,FZ,.022,WD,'#f8f4ea')}
