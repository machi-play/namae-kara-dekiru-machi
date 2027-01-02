/* [stationfront 5] 庇の鼻先に駅名＋袖看板: a deep canopy whose dark fascia carries the name in white at eye level (lit letters at dusk and night) on two slim posts, with down-lights;
   a projecting blade sign (袖看板) at the corner with the name down it, read from along the street; a brick-tile dado; bronze-framed doors with a transom; the clock on the wall over the canopy */
          {const EV=sfHouse('#f2ece0','#a89a88','#6b5a4e'),BR='#4a3f36',FC='#2f3338',N=SFNAME;
            /* brick tiles (a drawn course pattern) either side of the doors, a stone cap */
            const brick=sfTex(.22,.1,(x,Wd,Hd)=>{x.fillStyle='#d9cdbb';x.fillRect(0,0,Wd,Hd);const rh=Hd/7,bw=Wd/6.5;for(let r=0;r<7;r++)for(let q=-1;q<8;q++){const bx=q*bw+(r%2?bw/2:0);x.fillStyle=['#a5583c','#9b5036','#ad6244','#94492f'][(r*3+q*5+8)%4];x.fillRect(bx+2,r*rh+2,bw-4,rh-4)}},1200);
            [-1,1].forEach(s=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.22,.1,.005),new THREE.MeshStandardMaterial({map:brick,roughness:.85}));m.position.set(s*.28,FL+.05,FZ+.0025);m.castShadow=m.receiveShadow=true;g.add(m);sfTag(m,'brick');sB('brick cap',.224,.006,.009,'#d9cfbf',s*.28,FL+.1,FZ+.0045,{},false)});
            /* doors: bronze frames, two pairs, a transom, the lobby behind */
            const DW=.3,DH=.19,TT=.022;sfLobby('door glass',DW,DH+TT,0,FL+(DH+TT)/2,FZ+.003);sfPane('transom',DW,TT-.008,0,FL+DH+.008+(TT-.008)/2,FZ+.0045);
            sfFrame('door frame',0,FL,DW,DH+TT,FZ,.009,.013,BR,{noBottom:true});sB('door frame',DW,.008,.012,BR,0,FL+DH,FZ+.006,{},false);
            [-.075,0,.075].forEach(px=>sB('door frame',px?.008:.012,DH-.014,.012,BR,px,FL+.014,FZ+.006,{},false));sB('door frame',DW,.014,.012,BR,0,FL,FZ+.006,{},false);
            [-.0035,.0035,-.075,.075].forEach(px=>{sRod('handle',px,FL+.08,FZ+.0155,px,FL+.13,FZ+.0155,.0018,'#c9b089');[.085,.125].forEach(h=>{sAdd('handle',new THREE.BoxGeometry(.0025,.0025,.003),'#c9b089',px,FL+h,FZ+.013,{},false).rotation.z=Math.PI/4})});
            /* the canopy: a slab, a deep fascia along its front carrying the name, short returns at its ends, two slim posts, three down-lights */
            const CY0=FL+DH+TT+.015,CD=.18,FH=.058,FT=.016,FY=CY0+.034-FH;sB('canopy',.6,.012,CD,'#e9e4da',0,CY0,FZ+CD/2);[-1,1].forEach(s=>sB('canopy',.012,.022,CD-.006,FC,s*.3,CY0-.005,FZ+CD/2));
            sB('fascia',.612,FH,FT,FC,0,FY,FZ+CD+FT/2);[-1,1].forEach(s=>{sCY('post',.009,.009,CY0-.047,10,FC,s*.28,.047,FZ+CD-.035,{flatShading:false});sB('post',.026,.005,.026,FC,s*.28,.042,FZ+CD-.035,{},false)});
            [-.15,0,.15].forEach(px=>sfDown('downlight',px,CY0,FZ+.09));
            const ftx=sfTex(.6,FH-.008,(x,Wd,Hd)=>{x.fillStyle=lit?'#000000':FC;x.fillRect(0,0,Wd,Hd);const M=Hd*.5;sfT(x,'5 kanji',N.full,Wd/2,Hd*.53,Hd*.68,Wd*.48,'#ffffff',SFG,'700','center',.14);
              if(N.rde&&!N.kana)sfT(x,'5 kana',N.rde,M,Hd*.55,Hd*.24,Wd*.19,'#e8e2d6',SFG,'700','left',.08);if(N.ro)sfT(x,'5 romaji',N.ro+' Station',Wd-M,Hd*.55,Hd*.24,Wd*.19,'#e8e2d6',SFL,'700','right',.04)},4096,SFG);
            {const m=sfFace('fascia face',ftx,.6,FH-.008,0,FY+FH/2,FZ+CD+FT+.0025,0,0);/* at dusk and night the face is the dark fascia with only the letters lit */if(lit){m.material.map=null;m.material.color.set(FC);m.material.emissive=new THREE.Color('#fff4e2');m.material.emissiveMap=ftx;m.material.emissiveIntensity=night?1.2:.9;m.material.needsUpdate=true}}
            /* the blade sign: a box standing out from the wall at the right-hand corner, the name down both faces under a band in the line's colour; lit from within at dusk and night */
            const BX=.37,BW=.016,BD=.07,BH=.19,BY=.19;sB('blade',BW,BH,BD,FC,BX,BY,FZ+BD/2);sB('blade',BW+.004,.006,BD+.004,'#8a8f96',BX,BY+BH,FZ+BD/2,{},false);
            const btx=sfTex(BD-.008,BH-.012,(x,Wd,Hd)=>{x.fillStyle='#ffffff';x.fillRect(0,0,Wd,Hd);x.fillStyle=stc;x.fillRect(0,0,Wd,Hd*.1);const ch=[...N.full],cs=Math.min(Wd*.74,Hd*.82/ch.length);
              ch.forEach((c,i)=>sfT(x,i?'':'5 blade',c,Wd/2,Hd*.13+cs*(i+.5)+(Hd*.84-cs*ch.length)/2,cs,Wd*.84,'#16181c',SFG,'700','center'));window.__sfFit.push({id:'5 blade',t:N.full,s0:cs,s:cs,w:cs*ch.length,maxW:Hd*.84,ok:cs*ch.length<=Hd*.84+.5})},4096,SFG);
            [-1,1].forEach(s=>sfFace('blade face',btx,BD-.008,BH-.012,BX+s*(BW/2+.0025),BY+BH/2-.002,FZ+BD/2,s*Math.PI/2,sfLit('box')));
            /* windows: bronze frames with a mullion, stone sills */
            [-1,1].forEach(s=>{const wx=s*.27,wy=FL+.12,ww=.1,wh=.1;sfPane('window',ww,wh,wx,wy+wh/2,FZ+.002,'#6f8494');sfFrame('window frame',wx,wy,ww,wh,FZ,.006,.009,BR);sB('window frame',.005,wh,.006,BR,wx,wy,FZ+.0073,{},false);sB('sill',ww+.024,.006,.016,'#d9cfbf',wx,wy-.012,FZ+.008)});
            sfClock('clock',0,(CY0+.012+EV)/2+.004,FZ,.03,FC)}
