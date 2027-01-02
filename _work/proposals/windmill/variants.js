        /* [windmill test] variants 1..4 of how the sails are carried. Tower, base, door and window are the app's own, unchanged.
           Local frame of the mill front: w = outward along the front diagonal, u = sideways, h = height above the tower foot.
           In every variant the windshaft is tilted up 8° at the sail end, as on real tower mills: the sails lean back at the top
           and their lower tips swing out, clear of the door hood and the steps. */
        const MV=window.__MV|0,fx=Math.SQRT1_2,fz=Math.SQRT1_2,RY=Math.PI/4,WOOD='#4a3426',WOOD2='#6b4a33',CAPC='#9b3d2e';
        /* put a geometry built in the mill-front frame (x = u, y = h, z = w) into the town */
        const PF=(g,c,o={})=>{g.rotateY(RY);g.translate(x,y,z);put(g,c,o)};
        const Bf=(wd,ht,dp,u,h,w,c,o)=>PF(new THREE.BoxGeometry(wd,ht,dp).translate(u,h+ht/2,w),c,o);
        cyl(.4,.46,.1,8,x,y,z,'#b5aa98');cyl(.27,.4,1.25,8,x,y+.1,z,'#f1e3cb');
        box(.24,.32,.06,x+fx*.4,y+.1,z+fz*.4,'#efe2c8',{},RY);doorW(x+fx*.43,y+.1,z+fz*.43,RY,{w:.14,h:.26,steps:.1,so:.03,col:'#6b4a33',trim:'#efe2c8'});
        box(.12,.14,.03,x+fx*.33,y+.72,z+fz*.33,lit?winLit:'#5f789a',lit?emis:{},RY);
        const P={1:{H:1.47,R:.50,s:1},2:{H:1.50,R:.55,s:1},3:{H:1.41,R:.50,s:1},4:{H:1.25,R:.49,s:.82}}[MV],TILT=8*Math.PI/180;
        let stubBack=.3;/* how far in from the tower axis the fixed shaft stub starts (it is buried in the cap / block) */
        if(MV===1){/* conical cap with a forward breast (a small gabled hood on the cap front); the shaft comes out of the breast */
          cone(.36,.42,8,x,y+1.35,z,CAPC);
          Bf(.2,.15,.44,0,1.38,.17,CAPC);/* breast: from behind the axis (inside the cone) to .39 out */
          PF(new THREE.CylinderGeometry(.118,.118,.43,3).rotateX(-Math.PI/2).translate(0,1.53+.059-.012,.185),CAPC);/* its gabled roof, eaves .002 proud of the walls */
          stubBack=.2}
        else if(MV===2){/* English tower-mill boat-shaped cap on a curb, windshaft from the front gable, fantail at the back */
          cyl(.31,.31,.06,8,x,y+1.35,z,WOOD);
          const sh=new THREE.Shape();[[-.2,0],[-.2,.08],[-.14,.19],[0,.25],[.14,.19],[.2,.08],[.2,0]].forEach(([a,b],i)=>i?sh.lineTo(a,b):sh.moveTo(a,b));
          PF(new THREE.ExtrudeGeometry(sh,{depth:.74,bevelEnabled:false}).translate(0,1.40,-.30),CAPC);
          Bf(.18,.022,.025,0,1.425,.445,WOOD);/* small beam across the front gable under the shaft */
          /* fantail: two struts back from the cap to a little fan turning across the shaft line (it keeps the sails in the wind) */
          [-1,1].forEach(e=>{const g=new THREE.BoxGeometry(.025,.025,.26);g.rotateX(.534);g.translate(e*.06,1.555,-.38);PF(g,WOOD)});
          const fan=new THREE.Group();fan.position.set(x-fx*.49,y+1.62,z-fz*.49);fan.rotation.y=RY;
          const fr=new THREE.Group();fan.add(fr);fan.add(new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,.15,8).rotateZ(Math.PI/2),mat(WOOD)));
          fr.add(new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.05,8).rotateZ(Math.PI/2),mat(WOOD)));
          for(let q=0;q<6;q++){const b=new THREE.Group();b.rotation.x=q*Math.PI/3;b.add(new THREE.Mesh(new THREE.BoxGeometry(.012,.12,.05).translate(0,.085,0).rotateY(.35),mat(night?'#c9cfe8':'#fff8ec')));fr.add(b)}
          fan.traverse(m=>{m.castShadow=true});world.add(fan);anim.push(t=>{fr.rotation.x=t*.0016});
          stubBack=.3}
        else if(MV===3){/* La Mancha-type white tower mill: conical cap, the shaft from a wooden head block under the cap's eave, a long tail pole to turn the cap */
          cone(.36,.42,8,x,y+1.35,z,CAPC);
          Bf(.17,.13,.30,0,1.335,.23,WOOD2);/* head block: rests on the tower top, runs out under the eave to .38 */
          Bf(.19,.02,.32,0,1.465,.23,WOOD);/* its lid */
          /* tail pole: from inside the cap back, down to a short stake in the ground */
          {const a=[-.31,1.37],b=[-1.0,.05],L=Math.hypot(b[0]-a[0],b[1]-a[1]),g=new THREE.CylinderGeometry(.024,.03,L,6);g.rotateX(Math.atan2(a[0]-b[0],a[1]-b[1]));g.translate(0,(a[1]+b[1])/2,(a[0]+b[0])/2);PF(g,WOOD2);
           PF(new THREE.CylinderGeometry(.04,.044,.11,6).translate(0,.055-.03,-1.0),WOOD);/* stake */}
          stubBack=.15}
        else{/* the smallest change: shorter sails, closer in, a short shaft into a round bearing block on the wall under the cap */
          cone(.36,.42,8,x,y+1.35,z,CAPC);
          PF(new THREE.CylinderGeometry(.085,.085,.22,8).rotateX(Math.PI/2).translate(0,1.25,.29),WOOD2);/* bearing block, front face at .40 */
          PF(new THREE.CylinderGeometry(.093,.093,.02,8).rotateX(Math.PI/2).translate(0,1.25,.392),WOOD);/* iron-banded rim */
          stubBack=.25}
        const hub=new THREE.Group();hub.position.set(x+fx*P.R,y+P.H,z+fz*P.R);hub.rotation.set(-TILT,RY,0,'YXZ');const rot=new THREE.Group();hub.add(rot);
        {const len=(P.R-stubBack)/Math.cos(TILT);hub.add(new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,len,8).rotateX(Math.PI/2).translate(0,0,-len/2),mat(WOOD)))}
        rot.add(new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,.12,8).rotateX(Math.PI/2),mat(WOOD)));
        for(let q=0;q<4;q++){const bl=new THREE.Group();bl.rotation.z=q*Math.PI/2;bl.scale.set(P.s,P.s,1);const sp=new THREE.Mesh(new THREE.BoxGeometry(.05,1.05,.035).translate(0,.53,0),mat('#6b4a33'));
          const sl=new THREE.Mesh(new THREE.BoxGeometry(.24,.78,.015).translate(.15,.62,.02),mat(night?'#c9cfe8':'#fff8ec'));bl.add(sp,sl);
          for(let m=0;m<4;m++)bl.add(new THREE.Mesh(new THREE.BoxGeometry(.26,.018,.03).translate(.15,.3+m*.2,.03),mat('#8a6a4c')));rot.add(bl)}
        hub.traverse(m=>{m.castShadow=true});world.add(hub);anim.push(t=>{rot.rotation.z=-t*.0008});window.__millHub={hub,rot};
