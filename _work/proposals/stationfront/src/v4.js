/* [stationfront 4] 妻入りの駅舎: the entrance in a bay brought forward under its own gable (切妻の妻面), the name board and the clock in the gable;
   a porch roof (車寄せ風) on two posts over the doors and the ramp, a lamp hanging in it; wood-framed glazed doors with a transom; the main roof in red-brown tiles */
          {const EV=sfHouse('#f6f1e6','#a9a296','#8e3b2f'),GR='#2f4a3d',TR='#efe9dd',RC=winter?'#e9edf1':'#8e3b2f',N=SFNAME,BZ=FZ+.1,BW=.2,BT=EV+.006;
            /* the bay: its plinth (in front of the house's own), its walls up into the main roof */
            sB('bay',BW*2+.02,FL-.042,BZ+.01-(FZ+.01),'#a9a296',0,.042,(FZ+.01+BZ+.01)/2);sB('bay',BW*2,BT-FL,BZ-FZ,'#f6f1e6',0,FL,(FZ+BZ)/2);
            /* the gable over it: a triangular end wall carried back into the main roof, a trim band at its foot, two roof slabs, barge boards and a ridge cap */
            const GH=.133,GW=BW+.015,GZ0=SZ+.005,GZ1=BZ+.008;{const s=new THREE.Shape([new THREE.Vector2(-GW,0),new THREE.Vector2(GW,0),new THREE.Vector2(0,GH)]),e=new THREE.ExtrudeGeometry(s,{depth:GZ1-GZ0,bevelEnabled:false});sAdd('gable',e,'#f6f1e6',0,BT,GZ0)}
            sB('gable',GW*2,.008,.006,'#7a5a44',0,BT,GZ1+.003,{},false);
            const ga=Math.atan2(GH,GW),gl=Math.hypot(GW,GH),gt=.014,ext=.035;[-1,1].forEach(s=>{const L=gl+ext+.01,sc=(-.01+gl+ext)/2,bx=s*Math.cos(ga)*sc,by=BT+GH-Math.sin(ga)*sc,cx=bx+s*Math.sin(ga)*gt/2,cy=by+Math.cos(ga)*gt/2,zf=GZ1+.012+(s>0?.0025:0),zb=GZ0+(s>0?.0025:0);
              const sl=sAdd('gable roof',new THREE.BoxGeometry(L,gt,zf-zb),RC,cx,cy,(zb+zf)/2);sl.rotation.z=-s*ga;
              const bb=sAdd('barge',new THREE.BoxGeometry(L,.022,.006),TR,bx+s*Math.sin(ga)*.001,by-Math.cos(ga)*.004,zf+.003,{},false);bb.rotation.z=-s*ga});
            sAdd('gable roof',new THREE.CylinderGeometry(.008,.008,GZ1+.023-GZ0+.0025,8).rotateX(Math.PI/2),RC,0,BT+GH+gt/Math.cos(ga)-.002,(GZ0-.0025+GZ1+.023)/2,{flatShading:false});
            /* the name board in the gable: dark green with a gilt rule, the name in cream and the romaji under it; lit from within at dusk and night; the clock above it */
            const SWd=.236,SHd=.05,SY=BT+.008;sB('sign box',SWd,SHd,.008,GR,0,SY,GZ1+.004);
            const tx=sfTex(SWd-.006,SHd-.006,(x,Wd,Hd)=>{x.fillStyle=GR;x.fillRect(0,0,Wd,Hd);x.strokeStyle='#c9a85a';x.lineWidth=Hd*.04;x.strokeRect(Hd*.07,Hd*.07,Wd-Hd*.14,Hd-Hd*.14);const M=Wd*.08;
              if(N.ro){sfT(x,'4 kanji',N.full,Wd/2,Hd*.4,Hd*.48,Wd-2*M,'#f3ead2',SFG,'700','center',.12);sfT(x,'4 romaji',N.ro.toUpperCase(),Wd/2,Hd*.775,Hd*.17,Wd*.62,'#e6d6a8',SFL,'700','center',.25)}
              else sfT(x,'4 kanji',N.full,Wd/2,Hd*.52,Hd*.6,Wd-2*M,'#f3ead2',SFG,'700','center',.12)},4096,SFG);
            sfFace('sign face',tx,SWd-.006,SHd-.006,0,SY+SHd/2,GZ1+.008+.0025,0,sfLit('box')*.9,true);
            sfClock('clock',0,BT+.093,GZ1,.02,GR);
            /* the doors in the bay's front: green wood frames, a mullion, a transom; the lobby behind */
            const DO=.13,DT=.262;sfLobby('door glass',DO*2,DT+.028-FL,0,(FL+DT+.028)/2,BZ+.0025);sfPane('transom',DO*2,.018,0,DT+.008+.009,BZ+.0045);
            sfFrame('door frame',0,FL,DO*2,DT+.028-FL,BZ,.01,.012,GR,{noBottom:true});sB('door frame',DO*2,.008,.011,GR,0,DT,BZ+.0055,{},false);sB('door frame',.012,DT-FL-.014,.011,GR,0,FL+.014,BZ+.0055,{},false);sB('door frame',DO*2,.014,.011,GR,0,FL,BZ+.0055,{},false);
            [-.0035,.0035].forEach(px=>{sRod('handle',px,FL+.08,BZ+.0145,px,FL+.13,BZ+.0145,.0018,'#c9a85a');[.085,.125].forEach(h=>{sAdd('handle',new THREE.BoxGeometry(.0025,.0025,.003),'#c9a85a',px,FL+h,BZ+.012,{},false).rotation.z=Math.PI/4})});
            /* the porch: two slabs of the red roof from a low ridge, its front gable boarded, on two posts with stone bases and three beams; a lamp hangs from the ridge */
            const PZ0=BZ,PZ1=BZ+.22,PR=.36,PE=.30,PW=.245,pa=Math.atan2(PR-PE,PW),pl=Math.hypot(PW,PR-PE),pt=.012,under=x=>PR-Math.abs(x)*(PR-PE)/PW-pt/Math.cos(pa);
            [-1,1].forEach(s=>{const mx=s*PW/2,my=(PR+PE)/2,sl=sAdd('porch roof',new THREE.BoxGeometry(pl,pt,PZ1-PZ0+.0025),RC,mx-s*Math.sin(pa)*pt/2,my-Math.cos(pa)*pt/2,(PZ0+PZ1)/2+(s>0?.00125:-.00125));sl.rotation.z=-s*pa});
            sAdd('porch roof',new THREE.CylinderGeometry(.007,.007,PZ1-PZ0+.01,8).rotateX(Math.PI/2),RC,0,PR+.002,(PZ0+PZ1)/2,{flatShading:false});
            const PX=.2,BTo=under(PX),PB=.016,PZp=PZ1-.012;[-1,1].forEach(s=>{sB('porch beam',PB,PB,PZp-PB/2-PZ0+.005,TR,s*PX,BTo-PB,(PZ0-.005+PZp-PB/2)/2);sCY('porch post',.011,.011,BTo-PB-.048,12,TR,s*PX,.048,PZp,{flatShading:false});sB('porch post',.032,.006,.032,'#b9b2a4',s*PX,.042,PZp,{},false)});
            sB('porch beam',PX*2+PB,PB,PB,TR,0,BTo-PB,PZp);
            {const s=new THREE.Shape([new THREE.Vector2(-PX-PB/2,0),new THREE.Vector2(PX+PB/2,0),new THREE.Vector2(0,under(0)-BTo)]),e=new THREE.ExtrudeGeometry(s,{depth:.006,bevelEnabled:false});sAdd('porch gable',e,TR,0,BTo,PZp+PB/2-.006)}
            {const pz=(PZ0+PZp)/2,py=under(0);sRod('lamp',0,py,pz,0,py-.035,pz,.0015,'#2b2e36');sAdd('lamp',new THREE.CylinderGeometry(.004,.014,.01,12),'#2b2e36',0,py-.039,pz,{},false);
              sAdd('lamp',SPH(.008,10,8),lit?'#fff1cf':'#f3efe6',0,py-.048,pz,lit?Object.assign({},emis,{name:'lamp',emissiveIntensity:night?1.5:1.0}):{},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(0,py-.048,pz);sp.scale.setScalar(night?.2:.13);g.add(sp);sfPool(0,pz+.02,.2,.042)}}
            /* the house's own front either side of the bay: framed windows */
            [-1,1].forEach(s=>{const wx=s*.3,wy=FL+.095,ww=.1,wh=.11;sfPane('window',ww,wh,wx,wy+wh/2,FZ+.002,'#7d93a3');sfFrame('window frame',wx,wy,ww,wh,FZ,.007,.009,GR);sB('window frame',.005,wh,.006,GR,wx,wy,FZ+.0073,{},false);sB('sill',ww+.026,.006,.016,'#d9d4ca',wx,wy-.013,FZ+.008)})}
