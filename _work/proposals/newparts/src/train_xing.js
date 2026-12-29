/* [newparts] the level crossing, rebuilt: striped posts to 0.40 with a cap; a black lamp beam on the post's face towards the cars, two red lenses on black back plates under visors;
   the crossbuck (踏切警標, yellow and black) above the lamps on a bracket (#C1+); the direction indicator (方向指示器) below the beam (#C2); the barrier machine with a round striped arm and counterweight (#C3);
   a white stop line before each gate. Every part stands on the pavement or on the post's face; faces that face the same way are kept 2 mm or more apart. */
const NPXT=(()=>{if(window.__npXT)return window.__npXT;const S=128,c=document.createElement('canvas');c.width=c.height=S;const x=c.getContext('2d'),im=x.createImageData(S,S),a=.075;
  for(let j=0;j<S;j++)for(let i=0;i<S;i++){const px=(i+.5)/S*2*a-a,py=a-(j+.5)/S*2*a,s1=(px+py)/Math.SQRT2,n1=(py-px)/Math.SQRT2,s2=(px-py)/Math.SQRT2,s=Math.abs(n1)<=.0125?s1:s2,k=Math.floor((s+a)/.025)%2,o=(j*S+i)*4;
    im.data[o]=k?29:243;im.data[o+1]=k?31:198;im.data[o+2]=k?36:35;im.data[o+3]=255}
  x.putImageData(im,0,0);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return window.__npXT=t})();
const npXshape=(a,b)=>{const P=[];for(let k=0;k<4;k++){const th=Math.PI/4+k*Math.PI/2,d=[Math.cos(th),Math.sin(th)],n=[-d[1],d[0]],nt=th+Math.PI/4;
  P.push(new THREE.Vector2(a*d[0]-b*n[0],a*d[1]-b*n[1]),new THREE.Vector2(a*d[0]+b*n[0],a*d[1]+b*n[1]),new THREE.Vector2(Math.cos(nt)*b*Math.SQRT2,Math.sin(nt)*b*Math.SQRT2))}return new THREE.Shape(P)};
