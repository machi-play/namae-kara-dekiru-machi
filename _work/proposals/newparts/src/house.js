/* [newparts] #D2/#D3: no chimney; an air-conditioner outdoor unit (室外機) on a small pad on the ground at the back of the house with its pipe cover running up the wall,
   and a kitchen vent hood (換気フード) on a side wall. #D3 adds rooftop solar panels on about 9% of houses and a Yagi TV aerial on the ridge of about 35%.
   All of a town's house parts are one colour-per-vertex mesh, added after the town is merged, so each outdoor unit can be set on the ground actually under it (some yards carry a paving or lawn layer a little above the cell).
   Every part stands on the ground, on the wall or on the roof (faces that touch face opposite ways); faces that face the same way are 2 mm or more apart. */
const NPHA=npAcc(),NPHQ=[],hb=(w,h,d,col,x,y,z,ry=0)=>NPHA.box(w,h,d,col,x,y,z,ry);
const NPhouse=(o,c,x0,ty,z0,w,d,y0,zt,door,al,Lr,Wr,Hr)=>{const q=rng(((o.ws^0x5ac1)>>>0)+7),D4=[[1,0],[-1,0],[0,1],[0,-1]],sides=D4.filter(n=>!(n[0]===door[0]&&n[1]===door[1])),back=sides.find(n=>n[0]===-door[0]&&n[1]===-door[1]);
  const wallOf=n=>{const hd=n[0]?w/2:d/2,hw=n[0]?d/2:w/2,ry=n[0]?Math.PI/2:0,at=(u,out)=>[x0+n[0]*(hd+out)+(-n[1])*u,z0+n[1]*(hd+out)+n[0]*u];return {hd,hw,ry,at,n}};
  const acN=back||sides[Math.floor(q()*sides.length)],W=wallOf(acN),su=q()<.5?1:-1,ud=su*(.48*W.hw+.1),ua=ud-su*.03;/* the pipe cover runs up just outside the windows' sills (which reach .48 hw + .086) */
  NPHQ.push({pts:[[-.055,.028],[.055,.028],[-.055,.078],[.055,.078],[0,.053]].map(([u,out])=>W.at(ua+u,out)),ty,fn:gy=>{
    let p=W.at(ua,.053);hb(.11,.012,.05,'#c4c2bc',p[0],gy,p[1],W.ry);
    p=W.at(ua,.052);hb(.1,.075,.04,'#e9e7e0',p[0],gy+.012,p[1],W.ry);
    {const g=new THREE.CylinderGeometry(.024,.024,.0025,14).rotateX(Math.PI/2).translate(0,0,.00125);if(W.ry)g.rotateY(W.ry);if(acN[0]+acN[1]<0)g.rotateY(Math.PI);const f=W.at(ua-su*.016,.072);g.translate(f[0],gy+.012+.04,f[1]);NPHA.geo(g,'#5f646b')}
    p=W.at(ud,.0225);hb(.02,.018,.045,'#ecebe6',p[0],gy+.087,p[1],W.ry);
    p=W.at(ud,.009);hb(.018,y0+.24-(gy+.105),.018,'#ecebe6',p[0],gy+.105,p[1],W.ry)}});
  const vN=sides.find(n=>n!==acN&&!(n[0]===-door[0]&&n[1]===-door[1]))||acN,V=wallOf(vN);let p=V.at(0,.014);hb(.05,.04,.028,'#ecebe6',p[0],y0+.2,p[1],V.ry);p=V.at(0,.02925);hb(.036,.01,.0025,'#5f646b',p[0],y0+.204,p[1],V.ry);
  window.__npInfo.ac=(window.__npInfo.ac||0)+1;
  if(NPD!==3)return;
  const ry=al?0:Math.PI/2,th=Math.atan2(Hr,Wr/2),sl=Math.hypot(Wr/2,Hr);
  if(q()<.09){/* solar panels on one slope: two rails on the roof, the aluminium frame .01 above it, the dark cells standing 3 mm proud of the frame */const sg=q()<.5?1:-1,pl=Math.min(.5,Lr*.62),ps=sl*.46,X=g=>{g.rotateX(sg*th).translate(0,Hr/2,sg*Wr/4);return TR(g,x0,zt,z0,ry)};
    [-1,1].forEach(e=>NPHA.geo(X(new THREE.BoxGeometry(pl*.92,.01,.016).translate(0,.005,e*ps*.3)),'#8f959c'));
    NPHA.geo(X(new THREE.BoxGeometry(pl,.006,ps).translate(0,.013,0)),'#b8bdc3');NPHA.geo(X(new THREE.BoxGeometry(pl-.02,.006,ps-.02).translate(0,.016,0)),'#1e2a3a');
    window.__npInfo.solar=(window.__npInfo.solar||0)+1;if(!window.__npFoc.solar0)window.__npFoc.solar0={p:new THREE.Vector3(x0,zt+Hr*.6,z0),face:ry}}
  if(q()<.35){/* a Yagi aerial on the ridge cap (top at zt+Hr+.015), every one in the town pointing the same way, at the transmitter */const e=q()<.5?1:-1,mx=x0+(al?e*Lr*.3:0),mz=z0+(al?0:e*Lr*.3),yb=zt+Hr+.015,H=.24,az=((T.seed%628)/100);
    NPHA.geo(new THREE.CylinderGeometry(.005,.005,H,6).translate(mx,yb+H/2,mz),'#9aa0a6');
    const bm=new THREE.BoxGeometry(.006,.006,.18).translate(0,0,.05),el=[];for(let k=0;k<6;k++)el.push(new THREE.BoxGeometry(.07-k*.006,.004,.004).translate(0,.005,-.02+k*.028));
    [bm,...el].forEach(g=>NPHA.geo(g.rotateY(az).translate(mx,yb+H-.03,mz),'#9aa0a6'));window.__npInfo.ant=(window.__npInfo.ant||0)+1}};
