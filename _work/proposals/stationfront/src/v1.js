/* [stationfront 1] 駅名看板（地方駅の駅舎看板）: a white box sign under the eaves with the name in large kanji and the reading and romaji under it, a band in the line's colour along its foot, lit from within at dusk and night;
   a flat canopy with a fascia on two square posts and down-lights; aluminium-framed glass doors with a transom; a tiled dado; framed windows; the clock on the wall beside the sign */
          {const EV=sfHouse('#f3efe6','#cdc6b8','#5b6470'),AL='#b9bfc6',DK='#5d646e';
            /* tiled dado either side of the doors, with a capping strip */[-1,1].forEach(s=>{sB('dado',.205,.072,.005,'#d6cdbd',s*.283,FL,FZ+.0025,{},false);sB('dado',.209,.006,.009,'#bcb2a1',s*.283,FL+.072,FZ+.0045,{},false)});
            /* doors: two pairs of aluminium-framed glass doors, the lobby behind them, a transom over them */
            const DW=.3,DH=.19,TT=.022;sfLobby('door glass',DW,DH+TT,0,FL+(DH+TT)/2,FZ+.003);sfPane('transom',DW,TT-.008,0,FL+DH+.008+(TT-.008)/2,FZ+.0045);
            sfFrame('door frame',0,FL,DW,DH+TT,FZ,.009,.013,AL,{metalness:.5,roughness:.35,noBottom:true});sB('door frame',DW,.008,.012,AL,0,FL+DH,FZ+.006,{metalness:.5,roughness:.35},false);
            [-.075,0,.075].forEach(px=>sB('door frame',px?.008:.012,DH-.014,.012,AL,px,FL+.014,FZ+.006,{metalness:.5,roughness:.35},false));sB('door frame',DW,.014,.012,AL,0,FL,FZ+.006,{metalness:.5,roughness:.35},false);
            [-.0035,.0035,-.075,.075].forEach(px=>{sRod('handle',px,FL+.08,FZ+.0155,px,FL+.13,FZ+.0155,.0018,'#e4e7ea');[.085,.125].forEach(h=>{sAdd('handle',new THREE.BoxGeometry(.0025,.0025,.003),'#e4e7ea',px,FL+h,FZ+.013,{},false).rotation.z=Math.PI/4})});
            /* the canopy: a slab with a fascia all round, on two square posts standing on the paving, two down-lights under it */
            const CY0=FL+DH+TT+.009,CD=.17;sB('canopy',.54,.013,CD,'#eef0f2',0,CY0,FZ+CD/2,{},true);sB('canopy',.552,.03,.008,'#e2e5e8',0,CY0-.008,FZ+CD+.004);[-1,1].forEach(s=>sB('canopy',.008,.03,CD,'#e2e5e8',s*.274,CY0-.008,FZ+CD/2));
            sB('canopy',.546,.005,.014,stc,0,CY0+.012,FZ+CD+.004,{},false);
            [-1,1].forEach(s=>{sB('post',.016,CY0-.047,.016,DK,s*.255,.047,FZ+CD-.02);sB('post',.03,.005,.03,DK,s*.255,.042,FZ+CD-.02,{},false)});
            [-.12,.12].forEach(px=>sfDown('downlight',px,CY0,FZ+.09));
            /* the sign: an aluminium box, its face a white board; kanji large, then the reading and the romaji, a band in the line's colour along the foot */
            const SW=.52,SH=EV-.006-(CY0+.022),SY=CY0+.022,ST=.016;sB('sign box',SW,SH,ST,'#c9ced3',0,SY,FZ+ST/2,{metalness:.3,roughness:.4});
            const N=SFNAME,tx=sfTex(SW-.008,SH-.008,(x,Wd,Hd)=>{x.fillStyle='#ffffff';x.fillRect(0,0,Wd,Hd);const bh=Hd*.13,M=Wd*.05;x.fillStyle=stc;x.fillRect(0,Hd-bh,Wd,bh);x.fillStyle=mix(stc,'#ffffff',.55);x.fillRect(0,Hd-bh-Hd*.025,Wd,Hd*.012);
              const two=!!(N.rde||N.ro),ky=two?Hd*.36:Hd*.43;sfT(x,'1 kanji',N.full,Wd/2,ky,Hd*(two?.5:.6),Wd-2*M,'#16181c',SFG,'700','center',.06);
              if(two){const t1=N.kana?'':N.rde,t2=N.ro?N.ro+' Station':'';const s1=Hd*.19;x.font=`700 ${s1}px ${SFG}`;const w1=t1?x.measureText(t1).width:0;x.font=`700 ${s1}px ${SFL}`;const w2=t2?x.measureText(t2).width:0,gap=t1&&t2?s1*1.4:0,tot=w1+gap+w2,k=Math.min(1,(Wd-2*M)/tot);
                const y2=Hd*.725,x0=Wd/2-tot*k/2;if(t1)sfT(x,'1 kana',t1,x0,y2,s1*k,w1*k+1,'#33373e',SFG,'700','left');if(t2)sfT(x,'1 romaji',t2,x0+(w1+gap)*k,y2,s1*k,w2*k+1,'#33373e',SFL,'700','left')}},4096,SFG);
            sfFace('sign face',tx,SW-.008,SH-.008,0,SY+SH/2,FZ+ST+.0025,0,sfLit('box'));
            /* windows: aluminium frames, a mullion, a sill; the panes are the app's own lit windows */
            [-1,1].forEach(s=>{const wx=s*.29,wy=FL+.095,ww=.11,wh=.11;sfPane('window',ww,wh,wx,wy+wh/2,FZ+.002);sfFrame('window frame',wx,wy,ww,wh,FZ,.006,.009,AL,{metalness:.5,roughness:.35});sB('window frame',.005,wh,.006,AL,wx,wy,FZ+.0073,{},false);sB('sill',ww+.024,.006,.016,'#d9d4ca',wx,wy-.012,FZ+.008)});
            sfClock('clock',.33,(SY+SH/2+.01),FZ,.026)}
