/* [bridge2] the road bridge after a real Japanese type (CV, set per variant): the deck keeps its arch and meets the banks' road at the same height; what changes is what it is
           built of and how it reads from the street: the carriageway's surface, the kerb at the deck's edge (地覆), the railing (高欄), the newel posts (親柱) at both ends and the body below.
           Frame: u along the road (-.5 to .5 over the cell), o across it, heights absolute; P maps (u,o) into the world with the same turn the extruded parts take */
          const al=c.dir==='i',RY=STEP,f=u=>RY+brH(c,al?x0+u:x0,al?z0:z0+u),P=(u,o)=>al?[x0+u,z0+o]:[x0-o,z0+u],
            run=brRun(c),Sc=(al?x0:z0)-run.s0,ends=[Sc<1?-1:0,Sc>run.L-1?1:0].filter(e=>e),wd=winter?'#cdd3d8':CV.deck;
          /* a part with the deck's run, extruded w wide centred o off the axis: top(u) above, below it the polyline bot (pairs [u,y] from u1 back to u0) */
          const slab=(u0,u1,top,bot,w,o,col,opt={},cast=true,M=16)=>{const sh=new THREE.Shape();for(let m=0;m<=M;m++){const u=u0+(u1-u0)*m/M;m?sh.lineTo(u,top(u)):sh.moveTo(u,top(u))}
              bot.forEach(([u,y])=>sh.lineTo(u,y));
              const g=new THREE.ExtrudeGeometry(sh,{depth:w,bevelEnabled:false,curveSegments:1}).translate(0,0,o-w/2);if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,col,opt,cast,true)},
            arc=(u0,u1,dy0,dy1,w,o,col,cast=true,opt={})=>{const bt=[];for(let m=16;m>=0;m--){const u=u0+(u1-u0)*m/16;bt.push([u,f(u)+dy0])}slab(u0,u1,u=>f(u)+dy1,bt,w,o,col,opt,cast)},
            /* an upright block standing on the deck line at u: lu along the road, lo across, from dy0 to dy1 over the deck there */
            blk=(lu,lo,u,o,dy0,dy1,col,opt,cast=true)=>{const [x,z]=P(u,o),y=f(u);box(al?lu:lo,dy1-dy0,al?lo:lu,x,y+dy0,z,col,opt,0,cast)};
          /* the body under the deck, with its piers; it runs a hair into the banks at the bridge's ends (its end never shares the bank's face), and between two cells of the run the two bodies just meet */
          const ua=ends.includes(-1)?-.507:-.5,ub=ends.includes(1)?.507:.5;
          if(CV.body==='arch'){/* 石造アーチ: each cell is one barrel arch springing just above the water, the abutments and the pier between two arches stand on the river bed */
            const a=.4,sp=WY-.03,bed=-.18,R=f(0)-.05-sp,A=[];A.push([ub,bed],[a,bed],[a,sp]);for(let m=1;m<24;m++){const t=Math.PI*m/24,u=a*Math.cos(t);A.push([u,sp+R*Math.sin(t)])}A.push([-a,sp],[-a,bed],[ua,bed]);
            slab(ua,ub,u=>f(u)-.014,A,.9,0,CV.body1,{},true,24);
            /* the arch ring (輪石) a little proud of both faces and a little inside the barrel's opening all round, so no face of it lies on the barrel's */
            {const sh=new THREE.Shape(),K=24;for(let m=0;m<=K;m++){const t=Math.PI*m/K,rr=1.12;m?sh.lineTo(a*rr*Math.cos(t),sp+(R+.045)*Math.sin(t)):sh.moveTo(a*rr*Math.cos(t),sp)}
              for(let m=K;m>=0;m--){const t=Math.PI*m/K;sh.lineTo(a*.985*Math.cos(t),sp+(R-.008)*Math.sin(t))}
              const g=new THREE.ExtrudeGeometry(sh,{depth:.92,bevelEnabled:false,curveSegments:1}).translate(0,0,-.46);if(!al)g.rotateY(-Math.PI/2);g.translate(x0,0,z0);g.deleteAttribute('uv');put(g,CV.body2)}}
          else{const d=CV.dep;arc(ua,ub,CV.body==='steel'?-d+.008:-d,-.014,.9,0,CV.body1);
            if(CV.body==='steel'){/* 鋼鈑桁: the web stands on the bottom flange, a hair wider than it, and stiffeners stand on the web */arc(ua,ub,-d-.006,-d+.008,.92,0,CV.body2);
              [-1,1].forEach(s=>[-.375,-.125,.125,.375].forEach(u=>blk(.012,.01,u,s*.452,-d+.004,-.018,CV.body2)))}
            /* the pier at mid-cell, standing in the river bed, its top in the girder (or in its cap beam) */
            if(CV.pier==='wood')[-.3,0,.3].forEach(o=>{const [x,z]=P(0,o);cyl(.024,.026,f(0)-d+.01+.19,8,x,-.19,z,CV.pierC)});
            else{const [x,z]=P(0,0);box(al?.14:.36,f(0)-d-.005+.19,al?.36:.14,x,-.19,z,CV.pierC);if(CV.pier==='cap')box(al?.18:.8,.035,al?.8:.18,x,f(0)-d-.025,z,CV.pierC)}}
          /* the abutment: the bank's stone revetment runs on across the bridge's end up to just under the deck and the kerb (its foot just clear of the river bed's top, under the water), so neither the bank's soil nor the road's edge shows below the deck */
          ends.forEach(e=>{const [x,z]=P(e*.48,0),top=f(e*.5)-.02;box(al?.04:1,top+.174,al?1:.04,x,-.174,z,'#a8a196');
            /* outside the body it rises to just under the kerb */[-1,1].forEach(s=>{const [x,z]=P(e*.48,s*.475);box(al?.04:.05,.0055,al?.05:.04,x,top,z,'#a8a196')})});
          /* where the river also runs beside the approach, that cell's own revetment ends at the bridge: the abutment widens there into a short wing (翼壁) up past the coping, so the ends of the bank's wall and coping are closed off */
          ends.forEach(e=>[-1,1].forEach(s=>{const n=al?C[c.i+e]?.[c.j+s]:C[c.i-s]?.[c.j+e];if(n&&n.t==='river'){const [x,z]=P(e*.48,s*.5275);box(al?.04:.055,RY+.188,al?.055:.04,x,-.174,z,'#a8a196')}}));
          /* where the crest begins on the approach road (profile 3): its ramp over the street's carriageway and pavements, meeting the deck at the bridge's end */
          ends.forEach(e=>{const A=e<0?run.A0:run.A1;if(!A)return;const u0=e<0?-.5-A:.5,u1=e<0?-.5:.5+A,tp=u=>RY+Math.max(f(u)-RY,.0025);
            slab(u0,u1,tp,[[u1,RY],[u0,RY]],.738,0,capC({t:'road'}),{},false);[-1,1].forEach(s=>slab(u0,u1,u=>tp(u)+.035,[[u1,RY+.035],[u0,RY+.035]],.13,s*.435,'#dcdcd8',{},false))});
          /* the carriageway meets the road on the banks at the same height; in winter it is the same packed snow as the streets */
          arc(-.5,.5,-.014,0,.82,0,wd,false);
          if(CV.line)arc(-.15,.15,-.003,.004,.05,0,'#fbfaf5',false);
          if(CV.plank&&!winter)for(let k=0;k<12;k++){const u=-.5+(k+.5)/12;arc(u-.003,u+.003,-.003,.0035,.8,0,CV.plank,false)}
          /* expansion joints (伸縮装置) across the carriageway at the bridge's ends */
          if(CV.joint)ends.forEach(e=>arc(e>0?.5-.03:-.5+.006,e>0?.5-.006:-.5+.03,-.003,.0035,.8,0,'#8b9096',false));
          [-1,1].forEach(s=>{
            /* the footway (as the streets' pavements: .13 wide, .035 high), running into the kerb at the deck's edge */
            const gw=CV.gw,ow=.5-gw;arc(-.499,.499,0,.035,ow-.37,s*(.37+ow)/2,CV.walk);
            /* 地覆: the kerb band at the very edge, from the top of the body to a little above the footway, its face on the river's side .005 proud of the cell's edge, so it runs into the end of the bank's coping beside the bridge instead of sharing that plane; at the bridge's ends it runs a hair into the bank */
            arc(ua===-.5?-.499:-.5035,ub===.5?.499:.5035,-.014,CV.gh,gw+.005,s*(.505-(gw+.005)/2),CV.kerb);
            /* the railing stands on the kerb: its posts start just inside it, below the kerb's top over the post's whole foot on the slope (never sunk into the deck), the rails run between them */
            const y0=CV.gh-.012,ro=s*(.5-gw/2),R=CV.rail;
            R.posts.forEach(u=>blk(R.pw,R.pw,u,ro,y0,R.top+.008,R.pc));
            R.rails.forEach(([a,b,w])=>arc(-.499,.499,a,b,w,ro,R.rc));
            if(R.bal)for(let k=0;k<R.bal.n;k++){const u=-.5+(k+.5)/R.bal.n;if(R.posts.some(q=>Math.abs(q-u)<R.pw))continue;blk(R.bal.w,R.bal.w,u,ro,y0,R.bal.h,R.bal.c||R.pc)}
            /* 親柱: the newel posts at both ends of the bridge, standing on the kerb and the footway */
            ends.forEach(e=>{const u=e*(.5-.045),N=CV.newel;blk(.08,.09,u,s*.465,-.01,N.h,N.c);if(N.cap)blk(.095,.1,u,s*.465,N.h,N.h+.02,N.cap);
              if(N.giboshi){const [x,z]=P(u,s*.465),y=f(u)+N.h;cyl(.022,.03,.03,10,x,y,z,N.giboshi);put(TR(SPH(.024,12,8),x,y+.05,z),N.giboshi);cone(.012,.03,10,x,y+.068,z,N.giboshi)}
              if(N.plate)blk(.05,.006,u,s*(.465-.045-.0025),.06,.11,N.plate);
              if(N.lamp&&s*e>0){/* a lamp on the newel, on the diagonal pair of corners */const [x,z]=P(u,s*.465),y=f(u)+N.h+(N.cap?.02:0);
                cyl(.008,.012,N.lamp,6,x,y,z,'#3b404b');put(TR(new THREE.BoxGeometry(.05,.06,.05),x,y+N.lamp+.03,z),lit?winLit:'#efe7d4',lit?emis:{});cone(.04,.03,4,x,y+N.lamp+.06,z,'#3b404b',{},Math.PI/4);
                if(lit){glow(x,y+N.lamp+.03,z,.55);pool(x,f(u),z,.9)}}})})}