/* after the merge: set each outdoor unit on the highest level ground under its pad (up to 5 cm above the cell), then add all the house parts as one mesh */
const NPHfin=()=>{if(!NPHQ.length&&!NPHA.size())return;world.updateMatrixWorld(true);const ms=[];world.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&m.visible)ms.push(m)});const rc=new THREE.Raycaster(),dn=new THREE.Vector3(0,-1,0),nm=new THREE.Matrix3();
  NPHQ.forEach(J=>{let gy=J.ty;J.pts.forEach(([x,z])=>{rc.set(world.localToWorld(new THREE.Vector3(x,J.ty+.06,z)),dn.clone().transformDirection(world.matrixWorld));rc.far=1;
      for(const h of rc.intersectObjects(ms,false)){const yl=world.worldToLocal(h.point.clone()).y;if(!h.face)continue;nm.getNormalMatrix(h.object.matrixWorld);const n=h.face.normal.clone().applyMatrix3(nm).normalize();if(n.y<.95)continue;if(yl<=J.ty+.05){gy=Math.max(gy,yl);break}}});
    J.fn(gy);window.__npInfo.acLift=Math.max(window.__npInfo.acLift||0,+(gy-J.ty).toFixed(3))});NPHA.mesh(world)};
const NPfh=(x0,ty,z0,door,c)=>{/* the comparison camera's house: nearest the centre among houses whose back looks onto open ground (no building behind, none behind that) */
  const bk=k=>C[c.i-door[0]*k]?.[c.j-door[1]*k],open=q=>q&&!(q.o&&(q.o.k==='b'||q.o.k==='lm'))&&topY(q)<=ty+.05;if(!(open(bk(1))&&open(bk(2))))return;
  const d=Math.hypot(x0,z0);if(!window.__npFoc.house0||d<window.__npFoc.house0.d)window.__npFoc.house0={p:new THREE.Vector3(x0,ty+.2,z0),face:Math.atan2(-door[0],-door[1]),d}};
