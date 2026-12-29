          /* [6] JCC type in detail (国内の高層ビル工事のクライミングクレーン, after the JCC-V series): the slewing unit on a short free-standing mast, about one and a half floors above the top working floor,
             the mast tied to two floors (壁つなぎ) through two climbing frames with the climbing jacks between them; the luffing jib's angle gives the height.
             A slewing deck with walkways and handrails, a machinery house with a red band and a ladder to its roof, the counterweight as stacked slabs behind it, a low A-frame with the luffing sheaves on top,
             the cab at the front left glazed to the front, a 4-chord lattice jib tapering to its foot and its head, the head sheave carrying the hoist rope in two falls down to a hook block
             (striped side plates, sheave, swivel, hook), and on the hook a lifting beam (天秤) with eight slings to the half-PC slab's lattice girders. */
          const Wc='#f3f4f5',Rc='#d93a2b',Gm='#5d636b',Dk='#41464e',Rp='#555',AP=[-.12,.3,0],L=.6/* the jib: foot pin to head sheave */,RF=.0117/* a fall's offset from its sheave's axle */,
            shv=(x,y,par,z=0)=>put([new THREE.CylinderGeometry(.0105,.0105,.007,14),...[-1,1].map(e=>new THREE.CylinderGeometry(.0125,.0125,.0015,14).translate(0,e*.00425,0))].map(q=>q.rotateX(Math.PI/2).translate(x,y,z)),Dk,par),
            pin=(x,y,l,r)=>new THREE.CylinderGeometry(r,r,l,8).rotateX(Math.PI/2).translate(x,y,0);
          mast(.035,'#eef0f2');slew();
          /* the mast: a joint ring round every chord at each section joint; a ladder up its back face on stand-offs to the horizontals */
          {const a=[],l=[],z=cz-.05,y1=Y+mh-.004;for(let s=1;s<10;s++)[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([u,v])=>a.push(bxg(.018,.014,.018,cx+u*.035,Y+s*mh/10,cz+v*.035)));put(a,'#eef0f2',g);
            [-.01,.01].forEach(x=>{l.push(rg([cx+x,Y-.002,z],[cx+x,y1,z],.0015));for(let s=1;s<10;s++)l.push(rg([cx+x,Y+s*mh/10,z],[cx+x,Y+s*mh/10,cz-.035],.0012))});
            for(let y=Y+.01;y<y1;y+=.02)l.push(rg([cx-.01,y,z],[cx+.01,y,z],.001));put(l,'#9aa0a6',g)}
          /* two climbing frames, each tied to a floor's slab edge, and the climbing jacks (body and rod) between them */
          {const yU=Y+mh-.19,yL=yU-.21,sl=f=>.2+f*fh+.11+.013;collar(yU);collar(yL);
            put([[yU+.02,sl(nf-1)],[yL+.075,sl(nf-2)]].flatMap(([yc,ys])=>[-1,1].map(u=>rg([cx+u*.058,yc,cz+.058],[cx+u*.058,ys,bz-.22+.006],.004))),Gm,g);
            put([-1,1].flatMap(u=>[bxg(.014,.014,.014,cx+u*.064,yL+.14,cz),bxg(.014,.014,.014,cx+u*.064,yU+.01,cz),rg([cx+u*.064,yL+.146,cz],[cx+u*.064,yL+.19,cz],.005)]),Gm,g);
            put([-1,1].map(u=>rg([cx+u*.064,yL+.185,cz],[cx+u*.064,yU+.004,cz],.0025)),'#c9ccd1',g)}
          /* the slewing deck, the jib's foot brackets and pin, the machinery house with its red band, door and louvre, the counterweight slabs */
          put([bxg(.405,.03,.17,-.1175,.051,0),...[-1,1].map(e=>bxg(.03,.05,.008,.065,.075,e*.036)),bxg(.17,.09,.12,-.15,.111,0)],Wc);
          put([bxg(.176,.014,.128,-.15,.11,0)],Rc);put([bxg(.03,.032,.004,-.11,.086,.061),bxg(.04,.028,.004,-.18,.086,-.061)],Gm);put([pin(.065,.09,.086,.006)],Dk);
          put([0,1,2,3].map(k=>bxg(.016,.1,.11,-.247-k*.0175,.116,0)),'#8d9299');
          /* handrails round the deck's walkways (posts, a top and a middle rail), open at the front for the jib and stopping short of the cab */
          {const a=[],post=(x,z)=>a.push(rg([x,.06,z],[x,.098,z],.0012)),rail=(p,q)=>[.096,.081].forEach(y=>a.push(rg([p[0],y,p[1]],[q[0],y,q[1]],.0012)));
            [[.075,.082],[-.005,-.082]].forEach(([x1,z])=>{const n=Math.round((x1+.315)/.04);for(let k=0;k<=n;k++)post(-.315+(x1+.315)*k/n,z);rail([-.315,z],[x1,z])});post(-.315,0);rail([-.315,-.082],[-.315,.082]);
            /* a ladder up the house's front to its roof */[.022,.038].forEach(z=>{a.push(rg([-.058,.066,z],[-.058,.17,z],.0012));[.08,.14].forEach(y=>a.push(rg([-.058,y,z],[-.068,y,z],.001)))});
            for(let y=.074;y<.17;y+=.012)a.push(rg([-.058,y,.022],[-.058,y,.038],.001));put(a,'#9aa0a6')}
          /* the A-frame: two legs a side from the house's roof, a tie between them, a cross tie at the back, the apex beam with the luffing sheaves and their pin between cheek plates */
          {const lg=(p,t)=>p.map((v,i)=>v+(AP[i]+(i===2?Math.sign(p[2])*.03:0)-v)*t),a=[];
            [-1,1].forEach(e=>{const R=[-.215,.15,e*.05],F=[-.085,.15,e*.05];a.push(rg(R,lg(R,1),.0055),rg(F,lg(F,1),.0055),rg(lg(R,.5),lg(F,.5),.0035))});
            a.push(rg(lg([-.215,.15,-.05],.62),lg([-.215,.15,.05],.62),.0035),bxg(.034,.024,.08,...AP),...[-1,1].map(e=>bxg(.026,.02,.003,AP[0],.321,e*.0215)));put(a,Wc)}
          [-1,1].forEach(e=>shv(AP[0],.324,jib,e*.012));put([pin(AP[0],.324,.056,.0025)],Dk);
          /* ropes fixed in the deck's frame: the luffing ropes from the A-frame's sheaves down to their winch in the house, the hoist rope from the jib's foot to its winch */
          put([...[-1,1].map(e=>rg([AP[0],.324,e*.012],[-.17,.15,e*.012],.0012)),rg([.065,.09,0],[-.07,.14,0],.0012)],Rp);
          /* the cab at the front left: a white shell, glazed to the front and the front of its sides (lit at night), a frame round the front glass, a roof a little wider */
          {const x=.025,z=-.062,w=.045,d=.04;
            put([bxg(w,.012,d,x,.072,z),bxg(w+.004,.006,d+.004,x,.121,z),...[-1,1].map(e=>bxg(.025,.04,.002,x-w/2+.0125,.098,z+e*(d/2-.001))),bxg(.003,.04,d-.004,x-w/2+.0015,.098,z),
              ...[-1,0,1].map(e=>bxg(.0045,.034,.003,x+w/2-.00225,.098,z+e*(d/2-.0075)))],'#f1f3f5');
            put([bxg(w-.006,.04,d-.006,x,.098,z)],lit?mat(winLit,emis):mat('#3c4852',{roughness:.35}))}
          /* the jib, pinned at its foot: foot block, a lattice of three lengths (tapering out from the foot, straight, tapering in to the head; red-and-white bands near the head), the head block with the luffing ropes' lug,
             cheek plates carrying the head sheave; the hoist rope runs inside the lattice to the head and over the sheave */
          const lj=new THREE.Group();lj.position.set(.065,.09,0);jib.add(lj);
          put([bxg(.03,.04,.06,.005,0,0)],Wc,lj);put([bxg(.03,.032,.036,.575,0,0),bxg(.012,.012,.03,.57,.021,0),...[-1,1].map(e=>bxg(.04,.02,.003,L,0,e*.0075))],Rc,lj);
          {const Q=(a,b)=>[[a,b],[a,-b],[-a,-b],[-a,b]],F=[[0,1],[1,2],[2,3],[3,0]],C1=Q(.015,.024);
            truss({x0:.008,x1:.08,n:2,C0:Q(.01,.018),C1,F,par:lj,col:Wc,ins:[.012,0]});
            truss({x0:.08,x1:.5,n:12,C0:C1,C1,F,par:lj,col:Wc,ins:0,bands:[[.08,.4,Wc],[.4,.45,Rc],[.45,.5,Wc]]});
            truss({x0:.5,x1:.575,n:2,C0:C1,C1:Q(.009,.013),F,par:lj,col:Wc,ins:[0,.012],bands:[[.5,.575,Rc]]})}
          shv(L,0,lj);put([pin(L,0,.026,.002)],Dk,lj);put([rg([.02,.004,0],[.578,.004,0],.0012),rg([.574,RF,0],[L,RF,0],.0012)],Rp,lj);
          /* the hook block, hanging in the jib's plane: side plates striped yellow and black, the sheave between them on its pin, spacers and the crosshead under it */
          const blk=new THREE.Group();blk.userData.nosnow=1;jib.add(blk);
          {const cv=document.createElement('canvas'),t=cv.getContext('2d');cv.width=cv.height=32;t.fillStyle='#f2b230';t.fillRect(0,0,32,32);t.fillStyle='#24231f';
            for(let k=-2;k<2;k++){t.beginPath();t.moveTo(k*16,32);t.lineTo(k*16+8,32);t.lineTo(k*16+40,0);t.lineTo(k*16+32,0);t.fill()}
            const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;put([-1,1].map(e=>bxg(.034,.03,.003,0,.005,e*.0075)),new THREE.MeshStandardMaterial({map:tx,flatShading:true,roughness:.6}),blk)}
          shv(0,.012,blk);put([pin(0,.012,.026,.002),...[-1,1].map(e=>bxg(.004,.004,.013,e*.012,-.004,0)),bxg(.02,.006,.013,0,-.01,0)],Dk,blk);
          /* the hoist rope's two falls from the head sheave to the block's, and the luffing ropes from the A-frame to the jib's head */
          const fl=put([-1,1].map(e=>new THREE.CylinderGeometry(.0012,.0012,1,4).translate(e*RF,.5,0)),Rp),lr=put([-1,1].map(e=>new THREE.CylinderGeometry(.0012,.0012,1,4).translate(0,0,e*.012)),Rp),
            A=new THREE.Vector3(AP[0],.324,0),T=new THREE.Vector3();
          return {
            /* on the hook (turning with the load): swivel, hook, a master link through the lifting beam's lug, the beam (two long members, three cross members);
               the slings (returned: shown while a piece is slung) from the beam straight down to eight points on the slab's lattice girders, each ending in a small hook */
            rig:(hang,dl,ph)=>{const yb=-dl+ph/* the girders' top */,S=[],H=[],sl=new THREE.Group();hang.add(sl);
              put([new THREE.CylinderGeometry(.0045,.0045,.008,10).translate(0,-.0145,0),new THREE.TorusGeometry(.0045,.0014,6,14).scale(1,1.5,1).rotateY(Math.PI/2).translate(0,-.04065,0)],Dk,hang);
              put([rg([0,-.019,0],[0,-.0235,0],.0028),rg([0,-.0235,0],[.0065,-.031,0],.0025),new THREE.TorusGeometry(.0065,.0022,6,14,3.49).rotateZ(2.793).translate(0,-.031,0),
                ...[-1,1].map(e=>bxg(.16,.009,.006,0,-.0625,e*.035)),...[-.075,0,.075].map(x=>bxg(.006,.003,.072,x,-.0625,0)),bxg(.012,.0155,.003,0,-.05375,0)],'#f2b230',hang);
              [-.062,-.022,.022,.062].forEach(x=>[-.035,.035].forEach(z=>{S.push(rg([x,-.065,z],[x,yb+.0025,z],.0011));H.push(bxg(.008,.005,.01,x,yb+.001,z))}));put(S,'#4a4a4a',sl);put(H,Dk,sl);return sl},
            /* the jib's angle for the hook at radius r, the block at height h under the head sheave, the falls between them, the luffing ropes to the head */
            pose:(r,h)=>{const c=Math.min(1,Math.max(0,(r-.065)/L)),s=Math.sqrt(1-c*c);lj.rotation.z=Math.acos(c);blk.position.set(r,h,0);fl.position.set(r,h+.012,0);fl.scale.y=Math.max(.001,.09+L*s-h-.012);
              T.set(.065+.57*c-.024*s,.09+.57*s+.024*c,0);lr.position.copy(A).add(T).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(CQ,T.clone().sub(A).normalize());lr.scale.y=A.distanceTo(T)},
            /* aviation lights: on the A-frame's apex and on the jib's head (the second blinks with the first) */
            lights:bl=>{bl.scale.setScalar(.45);bl.position.set(AP[0],.3201,.032);jib.add(bl);const b2=bl.clone();b2.position.set(.59,.0241,0);lj.add(b2)}};