const npArrow=()=>{const s=new THREE.Shape();s.moveTo(.014,0);s.lineTo(.001,.009);s.lineTo(.001,.004);s.lineTo(-.014,.004);s.lineTo(-.014,-.004);s.lineTo(.001,-.004);s.lineTo(.001,-.009);s.lineTo(.014,0);return s};
const XAM=[NPC===2?new THREE.MeshStandardMaterial({color:'#3a3326',emissive:'#ffb030',emissiveIntensity:0,roughness:.4}):null,NPC===2?new THREE.MeshStandardMaterial({color:'#3a3326',emissive:'#ffb030',emissiveIntensity:0,roughness:.4}):null];
const NPX=(lx,cell,ts)=>{const yr=topY(cell)-y,yb=yr+.035,A=npAcc(),X={lx,cell,arms:[],lamps:[],arrows:XAM,warn:false,up:true,down:false,t0:0},LM=[-1,1].map(()=>new THREE.MeshStandardMaterial({color:'#8a2520',emissive:'#ff2a1a',emissiveIntensity:0,roughness:.35})),lensG=[[],[]],signG=[],arrG=[[],[]];
  const Y='#f3c623',K='#1d1f24';
  [[-1,1],[1,-1]].forEach(([e,f])=>{/* next to a tunnel mouth (its face .072 inside the cell's end) the post stands at the kerb's edge and the lamps and crossbuck are hung 4 cm to the road side of it, clear of the portal */const px=lx+e*(e===ts?.39:.40),sh=e===ts?-e*.04:0,hx=px+sh,pz=TZ+f*.29,zf=v=>pz+f*v,rot=g=>f<0?g.rotateY(Math.PI):g;
    for(let q=0;q<8;q++)A.box(.022,.05,.022,q%2?K:Y,px,yb+q*.05,pz);A.box(.03,.012,.03,K,px,yb+.4,pz);
    /* lamp beam on the post's face (.011 .. .027), back plates (.027 .. .031), lenses (.031 .. .036), visors over them */
    A.box(.13,.026,.016,K,hx,yb+.207,zf(.019));
    [-1,1].forEach((m,mi)=>{const lx2=hx+m*.042;A.geo(rot(new THREE.CylinderGeometry(.022,.022,.004,18).rotateX(Math.PI/2).translate(0,0,.029)).translate(lx2,yb+.22,pz),K);
      lensG[mi].push(rot(new THREE.CylinderGeometry(.013,.013,.005,16).rotateX(Math.PI/2).translate(0,0,.0335)).translate(lx2,yb+.22,pz));
      A.geo(rot(new THREE.BoxGeometry(.034,.003,.014).translate(0,0,.038)).translate(lx2,yb+.22+.017,pz),K)});
    /* the crossbuck on a bracket (.011 .. .019), the board .019 .. .023 */
    A.box(.02+Math.abs(sh),.02,.008,K,px+sh/2,yb+.30,zf(.015));
    {const g=new THREE.ExtrudeGeometry(npXshape(.075,.0125),{depth:.004,bevelEnabled:false}),uv=g.attributes.uv,p=g.attributes.position;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/.15+.5,p.getY(i)/.15+.5);
      g.translate(0,0,.019);rot(g);g.translate(hx,yb+.31,pz);signG.push(g)}
    if(NPC===2){/* the direction indicator: a black box under the beam (.011 .. .025), two arrows standing 2.5 mm proud of it */A.box(.08,.03,.014,K,hx,yb+.165,zf(.018));
      [1,-1].forEach(s=>{const g=new THREE.ExtrudeGeometry(npArrow(),{depth:.0025,bevelEnabled:false});if(s<0)g.rotateZ(Math.PI);g.translate(0,0,.025);rot(g);g.translate(hx+s*.019,yb+.18,pz);/* sorted by the way the arrow points along the line */arrG[s*(f<0?-1:1)>0?0:1].push(g)})}
    /* the barrier machine (遮断機) is a machine of its own beside the warning post, as on real crossings: outboard of the post on the pavement (by a tunnel mouth, where the portal leaves no room, tucked
       close beside the post, whose lamps are hung 4 cm to the road side there), its front .045 towards the cars. The arm turns on a hub on that face, .048 .. .060 in front of the post: clear of the
       lamp hoods (.045) and of a waiting car's front (the arm .338 .. .35 from the track, the car's front at .412 or more); raised it stands at 88.8 deg beside the lamps, not in front of them. Lowered it reaches the road's centre line,
       covering the pavement and the whole entering lane (left-hand traffic: the post and machine stand at the left kerb of each approach). */
    const arm=new THREE.Group();arm.userData.e=e;arm.userData.up=1.55;g.add(arm);X.arms.push(arm);const AA=npAcc(),uh=e===ts?.024:.072,mw=e===ts?.02:.03,Lr=(e===ts?.39:.40)+uh;
    A.box(mw,.1,.06,Y,px+e*uh,yb,zf(.015));A.box(mw,.012,.06,K,px+e*uh,yb+.1,zf(.015));
    arm.position.set(px+e*uh,yb+.085,zf(.054));AA.geo(new THREE.CylinderGeometry(.009,.009,.012,14).rotateX(Math.PI/2).translate(0,0,-f*.003),K);
    /* the counterweight on the far side of the hub, tucked low (within the pavement, clear of the portal) */AA.box(e===ts?.012:.016,e===ts?.02:.024,.012,'#4a4d52',e*(e===ts?.004:.0165),e===ts?-.0285:-.026,0);
    if(NPC===3){/* a round striped pole *//* stripes of equal length (about .045) from the hub to the tip */const n=Math.max(1,Math.round((Lr-.0085)/.045)),sl=(Lr-.0085)/n;for(let q=0;q<n;q++){const a0=.0085+q*sl,a1=a0+sl;AA.geo(new THREE.CylinderGeometry(.007,.007,a1-a0,10).rotateZ(Math.PI/2).translate(-e*(a0+a1)/2,0,0),q%2?K:Y)}}
    else{/* the app's square striped arm *//* stripes of equal length (about .07) from the hub to the tip */const n=Math.max(1,Math.round((Lr-.0085)/.07)),sl=(Lr-.0085)/n;for(let q=0;q<n;q++){const a0=.0085+q*sl,a1=a0+sl;AA.box(a1-a0,.012,.012,q%2?K:Y,-e*(a0+a1)/2,-.006,0)}}
    const am=AA.mesh(arm);
    /* the stop line across the lane the gate closes, .412 .. .438 from the track, just beyond the approach grade (.41) */A.box(.34,.012,.026,'#fbfaf5',lx+e*.19,yr,TZ+f*.425)});
  A.mesh(g);
  lensG.forEach((l,mi)=>{const m=new THREE.Mesh(BGU.mergeGeometries(l,false),LM[mi]);m.userData.m=mi?1:-1;m.userData.np=1;g.add(m);X.lamps.push(m)});
  {/* merged keeping each board's own groups (faces striped, edges black): merging with one group per board had painted the whole second board black */const sg=BGU.mergeGeometries(signG,false);sg.clearGroups();let o=0;signG.forEach(q=>{q.groups.forEach(r=>sg.addGroup(o+r.start,r.count,r.materialIndex));o+=q.index?q.index.count:q.attributes.position.count});const m=new THREE.Mesh(sg,[new THREE.MeshStandardMaterial({map:NPXT,roughness:.5}),new THREE.MeshStandardMaterial({color:K,roughness:.6})]);m.castShadow=true;m.userData.np=1;g.add(m)}
  if(NPC===2)arrG.forEach((l,si)=>{const m=new THREE.Mesh(BGU.mergeGeometries(l,false),XAM[si]);m.userData.np=1;g.add(m)});
  /* where the cars meet it: the track's centre and direction in the island's frame */g.updateMatrix();X.P=new THREE.Vector3(lx,yr,TZ).applyMatrix4(g.matrix);X.hx=Math.cos(face);X.hz=-Math.sin(face);
  X.zone=[[lx-.5,TZ-.17],[lx+.5,TZ-.17],[lx+.5,TZ+.17],[lx-.5,TZ+.17]].map(([a,b])=>new THREE.Vector3(a,yr,b).applyMatrix4(g.matrix));
  XC.push(X);XING.push(X);window.__npFoc['xing'+(XC.length-1)]={p:X.P.clone().setY(X.P.y+.15),ang:face};return X};
