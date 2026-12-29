/* [stationfront 3] 現代の小駅: a metal fascia band under the eaves with the name in raised letters (立体文字) and the romaji under them, halo-lit at dusk and night;
   a glass canopy on a slim steel frame held by two tie rods, with down-lights on its cross beam; framed automatic sliding doors with a header, a sensor and the frosted safety band; glazed walls either side */
          {const EV=sfHouse('#ecebe7','#b5b0a6','#4d545c'),DK='#3d4248',ME={metalness:.5,roughness:.35},N=SFNAME;
            /* the fascia band and its letters */const FB=.31,FD=.012;sB('fascia',W+.012,EV-FB,FD,'#d3d7dc',0,FB,FZ+FD/2,{metalness:.45,roughness:.35});
            const ro=N.ro?(N.kana?N.ro:N.ro)+' STATION':'',ky=ro?FB+(EV-FB)*.56:FB+(EV-FB)*.5;
            sfWord('3 letters',N.full,0,ky,FZ+FD,ro?.05:.058,.009,'#26313b',.54,SFG,.1);if(ro)sfWord('3 romaji',ro.toUpperCase(),0,FB+.0145,FZ+FD,.0125,.004,'#26313b',.4,SFL,.2);
            /* a halo on the band behind the letters at dusk and night (the letters lit from behind); by day nothing */
            if(lit){const hw=.62,hh=EV-FB-.006,ht=sfTex(hw,hh,(x,Wd,Hd)=>{x.filter=`blur(${Math.round(Hd*.06)}px)`;x.fillStyle='#ffd9a0';x.textAlign='center';x.textBaseline='middle';const sz=Hd*(ro?.52:.6),ch=[...N.full];x.font=`700 ${sz}px ${SFG}`;
                const k=Math.min(1,Wd*.86/(ch.length*sz*1.1));x.font=`700 ${sz*k}px ${SFG}`;ch.forEach((c,i)=>x.fillText(c,Wd/2+(i-(ch.length-1)/2)*sz*k*1.1,Hd*(1-(ky-FB-.003)/hh)))},1400);
              const hm=new THREE.Mesh(new THREE.PlaneGeometry(hw,hh),new THREE.MeshBasicMaterial({map:ht,transparent:true,opacity:night?.95:.7,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));hm.position.set(0,FB+.003+hh/2,FZ+FD+.0015);g.add(hm);sfTag(hm,'halo')}
            sfClock('clock',.335,FB+(EV-FB)*.5,FZ+FD,.024,DK);
            /* the glass canopy: a steel frame (back rail on the wall, side rails, a cross beam, the front rail), clear glass on it, two tie rods from the band to its front corners */
            const CB=.292,CD=.175;sB('canopy frame',.54,.01,.01,DK,0,CB,FZ+.005,ME);[-1,1].forEach(s=>sB('canopy frame',.01,.01,CD-.01,DK,s*.275,CB,FZ+(CD-.01)/2,ME));sB('canopy frame',.56,.01,.01,DK,0,CB,FZ+CD-.005,ME);sB('canopy frame',.54,.01,.01,DK,0,CB,FZ+.095,ME);
            sAdd('canopy glass',new THREE.BoxGeometry(.54,.004,CD-.02),'#d6e6ec',0,CB+.012,FZ+CD/2,{transparent:true,opacity:.32,roughness:.05,metalness:.1,depthWrite:false},false);
            [-1,1].forEach(s=>{sRod('tie rod',s*.255,EV-.03,FZ+FD,s*.255,CB+.01,FZ+CD-.005,.0022,'#8a9099');sB('tie rod',.012,.016,.004,DK,s*.255,EV-.038,FZ+FD+.002,{},false)});
            [-.12,.12].forEach(px=>sfDown('downlight',px,CB,FZ+.095));
            /* automatic doors: a dark frame with a header (the door engine) and a sensor; two sliding leaves meeting in the middle, a fixed light either side, the lobby behind, a frosted band across at waist height */
            const DO=.17,DT=.262;sfLobby('door glass',DO*2,DT-FL,0,(FL+DT)/2,FZ+.0025);[-1,1].forEach(s=>sB('door frame',.012,DT-FL,.016,DK,s*(DO+.006),FL,FZ+.008,ME));sB('door frame',DO*2+.024,.026,.022,DK,0,DT,FZ+.011,ME);sB('sensor',.028,.008,.006,'#1d1f24',0,DT+.009,FZ+.025,{},false);
            const lf=(a,b,zc)=>{const h=DT-FL;[a+.0025,b-.0025].forEach(px=>sB('door',.005,h,.006,DK,px,FL,zc,ME));sB('door',b-a-.01,.012,.006,DK,(a+b)/2,FL,zc,ME);sB('door',b-a-.01,.006,.006,DK,(a+b)/2,DT-.006,zc,ME)};
            lf(-.085,0,FZ+.0075);lf(0,.085,FZ+.0075);lf(-DO,-.085,FZ+.0045-.0015);lf(.085,DO,FZ+.0045-.0015);
            {const bd=sAdd('safety band',new THREE.PlaneGeometry(DO*2-.01,.008),'#ffffff',0,FL+.1,FZ+.0085,{transparent:true,opacity:.6,depthWrite:false},false);bd.material.side=THREE.DoubleSide}
            /* glazed walls: two panes to the left (the waiting room), one to the right, in dark frames */
            const gw=(cx,w,n)=>{const y0=FL+.025,h=.185;for(let q=0;q<n;q++)sfPane('window',(w-(n-1)*.006)/n,h,cx-w/2+(q+.5)*w/n,y0+h/2,FZ+.002,'#5f7383');sfFrame('window frame',cx,y0,w,h,FZ,.008,.01,DK,ME);for(let q=1;q<n;q++)sB('window frame',.006,h,.006,DK,cx-w/2+q*w/n,y0,FZ+.0073,{},false);for(let q=0;q<n;q++){const xa=cx-w/2+q*w/n+(q>0?.003:0),xb=cx-w/2+(q+1)*w/n-(q<n-1?.003:0);sB('window frame',xb-xa,.005,.006,DK,(xa+xb)/2,y0+h*.64,FZ+.0073,{},false)}};
            gw(-.282,.17,2);gw(.282,.17,1)}
