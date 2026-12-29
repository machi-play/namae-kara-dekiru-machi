{/* [crane] a material yard (資材置き場) inside the site, within the jib's reach, and a pick-and-place cycle in place of the swinging hook:
     the jib slews over the yard, the trolley runs to the pick point, the empty hook comes down, the top piece of the stack is slung (it leaves the stack and hangs from the hook),
     is lifted a little and held (地切り), hoisted clear of everything, slewed and trolleyed to over the rising tower, lowered onto its top floor and unslung; the hook rises and goes back.
     The piece set on the floor then goes (fades out, or sinks into the slab), and the yard's top slot is quietly filled again while the hook is away at the tower, so the stack never runs out.
     Every move is eased (slow start and stop, as a crane's drives ramp). Clearance from the towers, the scaffold, the mast and the rest of the site is measured over the whole cycle. */
  const JY=Y+mh,SLAB=.2+(nf-1)*fh+.11+.026/* top of the rising tower's top floor */,
    bx3=(w,h,d,x,y,z)=>new THREE.BoxGeometry(w,h,d).translate(x,y,z),mrg=a=>BGU.mergeGeometries(a,false),
    /* a piece's geometry: origin at the middle of its underside, long axis along x; h = height, sb = top of its body (spacers and slings sit there), sl = sling points */
    PIECE={h:()=>{const L=CV.L,H=.032,F=.032,t=.006;return {g:mrg([bx3(L,t,F,0,t/2,0),bx3(L,t,F,0,H-t/2,0),bx3(L-.004,H-2*t,t,0,H/2,0)]),h:H,sb:H,w:F,c:'#9a4b35',sl:[[.085,0],[-.085,0]]}},
      r:()=>{const L=CV.L,s=.006,p=.0072,a=[];[5,4,3].forEach((n,row)=>{for(let q=0;q<n;q++)a.push(bx3(L,s,s,0,s/2+row*s,(q-(n-1)/2)*p))});const H=3*s;return {g:mrg(a),h:H,sb:H,w:4*p+s,c:'#8a4a30',sl:[[.09,0],[-.09,0]]}},
      p:()=>{const L=CV.L,W=.11,t=.01,a=[bx3(L,t,W,0,t/2,0)];[-.035,0,.035].forEach(w=>a.push(bx3(.14,.008,.004,0,t+.004,w)));return {g:mrg(a),h:t+.008,sb:t,w:W,c:'#c9c4ba',sl:[[.08,.045],[.08,-.045],[-.08,.045],[-.08,-.045]]}}}[CV.m](),
    /* a point in a frame turned by yaw about the vertical (as Object3D.rotation.y) */
    rot=(u,w,yaw)=>[u*Math.cos(yaw)+w*Math.sin(yaw),-u*Math.sin(yaw)+w*Math.cos(yaw)],
    pm=c=>new THREE.MeshStandardMaterial({color:c,flatShading:true,roughness:.85,metalness:0,transparent:true}),
    mesh=(geo,m,par=g)=>{const o=new THREE.Mesh(geo,m);o.castShadow=o.receiveShadow=true;par.add(o);return o};
  /* the yard: two timber bearers (角材) on the site's ground, the pieces in layers with spacer timbers (桟木) between them; the top layer's slot piece is the one the crane takes */
  const Y0=.03,yd=CV.yard,tim=[],pcs=[];let yb=Y0+.016,slot=null;
  const span=Math.max(...yd.layers.map(n=>(n-1)*yd.pitch))+PIECE.w+(yd.tm??.02);
  const timber=(u,y,h)=>{const [dx,dz]=rot(u,0,yd.yaw),[w1,w2]=yd.yaw?[span,.02]:[.02,span];tim.push(bx3(w1,h,w2,yd.x+dx,y+h/2,yd.z+dz))};
  yd.du.forEach(u=>timber(u,Y0,.016));
  yd.layers.forEach((n,li)=>{for(let q=0;q<n;q++){const w=(q-(n-1)/2)*yd.pitch,[dx,dz]=rot(0,w,yd.yaw),at=[yd.x+dx,yb,yd.z+dz];if(li===yd.layers.length-1&&q===(yd.slot??Math.floor(n/2)))slot=at;else pcs.push(PIECE.g.clone().rotateY(yd.yaw).translate(...at))}
    if(li<yd.layers.length-1){yd.du.forEach(u=>timber(u,yb+PIECE.sb,yd.hs));yb+=PIECE.sb+yd.hs}});
  mesh(mrg(tim),mat('#a07a52'));{const st=mesh(mrg(pcs),mat(PIECE.c));st.userData.nosnow=1}
  /* the white site hoarding (仮囲い) along the side and back edges of the construction yard (on the slab's edge, clear of the paving joints), a gap left at the front corner as the site's gate */
  {const hh=.1;mesh(mrg([bx3(.01,hh,.9225,.955,Y0+hh/2,-.49625),bx3(.73,hh,.015,.585,Y0+hh/2,-.95)]),mat('#f4f4f4'));mesh(mrg([bx3(.012,.012,.9245,.954,Y0+hh+.006,-.49725),bx3(.728,.012,.019,.584,Y0+hh+.006,-.95)]),mat('#2f8f5b'))}
  /* slingers: one by the yard, one on the top floor to take the piece */
  CV.men.forEach(([px,pz,top])=>{const w=person(px,pz,'#ff922b',.75);if(top)w.position.y=SLAB-.03;const hm=new THREE.Mesh(SPH(.028,8,6,0,Math.PI*2,0,Math.PI/2),mat('#ffd43b'));hm.position.y=.158;w.add(hm)});
  /* the moving parts: trolley on the jib, the hoist rope, the hook block and, in a frame turned with the load, the slings and the slung piece */
  const tro=J(.05,.025,.05,'#3b404b',.62,.065,0),cab=new THREE.Mesh(new THREE.CylinderGeometry(.002,.002,1,4),mat('#333'));jib.add(cab);
  const hang=new THREE.Group();jib.add(hang);mesh(new THREE.BoxGeometry(.04,.04,.04),mat('#f2b230'),hang);
  const SV=.075,dl=.02+SV+PIECE.sb,slg=mrg(PIECE.sl.map(([u,w])=>{const A=new THREE.Vector3(0,-.02,0),Bv=new THREE.Vector3(u,-dl+PIECE.sb,w),L=A.distanceTo(Bv),c=new THREE.CylinderGeometry(.0013,.0013,L,4);
    c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bv.clone().sub(A).normalize()));return c.translate((A.x+Bv.x)/2,(A.y+Bv.y)/2,(A.z+Bv.z)/2)})),
    sling=mesh(slg,mat('#4a4a4a'),hang),lm=pm(PIECE.c),load=mesh(PIECE.g,lm,hang);load.position.y=-dl;load.userData.nosnow=sling.userData.nosnow=1;
  /* the yard's slot piece and the piece(s) set down on the floor, each with its own material so it can fade */
  const sm=pm(PIECE.c),sp=mesh(PIECE.g,sm);sp.position.set(...slot);sp.rotation.y=yd.yaw;sp.userData.nosnow=1;
  /* with CV.spc the pile on the floor is stacked as in the yard: spacer timbers (桟木) on each piece but the last, the next piece resting on them */
  const NP=CV.pile||1,PS=CV.spc?PIECE.sb+yd.hs:PIECE.h,dn=[...Array(NP)].map((_,i)=>{const m=mesh(PIECE.g,pm(PIECE.c));m.visible=false;m.userData.nosnow=1;
    if(CV.spc&&i<NP-1){const tm=pm('#a07a52'),sv=mesh(mrg(yd.du.map(u=>bx3(.02,yd.hs,PIECE.w+(yd.tm??.02),u,PIECE.sb+yd.hs/2,0))),tm,m);sv.userData.nosnow=1;m.userData.sp=tm}return m});
  /* where the hook works: over the slot piece, and over the drop point on the top floor */
  const at=(x,z)=>({f:Math.atan2(z-cz,x-cx),r:Math.hypot(x-cx,z-cz)}),PA=at(slot[0],slot[2]),PB=at(CV.drop[0],CV.drop[1]),
    HT=-.08/* hook block's height in the jib's frame while travelling: the slung piece is then well above the scaffold and the core */,
    hA=slot[1]+dl-JY,hB=k=>SLAB+k*PS+dl-JY,
    /* a drive's run: speeds up over the first quarter, runs, and slows over the last quarter */
    ez=(x,a=.25)=>{x=Math.min(1,Math.max(0,x));const v=1/(1-a);return x<a?v*x*x/(2*a):x>1-a?1-v*(1-x)*(1-x)/(2*a):v*(x-a/2)},
    sg=(t,a,b)=>ez((t-a)/(b-a)),lerp=(a,b,s)=>a+(b-a)*s,CT=30/* seconds per cycle */,
    op=(m,o,v)=>{o.visible=v>.01;m.opacity=Math.min(1,v);o.castShadow=v>.6};
  anim.push(t=>{const s=t/1000,c=((s%CT)+CT)%CT,k=Math.floor(s/CT),pk=NP>1?((k%NP)+NP)%NP:0;let f,r,h,yw,held,sl;
    if(c<8.4){f=PA.f;r=PA.r;yw=yd.yaw;
      h=c<3?lerp(HT,hA,sg(c,0,3)):c<4.4?hA:c<5?hA+.02*sg(c,4.4,5):c<5.6?hA+.02:lerp(hA+.02,HT,sg(c,5.6,8.4));held=c>=3.5}
    else if(c<16.4){const e=sg(c,8.4,16.4);f=lerp(PA.f,PB.f,e);r=lerp(PA.r,PB.r,sg(c,8.9,15.9));yw=lerp(yd.yaw,CV.dyaw,e);h=HT;held=true}
    else if(c<23){f=PB.f;r=PB.r;yw=CV.dyaw;const hb=hB(pk);h=c<19.4?lerp(HT,hb,sg(c,16.4,19.4)):c<20.6?hb:lerp(hb,HT,sg(c,20.6,23));held=c<19.8}
    else{const e=sg(c,23,30);f=lerp(PB.f,PA.f,e);r=lerp(PB.r,PA.r,sg(c,23.5,29.5));yw=lerp(CV.dyaw,yd.yaw,e);h=HT;held=false}
    jib.rotation.y=-f;tro.position.x=r;hang.position.set(r,h,0);hang.rotation.y=yw+f;cab.position.set(r,(.055+h+.02)/2,0);cab.scale.y=Math.max(.001,.055-h-.02);
    load.visible=sling.visible=held;lm.opacity=1;
    /* the slot piece: gone from the stack once slung, back (faded in) while the hook is down at the tower */
    op(sm,sp,c<3.5?1:c<16.5?0:sg(c,16.5,19));
    /* the piece(s) on the floor: each set down at 19.8 s; the last of a pile (or the only one) goes as the hook rises */
    dn.forEach((m,i)=>{const [x,z]=CV.drop;m.position.set(x,SLAB+i*PS,z);m.rotation.y=CV.dyaw;
      const here=i<pk||(i===pk&&c>=19.8),last=pk===NP-1;let v=here?1:0;
      /* CV.hold: the finished pile stays that long after the unhook (19.8 s), then goes in CV.fd seconds */const f0=CV.hold?19.8+CV.hold:21.2,f1=CV.hold?f0+(CV.fd||1):22.8;
      if(here&&last&&c>=f0){const e=sg(c,f0,f1);if(CV.sink){m.position.y-=.021*e;v=e<1?1:0}else v=1-e}
      op(m.material,m,v);if(m.userData.sp)m.userData.sp.opacity=Math.min(1,v)})});
}